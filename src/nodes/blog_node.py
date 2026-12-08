from src.state.blogState import BlogState

class BlogNode:
    def __init__(self, llm):
        self.llm = llm


    def title_creation(self, state:BlogState):
        if "topic" in state and state["topic"]:
            prompt = """You are an expert blog content writer. Use markdown formatting. Generate a blog title for the topic - {topic}. This title should be creative and SEO friendly."""
            system_message = prompt.format(topic = state['topic'])
            response = self.llm.invoke(system_message)

            return {"blog": {"title" : response.content}}

    def content_generator(self, state:BlogState):
        if "topic" in state and state["topic"]:
            system_prompt = """you are an expert blog writer. Use markdown formatting. Generate a detailed blog content for the {topic} also breakdown the content and explan them in simple and clear examples and map them with real-worl examples."""
            system_message = system_prompt.format(topic=state["topic"])
            response = self.llm.invoke(system_message)

            return {"blog": {"title" : state['blog']['title'], "content" : response.content}}