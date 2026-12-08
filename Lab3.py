        selected_domain = selected_domain.lstrip("@")
        return f"{self.name.lower()}@{selected_domain}"

    def count_letters(self):
        """Повертає кількість букв в імені."""
        return len(self.name)

    @property
    def full_name(self):
        """Повертає повну інформацію про користувача."""
        return f"User #{self.my_id}: {self.name} ({self.my_email})"

    def save_to_file(self, filename="users.txt"):
        """Додає інформацію про користувача у файл."""
        with open(filename, "a", encoding="utf-8") as file:
            file.write(self.full_name + "\n")

    @classmethod
    def anonymous_user(cls):
        """Створює анонімного користувача."""
        return cls("Anonymous")

    @staticmethod
    def say_hello(message="Hello to everyone!"):
        """Повертає текст привітання."""
        return f"You say: {message}"


if __name__ == "__main__":
    print("Розпочинаємо створювати об'єкти!")

    # Додайте своє ім'я до списку. Наприклад, замініть "YourName".
    names = ("Bohdan", "Marta", None, "YourName")

    all_names = {name: MyName(name) for name in names}

    for name, me in all_names.items():
        print("*" * 50)
        print("This is object:", me)
        print("This is object attribute:", me.name, "/", me.my_id)
        print("This is property:", me.whoami, "/", me.my_email)
        print("This is instance method:", me.create_email())
        print("Email with another domain:", me.create_email("gmail.com"))
        print("Number of letters:", me.count_letters())
        print("Full information:", me.full_name)
        print("Static method with default:", me.say_hello())
        print("Static method with custom text:",
              me.say_hello("Вітаю всіх студентів!"))
        print("Class variable:", MyName.total_names, "/", me.total_names)
        print("*" * 50)

        # Кожен створений об'єкт додається у файл.
        me.save_to_file()

    print(f"We are done. We created {MyName.total_names} users!")
    print("Кількість елементів у списку names:", len(names))

    # Приклади перевірки некоректного імені:
    # MyName("Ivan123")  # Викличе ValueError
    # MyName("Ivan!")    # Викличе ValueError
