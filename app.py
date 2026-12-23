from flask import Flask, request, jsonify
from models.task import Task

app = Flask(__name__)

# Armazenamento em memória: os dados são perdidos ao reiniciar o servidor
tasks = []
task_id_control = 1


def find_task(task_id):
    for task in tasks:
        if task.id == task_id:
            return task
    return None


def validate_task_data(data, title_required=False):
    """Retorna uma mensagem de erro, ou None se os dados forem válidos."""
    if not isinstance(data, dict):
        return "O corpo da requisição deve ser um objeto JSON"
    if title_required and "title" not in data:
        return "O campo 'title' é obrigatório"
    if "title" in data and (not isinstance(data["title"], str) or not data["title"].strip()):
        return "O campo 'title' deve ser um texto não vazio"
    if "description" in data and not isinstance(data["description"], str):
        return "O campo 'description' deve ser um texto"
    if "completed" in data and not isinstance(data["completed"], bool):
        return "O campo 'completed' deve ser true ou false"
    return None


@app.route('/tasks', methods=['POST'])
def create_task():
    global task_id_control
    data = request.get_json(silent=True)
    error = validate_task_data(data, title_required=True)
    if error:
        return jsonify({"message": error}), 400

    new_task = Task(id=task_id_control, title=data['title'], description=data.get("description", ""))
    task_id_control += 1
    tasks.append(new_task)
    return jsonify({"message": "Nova tarefa criada com sucesso!", "id": new_task.id})


@app.route('/tasks', methods=['GET'])
def get_tasks():
    task_list = [task.to_dict() for task in tasks]
    return jsonify({"tasks": task_list, "total_tasks": len(task_list)})


@app.route('/tasks/<int:id>', methods=['GET'])
def get_task(id):
    task = find_task(id)
    if task is None:
        return jsonify({"message": "Nenhum registro localizado"}), 404
    return jsonify(task.to_dict())


@app.route('/tasks/<int:id>', methods=['PUT'])
def update_task(id):
    task = find_task(id)
    if task is None:
        return jsonify({"message": "Nenhum registro localizado"}), 404

    data = request.get_json(silent=True)
    error = validate_task_data(data)
    if error:
        return jsonify({"message": error}), 400

    # Campos não enviados mantêm o valor atual
    task.title = data.get('title', task.title)
    task.description = data.get('description', task.description)
    task.completed = data.get('completed', task.completed)
    return jsonify({"message": "Tarefa atualizada com sucesso!"})


@app.route('/tasks/<int:id>', methods=['DELETE'])
def delete_task(id):
    task = find_task(id)
    if task is None:
        return jsonify({"message": "Nenhum registro localizado"}), 404

    tasks.remove(task)
    return jsonify({"message": "Tarefa removida com sucesso!"})


if __name__ == "__main__":
    app.run(debug=True)  # Isso serve apenas para desenvolvimento local
