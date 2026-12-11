import pymysql


def db_connnect():
    return pymysql.connect(
        host='localhost',
        user='root',
        password='',
        database='demo_exam_10',
    )
