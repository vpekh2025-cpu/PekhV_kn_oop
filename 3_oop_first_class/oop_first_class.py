class MyName:
    """Опис класу / Документація"""
    total_names = 0  # Class Variable

    def __init__(self, name=None) -> None:
        """Ініціалізація класу"""
        if name is None:
            raw_name = self.anonymous_user().name
        else:
            raw_name = str(name)
            # Перевірка, чи ім'я містить лише літери
            if not raw_name.isalpha():
                raise ValueError("Ім'я може містити лише літери!")

        # Завжди з великої літери
        self.name = raw_name.capitalize()
        MyName.total_names += 1  # modify class variable
        self.my_id = self.total_names

    @property
    def whoami(self) -> str:
        """Class property: повертаємо ім'я"""
        return f"My name is {self.name}"

    @property
    def my_email(self) -> str:
        """Class property: повертаємо емейл"""
        return self.create_email()

    @property
    def full_name(self) -> str:
        """Class property: повертаємо форматований рядок користувача"""
        return f"User #{self.my_id}: {self.name} ({self.my_email})"

    def create_email(self, domain="itcollege.lviv.ua") -> str:
        """Instance method: створення пошти з можливістю змінити домен"""
        return f"{self.name}@{domain}"

    def name_length(self) -> int:
        """Instance method: підрахунок кількості букв в імені"""
        return len(self.name)

    def save_to_file(self, filename="users.txt") -> None:
        """Instance method: збереження запису про користувача у файл"""
        with open(filename, "a", encoding="utf-8") as f:
            f.write(self.full_name + "\n")

    @classmethod
    def anonymous_user(cls):
        """Class method"""
        return cls("Anonymous")

    @staticmethod
    def say_hello(message="Hello to everyone!") -> str:
        """Static method"""
        return f"You say: {message}"


print("Розпочинаємо створювати об'єкти!")
names = ("Bohdan", "Marta", "volodymyr", None)
all_names = {name: MyName(name) for name in names}

for name, me in all_names.items():
    print(f"""{">*<"*20}
This is object: {me}
This is object attribute: {me.name} / {me.my_id}
Full info: {me.full_name}
Letters count in name: {me.name_length()}
This is {type(MyName.whoami)}: {me.whoami} / {me.my_email}
Custom domain email: {me.create_email("gmail.com")}
This is {type(me.create_email)} call: {me.create_email()}
This is static {type(MyName.say_hello)} with custom text: {me.say_hello("Привіт, світе ООП!")}
This is class variable {type(MyName.total_names)}: from class {MyName.total_names} / from object {me.total_names}
{"<*>"*20}""")
    # Зберігаємо інформацію у файл users.txt
    me.save_to_file()

print(f"We are done. We create {me.total_names} names! ??? Why {MyName.total_names}?")
print(f"Кількість елементів у кортежі names: {len(names)}, а створених об'єктів: {MyName.total_names}")

# Перевірка валідації (обробка помилки при введенні цифр/символів)
try:
    invalid_user = MyName("Volodymyr123")
except ValueError as e:
    print(f"\nПеревірка валідації спрацювала успішно: {e}")