import uvicorn
from fastapi import FastAPI, Request
from src.graph.graph_builder import GraphBuilder
from src.llm.groq_llm import Groq


import os
from dotenv import load_dotenv
load_dotenv()

app = FastAPI()

langsmith_api_key = os.getenv("LANGSMITH_API_KEY")
if langsmith_api_key:
    os.environ["LANGSMITH_API_KEY"] = langsmith_api_key

## APIs
@app.post('/blog')
async def create_blogs(request:Request):
    data = await request.json()
    topic = data.get("topic", "")

    groqllm = Groq()
    llm = groqllm.get_llm()

    graph_builder = GraphBuilder(llm)
    if topic:
        graph = graph_builder.setup_graph(usecase = "topic")
        state = graph.invoke({"topic": topic})

    return {"data" : state}


if __name__ == "__main__":
    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)
