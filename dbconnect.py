import psycopg2 as ps
from dotenv import load_dotenv
import os

load_dotenv(".env")
class LearningDB:

    def __init__(self):

        self.__conn = ps.connect(dbname = "LearningDB", user = "postgres", password = os.getenv("PASSWORD"))
        self.__table = "books"

    def get_cursor(self):

        return self.__conn.cursor()
    
    def get_conn(self):

        return self.__conn
    
    def get_table(self):
        return self.__table
    
    def __del__(self):

        self.__conn.close()
