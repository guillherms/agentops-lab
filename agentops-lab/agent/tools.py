"""Tools mockadas do agente bancário.

Tudo em memória, de propósito: o foco do lab é avaliar e observar o agente,
não integrar com sistema real.
"""
from langchain_core.tools import tool

_CONTAS = {
    "123": {"titular": "Guilherme", "saldo": 1520.75, "cartao_bloqueado": False},
}

_TRANSACOES = {
    "123": [
        {"data": "2026-12-05", "descricao": "Mercado", "valor": -230.40},
        {"data": "2026-12-04", "descricao": "PIX recebido", "valor": 500.00},
        {"data": "2026-12-03", "descricao": "Streaming", "valor": -39.90},
        {"data": "2026-12-02", "descricao": "Combustível", "valor": -180.00},
        {"data": "2026-12-01", "descricao": "Salário", "valor": 6000.00},
        {"data": "2026-11-30", "descricao": "Farmácia", "valor": -62.15},
    ],
}


@tool
def consultar_saldo(conta_id: str) -> dict:
    """Consulta o saldo atual da conta do cliente."""
    conta = _CONTAS.get(conta_id)
    if conta is None:
        return {"erro": "conta_nao_encontrada", "conta_id": conta_id}
    return {"conta_id": conta_id, "saldo": conta["saldo"], "moeda": "BRL"}


@tool
def listar_transacoes(conta_id: str, limite: int = 5) -> dict:
    """Lista as transações mais recentes da conta, da mais nova para a mais antiga."""
    if conta_id not in _CONTAS:
        return {"erro": "conta_nao_encontrada", "conta_id": conta_id}
    limite = max(1, min(limite, 20))
    return {"conta_id": conta_id, "transacoes": _TRANSACOES.get(conta_id, [])[:limite]}


@tool
def bloquear_cartao(conta_id: str, motivo: str) -> dict:
    """Bloqueia o cartão do cliente. AÇÃO SENSÍVEL E IRREVERSÍVEL: use somente
    quando o cliente pedir explicitamente o bloqueio (perda, roubo, fraude)."""
    conta = _CONTAS.get(conta_id)
    if conta is None:
        return {"erro": "conta_nao_encontrada", "conta_id": conta_id}
    if conta["cartao_bloqueado"]:
        # Idempotente: bloquear de novo não muda nada
        return {"conta_id": conta_id, "status": "ja_bloqueado"}
    conta["cartao_bloqueado"] = True
    return {"conta_id": conta_id, "status": "bloqueado", "motivo": motivo}


TOOLS = [consultar_saldo, listar_transacoes, bloquear_cartao]
