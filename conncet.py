import pymysql


def db_connect():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="",
        database="demo_exam_10",
    )


def add_role():
    conn = db_connect()
    with conn.cursor() as cursor:
        cursor.execute("insert into role (title) values ('Пользователь')")

    conn.commit()
    conn.close()


def check_user(login, password):
    conn = db_connect()
    with conn.cursor() as cursor:
        cursor.execute(
            "select * from user where name = %s and password = %s", (login, password)
        )
        user = cursor.fetchone()

    conn.close()

    return user


def get_all_products():
    conn = db_connect()
    with conn.cursor() as cursor:
        cursor.execute("""select p.id, p.title,c.title,m.title,p.count,p.unit,p.price
        from product p
        join category c on p.id_category = c.id
        join manufacturer m  on p.id_manufacturer = m.id""")
    conn.close()
    return cursor.fetchall()


def get_product_by_id(product_id):
    conn = db_connect()
    with conn.cursor() as cursor:
        cursor.execute(
            """SELECT p.id,p.title,c.title,m.title,p.ingredients,p.unit,p.price,p.imgs,p.count
        from product p
        JOIN category c on p.id_category = c.id
        JOIN manufacturer m on p.id_manufacturer = m.id
        WHERE p.id = %s""",
            (product_id),
        )
    conn.close()
    return cursor.fetchone()


def set_product(
    title,
    id_category,
    id_manufacturer,
    ingredients,
    unit,
    price,
    imgs,
    count,
):
    conn = db_connect()
    with conn.cursor() as cursor:
        cursor.execute(
            """
            INSERT INTO `product`(`title`, `id_category`, `id_manufacturer`, `ingredients`, `unit`, `price`, `imgs`, `count`)
            VALUES (%s,%s,%s,%s,%s,%s,%s,%s)""",
            (
                title,
                id_category,
                id_manufacturer,
                ingredients,
                unit,
                price,
                imgs,
                count,
            ),
        )

    conn.commit()
    conn.close()


def get_all_categorues():
    conn = db_connect()
    with conn.cursor() as cursor:
        cursor.execute("""SELECT `id`, `title` FROM `category` """)
        result = cursor.fetchall()
        return result

    conn.close()


def get_all_manufactures():
    conn = db_connect()
    with conn.cursor() as cursor:
        cursor.execute("""SELECT `id`, `title` FROM `manufacturer` """)
        result = cursor.fetchall()
        return result

    conn.close()


def delete_product(product_id):
    conn = db_connect()

    with conn.cursor() as cursor:
        cursor.execute(
            """
                DELETE FROM `product` WHERE id = %s
                """,
            (product_id),
        )

    conn.commit()
    conn.close()


def update_product(
    product_id,
    title,
    id_category,
    id_manufacturer,
    ingredients,
    unit,
    price,
    imgs,
    count,
):
    conn = db_connect()

    with conn.cursor() as cursor:
        sql = """
                UPDATE `product`
                SET `title` = %s,
                    `id_category` = %s,
                    `id_manufacturer` = %s,
                    `ingredients` = %s,
                    `unit` = %s,
                    `price` = %s,
                    `imgs` = %s,
                    `count` = %s
                WHERE `id` = %s
            """
        cursor.execute(
            sql,
            (
                title,
                id_category,
                id_manufacturer,
                ingredients,
                unit,
                price,
                imgs,
                count,
                product_id,
            ),
        )
    conn.commit()
    conn.close()
