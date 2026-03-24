# Bug Triage

Processo de triagem de bugs que define como classificar, priorizar e tomar decisoes sobre defeitos encontrados durante o ciclo de testes.

A triagem deve ocorrer em reuniao rapida (15 a 30 minutos) com presenca minima de QA, Dev Lead e Product Owner.

---

## Quando realizar a triagem

- Diariamente durante sprints ativas (bugs do dia anterior)
- Imediatamente quando um bug Critico e encontrado
- Antes de cada release para verificar bugs em aberto

---

## Classificacao de Severidade

A severidade indica o impacto tecnico do bug no sistema.

| Severidade | Definicao | Exemplo |
|---|---|---|
| Critica | Sistema inoperante ou perda de dados | Login nao funciona, dados corrompidos |
| Alta | Funcionalidade principal comprometida sem contorno | Pagamento nao processa |
| Media | Funcionalidade afetada com contorno disponivel | Filtro de busca retorna resultado errado, mas busca direta funciona |
| Baixa | Problema estetico ou de usabilidade menor | Texto fora de alinhamento, cor incorreta |

---

## Classificacao de Prioridade

A prioridade indica a urgencia de correcao do ponto de vista do negocio.

| Prioridade | Definicao |
|---|---|
| Critica | Corrigir antes do proximo deploy — bloqueia release |
| Alta | Corrigir no sprint atual |
| Media | Corrigir no proximo sprint |
| Baixa | Backlog — corrigir quando houver capacidade |

A severidade e a prioridade sao independentes. Um bug de severidade Baixa pode ter prioridade Alta se afetar uma area visivel para um cliente importante.

---

## Fluxo de Triagem

```
Bug reportado pelo QA
        |
   Reuniao de triagem
        |
   Classificar severidade e prioridade
        |
   Definir responsavel e sprint de correcao
        |
   Atualizar status no Jira
        |
   [se Critico] Notificar time imediatamente
```

---

## Criterios de Bloqueio de Deploy

O deploy e bloqueado automaticamente quando qualquer um dos criterios abaixo for verdadeiro:

- Existe pelo menos 1 bug de severidade Critica em aberto
- Existe pelo menos 1 bug de severidade Alta sem plano de correcao aprovado
- A taxa de aprovacao dos testes de regressao esta abaixo de 95%
- Os criterios de aceite da User Story nao foram validados pelo PO

---

## Template de Bug Report

```
ID: BUG-XXX
Titulo: descricao clara e objetiva
Severidade: Critica / Alta / Media / Baixa
Prioridade: Critica / Alta / Media / Baixa
Ambiente: Staging vX.X.X
Reportado por: Nome — Data

Descricao:
Passos para reproduzir:
Resultado esperado:
Resultado obtido:
Evidencias:
Hipotese tecnica:
```

---

## Decisoes da Triagem

Ao final de cada triagem, as decisoes devem ser registradas no Jira com:

- Status atualizado (Aberto, Em andamento, Aguardando, Fechado)
- Responsavel atribuido
- Sprint de correcao definida
- Justificativa se o bug for adiado ou aceito como won't fix