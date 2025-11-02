from sql_scripts.tables_creation import create_tables
from sql_scripts.data_insertion import insert_data
from sql_scripts.session_analysis import print_sql_query_results
from sql_scripts.db_connect import connect
from pandas_scripts.session_analysis import print_pandas_query_results


def task_1():
    """
    Создайте базу данных (SQLite или MySQL) c данными таблицами.
    Напишите SQL-запрос для определения количества сессий за месяц
    у различных категорий клиентов в разных регионах
    """
    print("Начало выполнения задания 1 \n")

    create_tables()
    print("Все таблицы созданы успешно \n")

    insert_data()
    print("Все таблицы успешно наполнены данными \n")

    print_sql_query_results()
    print("Конец выполнения задания 1 \n")


def task_2():
    """
    Используя Pandas, создайте три DataFrame с данными таблицами.
    Напишите python-скрипт для определения количества сессий за месяц
    у различных категорий клиентов в разных регионах
    """
    print("Начало выполнения задания 2 \n")
    print_pandas_query_results()
    print("Конец выполнения задания 2")


if __name__ == '__main__':
    task_1()
    task_2()
    connect.close()
