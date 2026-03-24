# QA Onboarding Guide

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