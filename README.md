# tasks-flask-crud

API REST simples para gerenciamento de tarefas (CRUD), feita com Python e Flask.

> As tarefas ficam apenas em memória: ao reiniciar o servidor, os dados são perdidos.

## Requisitos

- Python 3.10 ou superior

## Instalação

```bash
git clone https://github.com/bcampagnoli/tasks-flask-crud.git
cd tasks-flask-crud
python -m venv .venv
```

Ative o ambiente virtual:

- Windows (PowerShell): `.venv\Scripts\Activate.ps1`
- Linux/macOS: `source .venv/bin/activate`

Instale as dependências:

```bash
pip install -r requirements.txt
```

## Execução

```bash
python app.py
```

A API fica disponível em `http://127.0.0.1:5000`. O servidor roda em modo debug, indicado somente para desenvolvimento local.

## Endpoints

| Método | Rota          | Descrição                  | Respostas     |
|--------|---------------|----------------------------|---------------|
| POST   | `/tasks`      | Cria uma tarefa            | 200, 400      |
| GET    | `/tasks`      | Lista todas as tarefas     | 200           |
| GET    | `/tasks/<id>` | Busca uma tarefa pelo id   | 200, 404      |
| PUT    | `/tasks/<id>` | Atualiza uma tarefa        | 200, 400, 404 |
| DELETE | `/tasks/<id>` | Remove uma tarefa          | 200, 404      |

### Campos da tarefa

| Campo         | Tipo    | Observação                                         |
|---------------|---------|----------------------------------------------------|
| `id`          | inteiro | Gerado automaticamente                             |
| `title`       | texto   | Obrigatório na criação; não pode ser vazio         |
| `description` | texto   | Opcional; padrão `""`                              |
| `completed`   | boolean | Começa como `false`; alterado somente pelo `PUT`   |

No `PUT`, os campos não enviados mantêm o valor atual.

### Exemplos

Criar uma tarefa (`POST /tasks`):

```json
{
  "title": "Estudar Flask",
  "description": "Criar uma API"
}
```

Resposta:

```json
{
  "id": 1,
  "message": "Nova tarefa criada com sucesso!"
}
```

Marcar como concluída (`PUT /tasks/1`):

```json
{
  "completed": true
}
```

Listar as tarefas (`GET /tasks`):

```json
{
  "tasks": [
    {
      "completed": true,
      "description": "Criar uma API",
      "id": 1,
      "title": "Estudar Flask"
    }
  ],
  "total_tasks": 1
}
```

## Testes

```bash
pytest
```

Os testes usam o cliente de testes do Flask, portanto não é preciso iniciar o servidor.

## Estrutura

```
├── app.py            # Aplicação e rotas
├── models/
│   └── task.py       # Modelo Task
├── test_app.py       # Testes
└── requirements.txt  # Dependências
```
