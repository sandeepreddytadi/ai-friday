from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from langgraph.graph import StateGraph, END
from langgraph.checkpoint.memory import MemorySaver
import requests
from bs4 import BeautifulSoup
import httpx
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
import logging
from fastapi.responses import StreamingResponse
import json
import asyncio

logger = logging.getLogger(__name__)

client = httpx.Client(verify=False)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
class CustomerInfo(BaseModel):
    profession: str | None = None
    salary: float | None = None
    card_type: str | None = None

class AgentState(BaseModel):
    customer_info: CustomerInfo | None = None
    user_question: str | None = None
    url: str | None = None
    url_content: str | None = None
    answer: str | None = None
    metadata: dict = {}


def url_fetch_node(state: AgentState) -> AgentState:
    """Fetch content from the provided URL and store it."""
    if not state.url:
        state.metadata["url_error"] = "No URL provided"
        return state

    try:
        response = requests.get(state.url, timeout=10)
        soup = BeautifulSoup(response.text, "html.parser")
        text = " ".join([p.get_text() for p in soup.find_all("p")])
        state.url_content = text[:5000] 
        logger.info("==========================")
        logger.info(text)
        logger.info("==========================")
    except Exception as e:
        state.metadata["url_error"] = str(e)

    return state

api_key = "sk-EoakQ8NEvMzASlOPDgDTRg"

def answer_generation_node(state: AgentState) -> AgentState:
    """Generate an answer using LLM, customer info, and URL content."""

    llm = ChatOpenAI(
        base_url="https://genailab.tcs.in/",
        model="azure/genailab-maas-gpt-4o-mini",
        api_key=api_key,
        http_client=client
    )

    # Structured, instructional prompt
    prompt = f"""
        You are an AI assistant designed to help customers understand features and benefits of HDFC credit cards.

    --- RULES ---
    1. Only answer questions directly related to the selected credit card and its benefits.
    2. If the user asks a question unrelated to credit cards (e.g., geography, history, general queries), politely inform them and ask for a credit card–related question instead.
    3. Never hallucinate or guess answers not present in the provided web content.
    4. Avoid promotional tone — be professional, helpful, and factual.

    ❗ Do not make assumptions or provide financial advice.
    ❗ Do not create content that sounds overly promotional or speculative.
    ✅ Keep your tone professional and user-friendly.

    --- CUSTOMER INFO ---
    Profession: {state.customer_info.profession}
    Annual Salary: ₹{int(state.customer_info.salary):,} INR
    Card Type: {state.customer_info.card_type}

    --- USER QUESTION ---
    {state.user_question}

    --- WEBSITE CONTENT (may be partial) ---
    {state.url_content}

    --- INSTRUCTIONS ---
    - Use bullet points or short paragraphs where helpful.
    - Be specific. If certain benefits (e.g., travel, dining, rewards) are mentioned in the content, explain them in context.
    - If the question cannot be answered based on the provided information, say so politely.

    Now provide a clear and helpful response:
    """

    # LLM invocation
    response = llm.invoke(prompt)
    state.answer = response.content if hasattr(response, "content") else str(response)

    return state


workflow = StateGraph(AgentState)


workflow.add_node("fetch_url", url_fetch_node)
workflow.add_node("generate_answer", answer_generation_node)


workflow.set_entry_point("fetch_url")
workflow.add_edge("fetch_url", "generate_answer")
workflow.add_edge("generate_answer", END)


memory = MemorySaver()
graph = workflow.compile(checkpointer=memory)



app = FastAPI()

class AskRequest(BaseModel):
    customer_info: CustomerInfo | None = None
    user_question: str
    url: str
    session_id: str

class AskResponse(BaseModel):
    answer: str
    metadata: dict


@app.post("/ask", response_model=AskResponse)
async def ask_question(req: AskRequest):
    init_state = AgentState(
        customer_info=req.customer_info,
        user_question=req.user_question,
        url=req.url,
    )
    # Pass session_id as configurable thread_id
    final_state = graph.invoke(
        init_state.dict(),
        config={"configurable": {"thread_id": req.session_id}}
    )
    return AskResponse(answer=final_state["answer"], metadata=final_state["metadata"])