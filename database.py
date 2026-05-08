import psycopg2
from config import DB_CONFIG


class Database:
    def __init__(self):
        self.config = DB_CONFIG

    def get_connection(self):
        return psycopg2.connect(**self.config)

    def test_connection(self):
        connection = None

        try:
            connection = self.get_connection()
            return True, "Подключение к базе данных выполнено успешно."

        except Exception as error:
            return False, str(error)

        finally:
            if connection is not None:
                connection.close()

    def fetch_all(self, query, params=None):
        if params is None:
            params = ()

        connection = None

        try:
            connection = self.get_connection()
            cursor = connection.cursor()

            cursor.execute(query, params)

            columns = [description[0] for description in cursor.description]
            rows = cursor.fetchall()

            cursor.close()

            return columns, rows

        finally:
            if connection is not None:
                connection.close()