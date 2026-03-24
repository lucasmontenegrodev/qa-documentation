# Root Cause Analysis (RCA)

Documento de analise de causa raiz aplicado a bugs criticos que chegaram ao ambiente de producao ou que causaram impacto significativo durante o ciclo de testes.

O objetivo nao e apontar culpados, mas entender o que falhou no processo e como evitar que aconteca novamente.

---

## Quando fazer uma RCA

- Bug de severidade Critica encontrado em producao
- Bug que passou por todos os testes e chegou ao cliente
- Incidente que causou indisponibilidade do sistema
- Falha recorrente no mesmo modulo por mais de 2 sprints

---

## Template de RCA

```
Titulo: descricao clara do incidente
Data do incidente: DD/MM/AAAA
Reportado por: nome
Severidade: Critica / Alta
Status: Em analise / Concluido
```

---

## Exemplo de RCA — BUG-002: Saque permitia saldo negativo

### Resumo do incidente

| Campo | Valor |
|---|---|
| Titulo | Endpoint de saque processava operacoes com valor acima do saldo disponivel |
| Data | 11/03/2026 |
| Ambiente | Staging — detectado em testes |
| Severidade | Critica |
| Impacto | Contas com saldo negativo apos operacao de saque |
| Detectado por | Lucas Montenegro — QA |

---

### Linha do tempo

| Hora | Evento |
|---|---|
| 09:00 | QA inicia execucao dos testes de API do modulo de transacoes |
| 09:45 | TC-API-003 caso 3 falha — saque de R$ 5.000 com saldo de R$ 1.000 retorna 201 Created |
| 09:50 | QA abre BUG-002 com severidade Critica e notifica o Dev Lead |
| 10:00 | Reuniao de triagem convocada — deploy bloqueado |
| 14:00 | Dev identifica ausencia de validacao no service de transacoes |
| 16:00 | Correcao implementada e deployada em Staging |
| 16:30 | QA re-executa o caso e confirma correcao |
| 17:00 | Regressao executada — nenhuma regressao identificada |

---

### Causa raiz

O metodo de saque no TransactionService nao validava se o valor solicitado era menor ou igual ao saldo disponivel antes de processar a operacao. A validacao existia apenas na camada de frontend, que foi bypassada diretamente via API.

```
Caminho do problema:
Controller -> Service -> Repository
              ^
              Validacao de saldo ausente aqui
```

---

### Por que o bug nao foi detectado antes

| Pergunta | Resposta |
|---|---|
| Por que o dev nao testou? | O teste manual do dev foi feito pelo frontend, que possui validacao |
| Por que nao havia teste unitario? | Cobertura de testes unitarios no service estava abaixo do esperado |
| Por que o QA detectou e nao o dev? | Testes de API testam diretamente o backend sem passar pelo frontend |

---

### Acoes corretivas

| Acao | Responsavel | Prazo |
|---|---|---|
| Adicionar validacao de saldo no TransactionService | Dev | Imediato |
| Criar teste unitario para o metodo de saque | Dev | Sprint atual |
| Adicionar caso de saque acima do saldo no suite de regressao permanente | QA | Sprint atual |
| Revisar outros endpoints financeiros para validacoes similares | Dev + QA | Proximo sprint |
| Incluir testes diretos de API no criterio de Definition of Done | QA Lead | Imediato |

---

### Licoes aprendidas

Validacoes de regra de negocio critica devem existir na camada de backend independente de qualquer validacao no frontend. O frontend pode ser bypassado e nao deve ser a unica barreira de protecao para operacoes financeiras.

Testes de API devem fazer parte do ciclo de QA desde o inicio do desenvolvimento, nao apenas na fase de integracao.

---

## Checklist de encerramento da RCA

```
[ ] Causa raiz identificada e documentada
[ ] Linha do tempo registrada
[ ] Acoes corretivas definidas com responsavel e prazo
[ ] Caso de teste adicionado a suite de regressao permanente
[ ] Documento revisado pelo QA Lead e Dev Lead
[ ] Licoes aprendidas compartilhadas com o time
```