# Test Data Management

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