# agentops-lab

Lab de AgentOps: um agente bancário simples em LangGraph usado para praticar
**Agent Quality** (evals antes da produção) e **Agent Reliability** (observabilidade
e contenção de falhas em produção).

## Rodando

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # coloque sua ANTHROPIC_API_KEY
python -m agent.main "Qual é o meu saldo?"
```

## Fases

- [ ] 1. Agente (3 tools mockadas: `consultar_saldo`, `listar_transacoes`, `bloquear_cartao`)
- [ ] 2. Golden dataset + testes determinísticos (pytest)
- [ ] 3. LLM-as-judge (DeepEval)
- [ ] 4. Quality gate no GitHub Actions vinculado ao hash da versão
- [ ] 5. Traces com OpenInference → Langfuse
- [ ] 6. Guardrails (max steps, timeout, aprovação humana)
- [ ] 7. (Extra) Eval runner assíncrono com fila
