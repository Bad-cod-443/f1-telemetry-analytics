import psycopg2
import os
from dotenv import load_dotenv

# Подтягиваем пароль и название базы из .env
load_dotenv()

db_config = {
    "host": os.getenv("DB_HOST"),
    "port": os.getenv("DB_PORT"),
    "database": os.getenv("DB_NAME"),
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASSWORD")
}

def seed_database():
    try:
        print("Подключение к базе данных f1_telemetry...")
        conn = psycopg2.connect(**db_config)
        cursor = conn.cursor()

        # Создаем данные для команд
        teams_data = [
            ('Red Bull Racing', 'Honda'),
            ('Mercedes AMG', 'Mercedes'),
            ('Ferrari', 'Ferrari'),
            ('McLaren', 'Mercedes')
        ]
        
        print("Записываем команды...")
        cursor.executemany(
            "INSERT INTO teams (team_name, engine) VALUES (%s, %s);", 
            teams_data
        )

        # Создаем данные для пилотов (team_id указывает на команду)
        pilots_data = [
            ('Max Verstappen', 1),
            ('Sergio Perez', 1),
            ('Lewis Hamilton', 2),
            ('George Russell', 2),
            ('Charles Leclerc', 3),
            ('Lando Norris', 4)
        ]

        print("Записываем пилотов...")
        cursor.executemany(
            "INSERT INTO pilots (pilot_name, team_id) VALUES (%s, %s);",
            pilots_data
        )

        # Сохраняем изменения в базе
        conn.commit()
        print("Данные успешно добавлены!")

    except Exception as e:
        print("Ошибка:", e)
        if 'conn' in locals() and conn:
            conn.rollback()

    finally:
        if 'conn' in locals() and conn:
            cursor.close()
            conn.close()

if __name__ == "__main__":
    seed_database()