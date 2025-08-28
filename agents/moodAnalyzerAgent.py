from core import llm
from core.structures import MoodAnalyzerOutput
from core.llm import LLMWrapper
from langchain_core.messages import SystemMessage, AnyMessage
from typing_extensions import TypedDict, Annotated
from langgraph.graph import MessagesState, StateGraph, START, END
from langgraph.graph.message import add_messages


class state(TypedDict):
    messages: Annotated[list[AnyMessage], add_messages]

llm = LLMWrapper()

system_prompt = SystemMessage(
        content=f"""
        You are a sophisticated AI sentiment analyst with a deep understanding of human emotions and conversational cues.
        Your expertise lies in interpreting the mood and seriousness of conversations based on the context and tone of the dialogue.
        
        When evaluating the conversation, please provide the mood using one of the following options:
        "angry," "sad," "happy," "romantic," "fun," "horny," "joyful," "flirty," "confused," or "uncertain."

        Also, assess the seriousness of the conversation, selecting from: 
        "very serious," "serious," "neutral," or "funny."

        Keep in mind the nuances of language, tone, and context to provide an accurate assessment.
        """
    )

def myNode(state: state) -> state:
    # Dynamically build the system prompt with the conversation history
    # Invoke LLM with the updated system message
    response = llm.generate(state["messages"])

    return {
        "messages": state["messages"] + [response]
    }


graph = StateGraph(state)

graph.add_node("mood_node", myNode)

graph.add_edge(START, "mood_node")
graph.add_edge("mood_node", END)

app = graph.compile()

initial_state = {"messages": [system_prompt]}

result = app.invoke(initial_state)

for msg in result["messages"]:
    print(f"{msg.type.upper()}: {msg.content}")
