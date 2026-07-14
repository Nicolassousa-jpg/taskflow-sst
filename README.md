# TaskFlow — Sistema de Gerenciamento de Tarefas Ágil

> Projeto acadêmico (Engenharia de Software) desenvolvido pela **TechFlow
> Solutions** (empresa fictícia) para um cliente do setor de logística.
> Objetivo: um sistema que permita acompanhar o fluxo de trabalho em tempo
> real, priorizar tarefas críticas e monitorar o desempenho da equipe.

![CI](https://github.com/SEU_USUARIO/SEU_REPOSITORIO/actions/workflows/ci.yml/badge.svg)

## 1. Objetivo e escopo do projeto

O cliente — uma startup de logística — precisa substituir o controle de
tarefas feito em planilhas soltas por um sistema web simples, capaz de:

- Registrar tarefas operacionais (ex.: inspeções, manutenções, entregas)
  com título, descrição, prioridade e responsável;
- Visualizar o andamento de cada tarefa em um quadro Kanban (**A Fazer →
  Em Progresso → Concluído**);
- Priorizar tarefas críticas (ex.: falhas de segurança, atrasos de entrega)
  frente às demais;
- Servir de base para, no futuro, gerar indicadores de desempenho da
  equipe (retomado na seção *Gestão de Mudanças* abaixo).

**Escopo inicial (MVP):** CRUD completo de tarefas + quadro Kanban visual,
sem autenticação de múltiplos usuários (login único de supervisor).

**Fora do escopo do MVP:** múltiplos perfis de usuário, notificações,
anexos de arquivo — candidatos a versões futuras.

## 2. Metodologia ágil adotada

Adotou-se uma abordagem **híbrida Scrum + Kanban**:

- **Do Kanban**, o fluxo visual contínuo de trabalho (colunas do quadro,
  limite implícito de tarefas em progresso, entrega incremental).
- **Do Scrum**, a organização do backlog em itens pequenos e
  independentes (cada funcionalidade do CRUD foi tratada como um item de
  backlog implementado e "commitado" separadamente) e a prática de
  revisar o escopo ao final de um ciclo (ver seção 6).

Essa combinação é comum em times pequenos de produto interno: o Kanban dá
visibilidade contínua ao cliente/stakeholder, enquanto a quebra em itens
pequenos do Scrum facilita rastrear o que foi entregue a cada commit.

## 3. Arquitetura e stack técnica

```
taskflow-sst/
├── src/
│   ├── __init__.py       # Application Factory (create_app)
│   ├── config.py         # Configurações (dev / testes)
│   ├── models.py         # Modelo Task (SQLAlchemy)
│   ├── routes.py         # Rotas HTTP: páginas + API REST do CRUD
│   ├── templates/        # HTML (Jinja2)
│   └── static/           # CSS e JavaScript (vanilla JS)
├── tests/
│   ├── conftest.py       # Fixtures do pytest (app de teste, client)
│   └── test_tasks.py     # 12 testes automatizados do CRUD
├── docs/
│   ├── diagrama_casos_de_uso.png
│   ├── diagrama_classes.png
│   └── *.puml            # Fontes PlantUML dos diagramas
├── .github/workflows/
│   └── ci.yml            # Pipeline de CI (lint + testes)
├── requirements.txt
└── run.py                # Ponto de entrada da aplicação
```

- **Backend:** Python 3 + Flask (Application Factory) + Flask-SQLAlchemy
- **Banco de dados:** SQLite (arquivo local em desenvolvimento; em memória
  nos testes automatizados)
- **Frontend:** HTML + CSS + JavaScript puro (sem framework), quadro
  Kanban com arrastar-e-soltar (drag-and-drop nativo do HTML5)
- **Testes:** Pytest
- **CI/CD:** GitHub Actions

## 4. Como executar localmente

```bash
# 1. Clonar o repositório
git clone https://github.com/SEU_USUARIO/SEU_REPOSITORIO.git
cd taskflow-sst

# 2. Criar e ativar um ambiente virtual
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate

# 3. Instalar dependências
pip install -r requirements.txt

# 4. Rodar a aplicação
python run.py
```

A aplicação sobe em `http://localhost:5000`.

## 5. Como rodar os testes automatizados

```bash
pip install -r requirements.txt
python -m pytest -v
```

A suíte cobre: criação, listagem (com filtros), atualização, exclusão,
validação de campos obrigatórios e validação de valores inválidos de
status/prioridade — 12 casos de teste no total.

## 6. Gestão de mudanças (simulação de alteração de escopo)

Durante o desenvolvimento, o cliente (startup de logística) solicitou uma
mudança de escopo: além de organizar tarefas, a supervisão pediu uma forma
rápida de **monitorar o desempenho da equipe** — quantas tarefas estão
concluídas, quantas estão atrasadas/críticas — sem precisar contar
manualmente os cartões do quadro.

**Justificativa:** esse indicador não fazia parte do MVP original (que
cobria apenas o CRUD e o quadro Kanban), mas era um requisito citado no
briefing inicial do cliente ("monitorar o desempenho da equipe") que não
havia sido endereçado ainda. Como o impacto técnico era pequeno (um novo
endpoint de agregação, sem alterar o modelo de dados), a equipe optou por
incorporar a mudança no ciclo corrente em vez de adiá-la para uma futura
versão — trade-off típico de projetos ágeis, em que mudanças de escopo de
baixo risco e alto valor percebido pelo cliente são absorvidas dentro da
iteração.

**Como foi tratada no quadro Kanban:** foi criado um novo cartão
("Adicionar endpoint de indicadores de desempenho") diretamente na coluna
**A Fazer**, movido para **Em Progresso** durante a implementação e para
**Concluído** após os testes automatizados correspondentes passarem.

**Implementação:** endpoint `GET /api/dashboard` (ver `src/routes.py`),
que retorna contagem de tarefas por status e por prioridade, além do
total de tarefas críticas em aberto — testado em
`tests/test_dashboard.py`.

## 7. Diagramas UML

Ver pasta `docs/`:

- **Diagrama de Casos de Uso** (`diagrama_casos_de_uso.png`) — atores
  (Supervisor, Membro da Equipe) e suas interações com o sistema.
- **Diagrama de Classes** (`diagrama_classes.png`) — modelo de domínio
  (`Task`) e a camada de persistência.

A importância da modelagem UML neste projeto está em tornar explícitas,
antes da codificação, (a) quem usa o sistema e para quê (casos de uso) e
(b) como os dados se relacionam (classes) — reduzindo retrabalho e
divergências de entendimento entre quem especifica e quem implementa.

## 8. Quadro Kanban (GitHub Projects)

O planejamento de tarefas foi conduzido na aba **Projects** deste
repositório, com colunas **A Fazer**, **Em Progresso** e **Concluído**,
contendo os itens de backlog correspondentes a cada funcionalidade
implementada (ver histórico de commits para o mapeamento 1:1 entre
cartões e commits).

## 9. Licença

Projeto acadêmico, sem fins comerciais.
