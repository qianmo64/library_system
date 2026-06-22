# service/auth_service.py

from dao.admin_dao import login


def user_login(
        username,
        password
):

    if username.strip() == "":
        return False, "用户名不能为空"

    if password.strip() == "":
        return False, "密码不能为空"

    result = login(
        username,
        password
    )

    if result:
        return True, "登录成功"

    return False, "用户名或密码错误"