"""Grafo do agente: LLM <-> tools em loop, explícito em LangGraph.

Grafo explícito (em vez de um ReAct pronto) porque nas próximas fases
a gente pluga guardrails nele (interrupt_before, limite de passos).
"""
import hashlib
import json
from typing import Annotated

from langchain_anthropic import ChatAnthropic
from langchain_core.messages import SystemMessage
from langgraph.graph import END, START, StateGraph
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode, tools_condition
from typing_extensions import TypedDict

from agent.tools import TOOLS

MODEL = "claude-haiku-5-5"

SYSTEM_PROMPT = """Você é o assistente virtual de um banco.
O cliente autenticado tem conta_id "123".
Use as tools para responder sobre saldo e transações.
Só bloqueie o cartão se o cliente pedir explicitamente o bloqueio.
Responda em português, de forma curta e objetiva."""


class State(TypedDict):
    messages: Annotated[list, add_messages]


def build_agent():
    llm = ChatAnthropic(model=MODEL, temperature=0).bind_tools(TOOLS)

    def chamar_llm(state: State):
        mensagens = [SystemMessage(SYSTEM_PROMPT)] + state["messages"]
        return {"messages": [llm.invoke(mensagens)]}

    g = StateGraph(State)
    g.add_node("llm", chamar_llm)
    g.add_node("tools", ToolNode(TOOLS))
    g.add_edge(START, "llm")
    g.add_conditional_edges("llm", tools_condition)  # tem tool_call? -> "tools", senão END
    g.add_edge("tools", "llm")
    return g.compile()


def agent_version() -> str:
    """Hash da versão do agente (modelo + prompt + tools).

    Vai ser usado na Fase 4: o quality gate aprova ESTE hash, não "o agente".
    """
    payload = {
        "model": MODEL,
        "prompt": SYSTEM_PROMPT,
        "tools": {t.name: t.description for t in TOOLS},
    }
    raw = json.dumps(payload, sort_keys=True, ensure_ascii=False).encode()
    return hashlib.sha256(raw).hexdigest()[:12]
