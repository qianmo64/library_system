# db.py

import pymysql

from config import *


def get_conn():
    """
    获取数据库连接
    """

    conn = pymysql.connect(
        host=DB_HOST,
        port=DB_PORT,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME,
        charset=DB_CHARSET
    )

    return conn


def execute(sql, params=None):
    """
    增删改
    """

    conn = get_conn()

    try:

        cursor = conn.cursor()

        cursor.execute(sql, params)

        conn.commit()

        return True

    except Exception as e:

        conn.rollback()

        print("数据库执行错误：", e)

        return False

    finally:

        conn.close()


def query(sql, params=None):
    """
    查询多条
    """

    conn = get_conn()

    try:

        cursor = conn.cursor()

        cursor.execute(sql, params)

        result = cursor.fetchall()

        return result

    except Exception as e:

        print("查询错误：", e)

        return []

    finally:

        conn.close()


def query_one(sql, params=None):
    """
    查询单条
    """

    conn = get_conn()

    try:

        cursor = conn.cursor()

        cursor.execute(sql, params)

        result = cursor.fetchone()

        return result

    except Exception as e:

        print("查询错误：", e)

        return None

    finally:

        conn.close()