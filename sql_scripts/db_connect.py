import sqlite3

# Создание коннекта, БД и курсора
connect = sqlite3.connect('test_tasks.db')
cursor = connect.cursor()
