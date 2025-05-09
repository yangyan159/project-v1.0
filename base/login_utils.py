
# login_utils.py

class LoginUtils:
    def __init__(self):
        # 初始化时可以设置一些默认值或加载配置
        self.users = {
            # 示例用户数据，实际中应从数据库加载
            "user1": "password1",
            "user2": "password2"
        }
        self.current_user = None

    def authenticate(self, username, password):
        """
        验证用户名和密码是否匹配。

        :param username: 用户名
        :param password: 密码
        :return: 如果验证成功返回 True，否则返回 False
        """
        if username in self.users and self.users[username] == password:
            self.current_user = username
            return True
        return False

    def is_logged_in(self):
        """
        检查当前是否有用户登录。

        :return: 如果有用户登录返回 True，否则返回 False
        """
        return self.current_user is not None