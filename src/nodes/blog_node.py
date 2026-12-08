import json
import re

from src.state.blogState import BlogState
from langchain_core.messages import HumanMessage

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

    def translation(self, state:BlogState):
        translation_prompt = """
        Translate the following content into {current_language}.
        - Maintain the original tone, style, and formatting.
        - Adapt cultural references and idioms to be appropriate for {current_language}.
        - Return only valid JSON with exactly these two string fields:
          "title" and "content".
        - Do not wrap the JSON in markdown code fences.

        Original Content : 
        {blog_content}
        """

        blog_content = state['blog']['content']
        messages = [
            HumanMessage(translation_prompt.format(current_language=state["current_language"], blog_content = blog_content))
        ]
        response = self.llm.invoke(messages)
        raw_output = response.content.strip()

        if raw_output.startswith("```"):
            raw_output = re.sub(r"^```(?:json)?\s*", "", raw_output, flags=re.IGNORECASE)
            raw_output = re.sub(r"\s*```$", "", raw_output)

        try:
            translated_content = json.loads(raw_output)
        except json.JSONDecodeError as exc:
            raise ValueError("Translation response was not valid JSON.") from exc

        if not isinstance(translated_content, dict):
            raise ValueError("Translation response must be a JSON object.")
        if not isinstance(translated_content.get("title"), str):
            raise ValueError("Translation response must include a string title.")
        if not isinstance(translated_content.get("content"), str):
            raise ValueError("Translation response must include a string content.")

        return {"blog": translated_content}


    def route_decision(self, state: BlogState):
        language = state.get("current_language", "english").lower()
        if language == 'hindi':
            return "hindi"
        return "english"

