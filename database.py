import sqlite3


def initialize_database():
    #creates a new table if it dosnt exists
    connection = sqlite3.connect("weather.db")
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS weather_records (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            city TEXT,
            temperature REAL,
            humidity REAL
        )
    """)

    connection.commit()
    connection.close()


def save_weather(city, temperature, humidity):
    #inserts new weather details
    connection = sqlite3.connect("weather.db")
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO weather_records (city, temperature, humidity)
        VALUES (?, ?, ?)
    """, (city, temperature, humidity))

    connection.commit()
    connection.close()