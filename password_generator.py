import random
import string


class PasswordGenerator:
    def __init__(self, length=12, use_symbols=False):
        self.length = length
        self.use_symbols = use_symbols
        if self.use_symbols:
            self.characters = string.ascii_letters + string.digits + string.punctuation
        else:
            self.characters = string.ascii_letters + string.digits

    def generate_password(self):
        password = ''.join(random.choice(self.characters)
                           for _ in range(self.length))
        return password


def main():
    amount = int(input("How many passwords do you want to generate? "))
    length = int(input("Enter the desired password length: "))
    use_symbols = input("Include symbols? (y/n): ").lower() == 'y'
    generator = PasswordGenerator(length=length, use_symbols=use_symbols)
    for _ in range(amount):
        password = generator.generate_password()
        print(f"Generated Password: {password}")


if __name__ == "__main__":
    main()
