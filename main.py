import psycopg2
connection=psycopg2.connect(
    host='localhost',
    user='postgres',
    password='123',
    dbname='postgres'
)
cursor=connection.cursor()

class Teacher:
