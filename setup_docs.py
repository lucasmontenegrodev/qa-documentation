import os

README = """# qa-documentation

Repositorio de documentos de processo QA reutilizaveis para times de desenvolvimento. Cobre boas praticas de definicao de pronto, triagem de bugs, onboarding, gestao de dados de teste e analise de causa raiz.

---

## Documentos

| Documento | Descricao |
|---|---|
| [Definition of Done](./definition-of-done.md) | Criterios que definem quando uma tarefa esta pronta para deploy |
| [Bug Triage](./bug-triage.md) | Processo de triagem, priorizacao e classificacao de bugs |
| [QA Onboarding Guide](./qa-onboarding-guide.md) | Guia de entrada para novos membros do time de QA |
| [Test Data Management](./test-data-management.md) | Estrategia de criacao, reset e isolamento de dados de teste |
| [Root Cause Analysis](./root-cause-analysis.md) | Template e exemplo de analise de causa raiz de bug critico |

---

## Como usar

Esses documentos sao templates adaptaveis. Cada time pode ajustar as secoes conforme sua realidade, stack e metodologia.

Todos seguem o mesmo principio: documentar o processo antes que o problema aconteca, nao depois.
"""

DOD = """# Definition of Done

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
"""

BUG_TRIAGE = """# Bug Triage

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
"""

ONBOARDING = """# QA Onboarding Guide

Guia para novos membros do time de QA. O objetivo e garantir que qualquer pessoa consiga se orientar, configurar o ambiente e comecar a contribuir com qualidade desde o primeiro dia.

---

## Antes do primeiro dia

Solicitar ao time:

- Acesso ao Jira (projetos e boards do time)
- Acesso ao repositorio no GitHub
- Acesso ao ambiente de Staging
- Credenciais de usuarios de teste
- Convite para os canais de comunicacao do time (Slack, Teams ou similar)

---

## Ferramentas necessarias

| Ferramenta | Uso | Instalacao |
|---|---|---|
| Git | Versionamento | git-scm.com |
| Node.js 18+ | Automacao com Playwright/Cypress | nodejs.org |
| Python 3.10+ | Scripts e automacao | python.org |
| Postman | Testes de API | postman.com |
| Docker Desktop | Ambientes locais | docker.com |
| VS Code | Editor de codigo | code.visualstudio.com |
| Chrome | Browser principal para testes | google.com/chrome |

---

## Configuracao do ambiente local

```bash
# clonar o repositorio
git clone https://github.com/org/projeto.git
cd projeto

# instalar dependencias da automacao
cd automacao
npm install
npx playwright install chromium

# subir ambiente local com Docker
docker compose up -d
```

---

## Convencoes do time

### Nomenclatura de Test Cases

```
TC-[NUMERO]-[modulo]-[descricao-curta]
Exemplo: TC-001-login-credenciais-validas
```

### Nomenclatura de Bug Reports

```
BUG-[NUMERO]-[descricao-curta]
Exemplo: BUG-042-saldo-nao-atualiza-apos-deposito
```

### Severidade x Prioridade

Sempre classificar os dois campos separadamente. Ver documento de Bug Triage para definicoes completas.

### Evidencias

Sempre salvar evidencias em:
```
evidencias/
└── [ID-DO-TC ou ID-DO-BUG]/
    ├── 01-descricao.png
    ├── 02-descricao.png
    └── 03-network-log.png
```

---

## Fluxo de trabalho no Jira

```
To Do -> In Progress -> In Review -> Done
```

- O QA move o card para In Progress ao iniciar a execucao dos testes
- O QA move para In Review apos concluir, abrindo bugs se necessario
- O card so vai para Done apos todos os criterios do Definition of Done serem atendidos

---

## Primeiras tarefas recomendadas

1. Ler o TEST-PLAN do projeto atual
2. Executar os testes de smoke (fluxo principal) manualmente
3. Rodar a suite de automacao localmente: npx playwright test
4. Abrir o primeiro bug report seguindo o template do time
5. Participar da proxima reuniao de triagem como ouvinte

---

## Contatos e canais

| Assunto | Contato |
|---|---|
| Duvidas sobre o processo de QA | QA Lead |
| Duvidas sobre regras de negocio | Product Owner |
| Duvidas tecnicas sobre o sistema | Dev Lead |
| Acesso e permissoes | Tech Lead / DevOps |

---

## Leitura recomendada

- Definition of Done do time
- Bug Triage — processo e criterios
- Test Data Management — como usar os dados de teste
- Ultimo TEST-PLAN do projeto
"""

TDM = """# Test Data Management

Estrategia de criacao, organizacao, reset e isolamento de dados de teste para garantir execucoes confiaveis e reproduziveis.

Dados de teste mal gerenciados sao uma das principais causas de flakiness (testes que ora passam ora falham sem motivo aparente).

---

## Principios

- Testes devem ser independentes entre si — nenhum teste deve depender do resultado de outro
- O ambiente de teste deve ser resetavel para um estado conhecido antes de cada ciclo
- Dados de producao nunca devem ser usados em testes
- Dados sensiveis (CPF, cartao, senha real) devem ser anonimizados ou gerados artificialmente

---

## Tipos de dados de teste

| Tipo | Descricao | Quando usar |
|---|---|---|
| Dados estaticos | Cadastrados manualmente e reutilizados | Testes de leitura, consulta, login |
| Dados dinamicos | Gerados no inicio de cada execucao | Testes de criacao, cadastro, fluxos unicos |
| Dados de borda | Valores extremos ou invalidos | Testes de validacao e tratamento de erro |
| Dados de volume | Grande quantidade de registros | Testes de performance e paginacao |

---

## Usuarios de teste padrao

Manter um conjunto fixo de usuarios com perfis definidos no ambiente de Staging.

| Usuario | Perfil | Senha | Finalidade |
|---|---|---|---|
| qa.admin@teste.com | Administrador | Teste@1234 | Testes de funcionalidades administrativas |
| qa.cliente@teste.com | Cliente ativo | Teste@1234 | Fluxos principais do cliente |
| qa.bloqueado@teste.com | Cliente bloqueado | Teste@1234 | Testes de restricao de acesso |
| qa.novo@teste.com | Cliente sem historico | Teste@1234 | Testes de primeiro acesso |

---

## Estrategia de reset

### Antes de cada ciclo de testes

```bash
# resetar banco de dados para estado conhecido
docker compose down -v
docker compose up -d

# aguardar inicializacao
sleep 10

# executar seed de dados
npm run seed
```

### O que o seed deve criar

- Usuarios de teste com perfis definidos
- Registros suficientes para testar listagem e paginacao
- Pelo menos 1 registro em cada status possivel (ativo, inativo, pendente, etc.)

---

## Isolamento entre ambientes

| Ambiente | Banco de dados | Dados |
|---|---|---|
| Local | Docker local | Reset livre, dados sinteticos |
| Staging | Banco dedicado de Staging | Reset controlado, dados anonimizados |
| Producao | Banco de producao | Nunca usar para testes |

---

## Geracao de dados dinamicos

Para testes que precisam de dados unicos a cada execucao, usar timestamp ou UUID:

```python
import uuid
from datetime import datetime

email_unico = f"qa.teste.{datetime.now().strftime('%Y%m%d%H%M%S')}@teste.com"
id_unico = str(uuid.uuid4())[:8]
```

```javascript
const emailUnico = `qa.teste.${Date.now()}@teste.com`;
```

---

## O que evitar

- Testes que dependem de ordem de execucao
- Hardcode de IDs que mudam a cada reset do banco
- Compartilhar o mesmo usuario entre testes que alteram estado
- Testes que nao limpam os dados que criaram
- Usar dados reais de clientes mesmo anonimizados em ambiente local

---

## Checklist de dados de teste

```
[ ] Ambiente resetado antes do ciclo
[ ] Seed executado com sucesso
[ ] Usuarios de teste validos e acessiveis
[ ] Nenhum teste depende de dado criado por outro teste
[ ] Dados sensiveis anonimizados ou gerados sinteticamente
```
"""

RCA = """# Root Cause Analysis (RCA)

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
"""

arquivos = {
    "README.md":                    README,
    "definition-of-done.md":        DOD,
    "bug-triage.md":                BUG_TRIAGE,
    "qa-onboarding-guide.md":       ONBOARDING,
    "test-data-management.md":      TDM,
    "root-cause-analysis.md":       RCA,
}

print("Criando repositorio qa-documentation...")

for caminho, conteudo in arquivos.items():
    pasta = os.path.dirname(caminho)
    if pasta:
        os.makedirs(pasta, exist_ok=True)
    with open(caminho, "w", encoding="utf-8") as f:
        f.write(conteudo.strip())
    print(f"  OK: {caminho}")

print(f"\nPronto. {len(arquivos)} arquivos criados.")
print("\nProximos passos:")
print("  1. Crie o repositorio 'qa-documentation' no GitHub")
print("  2. git clone https://github.com/lucasmontenegrodev/qa-documentation.git")
print("  3. cd qa-documentation")
print("  4. Coloque este script aqui e rode: python setup_docs.py")
print("  5. git add .")
print('  6. git commit -m "feat: documentacao completa de processo QA"')
print("  7. git push origin main --force")
