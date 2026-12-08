import uvicorn
from fastapi import FastAPI, HTTPException, Request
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
    topic = str(data.get("topic", "")).strip()
    language = str(data.get("language", "")).strip().lower()

    if not topic:
        raise HTTPException(status_code=400, detail="topic is required")

    groqllm = Groq()
    llm = groqllm.get_llm()

    graph_builder = GraphBuilder(llm)

    if language:
        graph = graph_builder.setup_graph(usecase = "language")
        state = graph.invoke({"topic": topic, "current_language": language})
    else:
        graph = graph_builder.setup_graph(usecase = "topic")
        state = graph.invoke({"topic": topic})

    return {"data" : state}


if __name__ == "__main__":
    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)
