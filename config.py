"""
config.py - Konfigurasi koneksi database
"""
import mysql.connector
from contextlib import contextmanager

class DatabaseConfig:
    """Kelas untuk konfigurasi database"""
    
    def __init__(self, host='127.0.0.1', user='root', password='', 
                 database='job_posting_ner_indonesian', port=3306):
        self.host = host
        self.user = user
        self.password = password
        self.database = database
        self.port = port
    
    def get_connection(self):
        """Membuat koneksi database"""
        try:
            connection = mysql.connector.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                database=self.database,
                port=self.port,
                charset='utf8mb4',
                use_unicode=True
            )
            return connection
        except Exception as e:
            print(f"Error koneksi database: {e}")
            raise
    
    @contextmanager
    def get_cursor(self, dictionary=True):
        """Context manager untuk cursor database"""
        connection = self.get_connection()
        cursor = connection.cursor(dictionary=dictionary)
        try:
            yield cursor
            connection.commit()
        except Exception as e:
            connection.rollback()
            raise
        finally:
            cursor.close()
            connection.close()