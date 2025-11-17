# Написать запрос для создания таблицы. 
# Название tasks
# Столбцы: 
# id, task
# id - уникальный ключ и автосоздания 
# task - тип text

CREATE_TASKS = """
    CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT, 
        task TEXT NOT NULL
    )
"""


INSERT_TASK = "INSERT INTO tasks (task) VALUES (?)"

SELECT_TASKS = "SELECT id, task FROM tasks"

UPDATE_TASK = "UPDATE tasks SET task = ? WHERE id = ?"

DELETE_TASK = "DELETE FROM tasks WHERE id = ?"