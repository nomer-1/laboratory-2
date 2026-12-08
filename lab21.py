def __init__(self, name=None, email_domain="itcollege.lviv.ua"):

    if name is None:
        name = "Anonymous"

    if not isinstance(name, str) or not name.isalpha():
        raise ValueError("Ім'я може містити лише літери!")

    self.name = name.capitalize()
    self.email_domain = email_domain.lstrip("@")

    MyName.total_names += 1
    self.my_id = MyName.total_names
