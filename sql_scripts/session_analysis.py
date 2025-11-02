from .db_connect import cursor

query = '''
SELECT 
    c.category AS client_category,
    bs.region,
    strftime('%Y-%m', s.date_time) AS month,
    COUNT(s.session_id) AS session_count
FROM Sessions s
INNER JOIN Clients c ON s.client_id = c.client_id
INNER JOIN BaseStations bs ON s.station_id = bs.station_id
GROUP BY 
    c.category, 
    bs.region, 
    strftime('%Y-%m', s.date_time)
ORDER BY 
    month, client_category, session_count DESC
'''


def get_query_results():
    try:
        print("Выполняю запрос к таблицам")
        cursor.execute(query)
        return cursor.fetchall()
    except Exception as err:
        print(f"Ошибка при выполнении запроса к таблицам: {err}")
        return


def print_sql_query_results():
    results = get_query_results()
    print("Вывод данных на экран \n")
    if results:
        print("_" * 100)
        print("client_category \t\t region \t\t\t month \t\t session_count")
        for row in results:
            print(f"{row[0]:9} \t\t {row[1]:2} \t\t {row[2]:16} {row[3]}")
        print("_" * 100)
    else:
        print("Нет данных к выводу на экран")