import sqlite3 #подключение модуля для работы с бд
conn = sqlite3.connect("my_data.db") #подключение к определенной бд
# если ее нет, программа ее создаст
cur = conn.cursor()  #для выполнения запросов
cur.execute("""
CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            name TEXT,
            age INTEGER
            )
""") 
#с помощью метода execute любой запрос на языке sql можно выполнить
conn.commit() #фиксация изменений
conn.close() #закрываем соединение