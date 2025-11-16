import sqlite3
from dataclasses import field

from fastapi import FastAPI, HTTPException
from database import get_db_connection
from schemas import TaskResponse, TaskCreate, TaskUpdate
from typing import List, Optional, Literal


app = FastAPI()


@app.post('/tasks', response_model=TaskResponse)
def task_create(task: TaskCreate):
    connect = None
    try:
        connect = get_db_connection()
        cursor = connect.cursor()
        query = '''INSERT INTO tasks (title, description, status) VALUES (?, ?, ?)'''
        cursor.execute(query, (task.title, task.description, task.status, ))
        connect.commit()

        task_id = cursor.lastrowid
        query = '''SELECT * FROM tasks WHERE id = ?'''
        cursor.execute(query, (task_id, ))
        result = cursor.fetchone()
        return TaskResponse(**dict(result))

    except sqlite3.Error as e:
        raise HTTPException(status_code=500, detail=f'Error database {str(e)}')

    finally:
        if connect:
            connect.close()


@app.get('/tasks', response_model=List[TaskResponse])
def get_tasks(
        status: Optional[Literal['pending', 'in_progress', 'done']] = None,
        sort: Optional[str] = None
        ):
    connect = None
    try:
        connect = get_db_connection()
        cursor = connect.cursor()

        if status:
            query = '''SELECT * FROM tasks WHERE status = ?'''
        else:
            query = '''SELECT * FROM tasks'''
        if sort:
            if sort.startswith('-'):
                field = sort[1:]
                direction = 'DESC'
            else:
                field = sort
                direction = 'ASC'
            query += f' ORDER BY {field} {direction}'

        if status:
            cursor.execute(query, (status, ))
        else:
            cursor.execute(query)
        result = cursor.fetchall()
        return [TaskResponse(**dict(row)) for row in result]

    except sqlite3.Error as e:
        raise HTTPException(status_code=500, detail=f'Error database {str(e)}')
    finally:
        if connect:
            connect.close()


@app.get('/tasks/{task_id}', response_model=TaskResponse)
def get_task(task_id: int):
    connect = None
    try:
        connect = get_db_connection()
        cursor = connect.cursor()

        query = '''SELECT * FROM tasks WHERE id = ?'''
        cursor.execute(query, (task_id, ))
        result = cursor.fetchone()
        return TaskResponse(**dict(result))

    except sqlite3.Error as e:
        raise HTTPException(status_code=500, detail=f'Error database {str(e)}')
    finally:
        if connect:
            connect.close()


@app.delete('/tasks/{task_id}')
def task_delete(task_id: int):
    connect = None
    try:
        connect = get_db_connection()
        cursor = connect.cursor()

        query = '''DELETE FROM tasks WHERE id = ?'''
        cursor.execute(query, (task_id,))
        connect.commit()
        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail='Task not found!')
        return {'status': 'Task deleted!'}

    except sqlite3.Error as e:
        raise HTTPException(status_code=500, detail=f'Error database {str(e)}')
    finally:
        if connect:
            connect.close()


@app.patch('/tasks/{task_id}', response_model=TaskResponse)
def task_update(task_id: int, task_update: TaskUpdate):
    connect = None
    try:
        connect = get_db_connection()
        cursor = connect.cursor()

        query = '''SELECT * FROM tasks WHERE id = ?'''
        cursor.execute(query, (task_id, ))
        result = cursor.fetchone()
        if not result:
            raise HTTPException(status_code=404, detail='Task not found')

        updates = []
        values = []
        if task_update.title is not None:
            updates.append('title = ?')
            values.append(task_update.title)

        if task_update.description is not None:
            updates.append('description = ?')
            values.append(task_update.description)

        if task_update.status is not None:
            updates.append('status = ?')
            values.append(task_update.status)

        if not updates:
            return {'message': 'Nothing to update'}

        query = f"UPDATE tasks SET {', '.join(updates)} WHERE id = ?"
        values.append(task_id)
        cursor.execute(query, tuple(values))
        connect.commit()

        query = '''SELECT * FROM tasks WHERE id = ?'''
        cursor.execute(query, (task_id, ))
        result = cursor.fetchone()
        return TaskResponse(**dict(result))

    except sqlite3.Error as e:
        raise HTTPException(status_code=500, detail=f'Database error {str(e)}')
    finally:
        if connect:
            connect.close()


