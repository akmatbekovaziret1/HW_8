task_table = """
    CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        task TEXT NOT NULL,
        completed INTEGER DEFAULT 0
    )
"""

insert_task = """
    INSERT INTO tasks (task)
    VALUES (?)
"""

select_task = """
    SELECT id, task, completed
    FROM tasks
    ORDER BY id DESC
"""

select_tasks_completed = """
    SELECT id, task, completed
    FROM tasks
    WHERE completed = 1
"""

select_tasks_uncompleted = """
    SELECT id, task, completed
    FROM tasks
    WHERE completed = 0
"""

update_task_name = """
    UPDATE tasks
    SET task = ?
    WHERE id = ?
"""

update_task_completed = """
    UPDATE tasks
    SET completed = ?
    WHERE id = ?
"""

delete_task = """
    DELETE FROM tasks
    WHERE id = ?
"""