from .db_connect import cursor


clients_sql = '''
CREATE TABLE Clients (
    client_id INTEGER PRIMARY KEY,
    category TINYINT NOT NULL
)
'''

sessions_sql = '''
CREATE TABLE Sessions (
    session_id INTEGER PRIMARY KEY,
    date_time DATETIME NOT NULL,
    client_id INTEGER NOT NULL REFERENCES Clients(client_id),
    station_id INTEGER NOT NULL REFERENCES BaseStations(station_id)
)
'''


base_stations_sql = '''
CREATE TABLE BaseStations (
    station_id INTEGER,
    date DATE,
    region TEXT NOT NULL,
    latitude DECIMAL(6, 4) NOT NULL,
    longitude DECIMAL(7, 4) NOT NULL,
    PRIMARY KEY (station_id, date)
)
'''

# create_tables_scripts = {
#     'clients': clients_sql,
#     'sessions': sessions_sql,
#     'base_stations': base_stations_sql
# }


def create_tables():
    try:
        cursor.execute(clients_sql)
        print("Таблица с клиентами создана успешно")

        cursor.execute(sessions_sql)
        print("Таблица с сессиями создана успешно")

        cursor.execute(base_stations_sql)
        print("Таблица с базовыми станциями создана успешно")
    except Exception as err:
        print(f"Ошибка при создании таблиц: {err}")
