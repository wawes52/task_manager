

class User:
    def __init__(self, id: str, name: str, hashed_password: str):
        self.id: str = id
        self.name: str = name
        self.hashed_password: str = hashed_password
