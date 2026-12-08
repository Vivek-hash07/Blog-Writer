from langgraph.graph import StateGraph, START, END
from src.llm.groq_llm import Groq
from src.state.blogState import BlogState
from src.nodes.blog_node import BlogNode

class GraphBuilder:
    def __init__(self, llm):
        self.llm = llm
        self.graph = StateGraph(BlogState)

    def build_topic_graph(self):
        self.blog_node_obj = BlogNode(self.llm)


        self.graph.add_node("title_creation", self.blog_node_obj.title_creation)
        self.graph.add_node("content_generation", self.blog_node_obj.content_generator)

        self.graph.add_edge(START, "title_creation")
        self.graph.add_edge("title_creation", "content_generation")
        self.graph.add_edge("content_generation", END)

        return self.graph

    def build_language_graph(self):
        self.blog_node_obj = BlogNode(self.llm)

        self.graph.add_node("title_creation", self.blog_node_obj.title_creation)
        self.graph.add_node("content_generation", self.blog_node_obj.content_generator)
        self.graph.add_node("translation", self.blog_node_obj.translation)

        self.graph.add_edge(START, "title_creation")
        self.graph.add_edge("title_creation", "content_generation")
        self.graph.add_edge("content_generation", "translation")
        self.graph.add_edge("translation", END)
        return self.graph



    def setup_graph(self, usecase):
        self.graph = StateGraph(BlogState)
        if usecase == "topic":
            self.build_topic_graph()
        if usecase == "language":
            self.build_language_graph()

        return self.graph.compile()


## Below code is langsmith langgraph studio
llm = Groq().get_llm()

## get the graph
graph_builder = GraphBuilder(llm)
graph = graph_builder.build_topic_graph().compile()