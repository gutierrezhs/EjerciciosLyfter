from datetime import date, datetime

class User:
    def __init__(self, date_of_birth):
        self.date_of_birth = date_of_birth
        

    @property
    def age(self):
        today = date.today()
        return (
            today.year
            - self.date_of_birth.year
            - (
                (today.month, today.day)
                < (self.date_of_birth.month, self.date_of_birth.day)
            )
        )


def is_adult(func):
    def wrapper(user):
        if user.age < 18:
            raise ValueError(f"The user is {user.age} years old. The user is a minor.")
        func(user)
    return wrapper


@is_adult
def create_user(user):
    print(f"The user is {user.age} years old. The user is an adult.")

try:
    user = User(date(1969,10,14))
    create_user(user)
except ValueError as ex:
    print(ex)
