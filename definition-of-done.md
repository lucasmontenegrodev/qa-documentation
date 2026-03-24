# Definition of Done

Documento que define os criterios minimos que uma tarefa deve atender antes de ser considerada concluida e liberada para o ambiente de producao.

O objetivo e garantir que todos os membros do time — desenvolvedores, QA e produto — tenham o mesmo entendimento do que significa "pronto".

---

## Criterios Gerais

Todo item de trabalho (feature, correcao, melhoria) so pode ser marcado como Done quando todos os criterios abaixo forem atendidos.

---

## Desenvolvimento

| Criterio | Responsavel |
|---|---|
| Codigo revisado por pelo menos 1 desenvolvedor (code review aprovado) | Dev |
| Sem conflitos de merge pendentes | Dev |
| Variaveis de ambiente e configuracoes documentadas | Dev |
| Logs de erro implementados nos pontos criticos | Dev |
| Sem comentarios TODO ou FIXME no codigo entregue | Dev |

---

## Testes

| Criterio | Responsavel |
|---|---|
| Casos de teste escritos e revisados antes do inicio do desenvolvimento (Shift-Left) | QA |
| Todos os casos de teste executados no ambiente de Staging | QA |
| Taxa de aprovacao minima de 100% nos casos de alta prioridade | QA |
| Nenhum bug de severidade Critica ou Alta em aberto | QA |
| Bugs de severidade Media documentados com plano de correcao | QA |
| Testes de regressao executados nos fluxos impactados pela mudanca | QA |
| Evidencias de teste coletadas e salvas | QA |

---

## Produto

| Criterio | Responsavel |
|---|---|
| Criterios de aceite da User Story validados | PO / QA |
| Demonstracao realizada para o Product Owner | Dev / QA |
| Documentacao de usuario atualizada se necessario | PO |

---

## Deploy

| Criterio | Responsavel |
|---|---|
| Feature flag configurada se aplicavel | Dev |
| Plano de rollback documentado para mudancas de alto risco | Dev / QA |
| Monitoramento e alertas configurados | Dev |
| Aprovacao do QA Lead para liberacao em producao | QA Lead |

---

## Checklist Rapido (para usar no Jira ou PR)

```
[ ] Code review aprovado
[ ] Testes executados em Staging
[ ] Sem bugs criticos ou altos em aberto
[ ] Regressao executada nos fluxos impactados
[ ] Criterios de aceite validados com o PO
[ ] Evidencias salvas
[ ] Plano de rollback documentado
```

---

## O que NAO e Definition of Done

- Codigo funcionando apenas na maquina do desenvolvedor
- Testes executados apenas em ambiente local
- Bugs conhecidos sem documentacao
- Aprovacao verbal sem registro no sistema