# dao/admin_dao.py

from db import query_one


def login(username, password):

    sql = """
    SELECT *
    FROM admin
    WHERE username=%s
    AND password=%s
    """

    return query_one(
        sql,
        (
            username,
            password
        )
    )