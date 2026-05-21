import psycopg2
import os
import random
from dotenv import load_dotenv

load_dotenv()

db_config = {
    "host": os.getenv("DB_HOST"),
    "port": os.getenv("DB_PORT"),
    "database": os.getenv("DB_NAME"),
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASSWORD")
}

def generate_laps():
    try:
        conn = psycopg2.connect(**db_config)
        cursor = conn.cursor()

        # 1. Создаем две гонки: сухую Монцу и дождливый Спа
        print("Записываем трассы...")
        races_data = [
            ('Monza', 'Sunny', 35.5),
            ('Spa', 'Rainy', 18.0)
        ]
        cursor.executemany(
            "INSERT INTO races (track_name, weather_condition, track_temp_celsius) VALUES (%s, %s, %s);", 
            races_data
        )

        # 2. Вытаскиваем из базы ID всех наших пилотов и гонок
        cursor.execute("SELECT pilot_id FROM pilots;")
        pilots = [row[0] for row in cursor.fetchall()] # Получаем список [1, 2, 3, 4, 5, 6]

        cursor.execute("SELECT race_id, weather_condition FROM races;")
        races = cursor.fetchall()

        # 3. Генерируем круги (Data Science магия)
        telemetry_data = []
        
        for race_id, weather in races:
            # Если дождь - едем медленнее и на мокрых шинах
            base_time = 80.0 if weather == 'Sunny' else 95.0
            tire = 'Soft' if weather == 'Sunny' else 'Wet'

            for pilot_id in pilots:
                for lap in range(1, 21): # Каждый пилот проедет по 20 кругов
                    # Формула времени: базовая скорость + износ шин (чем больше круг, тем медленнее) + рандом
                    lap_time = base_time + (lap * 0.1) + random.uniform(-0.5, 1.5)
                    
                    # Собираем данные в одну кучу: (гонка, пилот, круг, время, шины)
                    telemetry_data.append((race_id, pilot_id, lap, round(lap_time, 3), tire))

        # 4. Заливаем всю сгенерированную дату в таблицу
        print(f"Загружаем {len(telemetry_data)} строк телеметрии в базу...")
        cursor.executemany(
            "INSERT INTO lap_telemetry (race_id, pilot_id, lap_number, lap_time_seconds, tire_compound) VALUES (%s, %s, %s, %s, %s);",
            telemetry_data
        )

        conn.commit()
        print("Телеметрия успешно загружена! Мы готовы к аналитике.")

    except Exception as e:
        print("Ошибка:", e)
        if 'conn' in locals() and conn:
            conn.rollback()
    finally:
        if 'conn' in locals() and conn:
            cursor.close()
            conn.close()

if __name__ == "__main__":
    generate_laps()