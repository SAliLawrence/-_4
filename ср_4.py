class User:
    count = 0

    def __init__(self, name: str, login: str, password: str, grade: int):
        self._name = name
        self._login = login
        self._password = password

        if isinstance(grade, int) and grade > 0:
            self._grade = grade
        else:
            raise ValueError('grade должен быть больше 0')

        User.count += 1

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        self._name = value

    @property
    def login(self):
        return self._login

    @login.setter
    def login(self, value):
        print('Невозможно изменить логин!')

    @property
    def password(self):
        return '********'

    @password.setter
    def password(self, value):
        self._password = value

    @property
    def grade(self):
        print('Неизвестное свойство grade')
        return None

    @grade.setter
    def grade(self, value):
        print('Неизвестное свойство grade')

    def show_info(self):
        print(f'Name: {self.name}, Login: {self.login}')

    def __eq__(self, other):
        if isinstance(other, User):
            return self._grade == other._grade
        return False

    def __lt__(self, other):
        if isinstance(other, User):
            return self._grade < other._grade
        return False

    def __gt__(self, other):
        if isinstance(other, User):
            return self._grade > other._grade
        return False


class SuperUser(User):
    count = 0

    def __init__(self, name: str, login: str, password: str, role: str, grade: int):
        super().__init__(name, login, password, grade)
        self._role = role
        SuperUser.count += 1

    @property
    def role(self):
        return self._role

    @role.setter
    def role(self, value):
        self._role = value

    def show_info(self):
        print(f"Name: {self.name}, Login: {self.login}, Role: {self.role}")
