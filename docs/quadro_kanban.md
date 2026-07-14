# Quadro Kanban — GitHub Projects

Este documento mapeia os cartões criados na aba **Projects** do repositório
para os commits correspondentes, servindo de referência para o print
comentado exigido na entrega (Parte Teórica, item "Prints comentados do
GitHub").

Ao montar o quadro no GitHub Projects, crie 3 colunas — **To Do**, **In
Progress**, **Done** — e um cartão para cada linha abaixo, todos já na
coluna **Done** (pois o desenvolvimento já ocorreu), exceto o último grupo,
que representa a mudança de escopo tratada em tempo real:

| # | Cartão (sugestão de título) | Commit correspondente |
|---|---|---|
| 1 | Estruturar repositório e documentação inicial | `chore: inicializa repositório com .gitignore e README básico` |
| 2 | Definir estrutura de pastas (/src, /tests, /docs) | `chore: define estrutura de diretórios do projeto` |
| 3 | Criar esqueleto da aplicação Flask | `feat: adiciona esqueleto da aplicação Flask` |
| 4 | Modelar entidade Task | `feat: cria modelo de dados Task` |
| 5 | Implementar Create/Read do CRUD | `feat: implementa endpoints Create e Read do CRUD` |
| 6 | Implementar Update/Delete do CRUD | `feat: implementa endpoints Update e Delete` |
| 7 | Construir o quadro Kanban (frontend) | `feat: adiciona frontend do quadro Kanban` |
| 8 | Escrever testes automatizados do CRUD | `test: adiciona suíte de testes automatizados` |
| 9 | Configurar pipeline de CI | `ci: configura pipeline no GitHub Actions` |
| 10 | Documentar metodologia e arquitetura | `docs: documenta objetivo, metodologia, arquitetura` |
| 11 | **[Mudança de escopo]** Endpoint de indicadores de desempenho | `feat: simula mudança de escopo solicitada pelo cliente` |
| 12 | **[Mudança de escopo]** Testes do endpoint de dashboard | `test: adiciona testes automatizados para o novo endpoint de dashboard` |
| 13 | Adicionar diagramas UML à documentação | `docs: adiciona diagramas UML` |

## Roteiro sugerido para o print do CI funcionando

1. Acesse a aba **Actions** do repositório após o primeiro `git push`.
2. Abra a execução do workflow **CI - TaskFlow**.
3. Capture a tela mostrando os dois jobs (Python 3.11 e 3.12) com status
   verde (✔) e a etapa "Rodar testes automatizados (pytest)" expandida,
   mostrando as 14 asserções passando.
