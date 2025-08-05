import psycopg2
from config import DB_CONFIG

def execute_query(query, params=None):
    conn = None
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        cur = conn.cursor()
        cur.execute(query, params or ())
        if query.strip().lower().startswith('select'):
            return cur.fetchall()
        conn.commit()
        print("Запит успішно виконано!")
    except Exception as e:
        print(f"Помилка: {e}")
    finally:
        if conn:
            cur.close()
            conn.close()

if __name__ == "__main__":
    print("Завдання користувача з id=1:")
    print(execute_query("SELECT * FROM tasks WHERE user_id = %s;", (1,)))
    
    print("Завдання зі статусом 'new':")
    print(execute_query("SELECT * FROM tasks WHERE status_id = (SELECT id FROM status WHERE name = 'new');"))
    
    execute_query("UPDATE tasks SET status_id = (SELECT id FROM status WHERE name = 'in progress') WHERE id = 1;")
    
    print("Користувачі без завдань:")
    print(execute_query("SELECT * FROM users WHERE id NOT IN (SELECT user_id FROM tasks);"))
    
    execute_query("INSERT INTO tasks (title, status_id, user_id) VALUES ('Нове завдання', 1, 1);")
    
    print("Незавершені завдання:")
    print(execute_query("SELECT * FROM tasks WHERE status_id != (SELECT id FROM status WHERE name = 'completed');"))
    
    execute_query("DELETE FROM tasks WHERE id = 1;")
    
    print("Користувачі з email домену @example.com:")
    print(execute_query("SELECT * FROM users WHERE email LIKE '%@example.com';"))
    
    execute_query("UPDATE users SET fullname = 'Нове Імʼя' WHERE id = 1;")
    
    print("Кількість завдань за статусами:")
    print(execute_query("SELECT status.name, COUNT(tasks.id) FROM status LEFT JOIN tasks ON status.id = tasks.status_id GROUP BY status.name;"))
    
    print("Завдання користувачів з доменом @example.com:")
    print(execute_query("SELECT tasks.* FROM tasks JOIN users ON tasks.user_id = users.id WHERE users.email LIKE '%@example.com';"))
    
    print("Завдання без опису:")
    print(execute_query("SELECT * FROM tasks WHERE description IS NULL;"))
    
    print("Користувачі та завдання в статусі 'in progress':")
    print(execute_query("SELECT users.fullname, tasks.title FROM users INNER JOIN tasks ON users.id = tasks.user_id WHERE tasks.status_id = (SELECT id FROM status WHERE name = 'in progress');"))
    
    print("Кількість завдань у користувачів:")
    print(execute_query("SELECT users.fullname, COUNT(tasks.id) FROM users LEFT JOIN tasks ON users.id = tasks.user_id GROUP BY users.fullname;"))