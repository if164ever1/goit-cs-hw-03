import psycopg2
from faker import Faker
import random
from config import DB_CONFIG

fake = Faker()

def seed_db():
    conn = None
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        cur = conn.cursor()
        
        statuses = ['new', 'in progress', 'completed']
        for status in statuses:
            cur.execute("INSERT INTO status (name) VALUES (%s) ON CONFLICT (name) DO NOTHING;", (status,))
        
        users = []
        for _ in range(10):
            fullname = fake.name()
            email = fake.email()
            cur.execute("INSERT INTO users (fullname, email) VALUES (%s, %s) RETURNING id;", (fullname, email))
            user_id = cur.fetchone()[0]
            users.append(user_id)
        
        for _ in range(20):
            title = fake.sentence(nb_words=4)
            description = fake.text() if random.choice([True, False]) else None
            status_id = random.randint(1, 3)
            user_id = random.choice(users)
            cur.execute(
                "INSERT INTO tasks (title, description, status_id, user_id) VALUES (%s, %s, %s, %s);",
                (title, description, status_id, user_id)
            )
        
        conn.commit()
        print("Дані успішно додано!")
    except Exception as e:
        print(f"Помилка: {e}")
    finally:
        if conn:
            cur.close()
            conn.close()

if __name__ == "__main__":
    seed_db()