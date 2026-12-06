"""Roda o agente pela linha de comando.

Uso:  python -m agent.main "Qual é o meu saldo?"
"""
import sys

from dotenv import load_dotenv

load_dotenv()

from agent.graph import agent_version, build_agent  # noqa: E402


def main():
    pergunta = " ".join(sys.argv[1:]) or "Qual é o meu saldo?"
    app = build_agent()
    print(f"agent_version={agent_version()}\n")

    # recursion_limit: primeiro guardrail de graça (corta loop infinito)
    resultado = app.invoke(
        {"messages": [("user", pergunta)]},
        config={"recursion_limit": 10},
    )
    for msg in resultado["messages"]:
        msg.pretty_print()


if __name__ == "__main__":
    main()
