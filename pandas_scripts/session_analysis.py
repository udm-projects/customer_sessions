from sql_scripts.db_connect import connect

import pandas as pd


def create_dataframes():
    clients_df = pd.read_sql_query("SELECT * FROM Clients", connect)
    sessions_df = pd.read_sql_query("SELECT * FROM Sessions", connect)
    stations_df = pd.read_sql_query("SELECT * FROM BaseStations", connect)
    print("Созданы 3 датафрейма из БД")

    return clients_df, sessions_df, stations_df


def get_query_results():
    clients_df, sessions_df, base_stations_df = create_dataframes()

    result = (
        sessions_df
        .merge(clients_df[['client_id', 'category']], on='client_id')
        .merge(base_stations_df[['station_id', 'region']], on='station_id')
        .assign(month=lambda x: pd.to_datetime(x['date_time']).dt.strftime('%Y-%m'))
        .groupby(['category', 'region', 'month'], as_index=False)
        .agg(session_count=('session_id', 'count'))
        .rename(columns={'category': 'client_category'})
        .sort_values(['month', 'client_category', 'session_count'],
                     ascending=[True, True, False])
    )
    print("Выполнен скрипт-запрос pandas")
    return result


def print_pandas_query_results():
    result = get_query_results()
    print("Вывод данных на экран \n")
    print("_" * 100)
    print(result)
    print("_" * 100)
