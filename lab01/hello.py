from datetime import date


def main() -> None:
    name = input("Как вас зовут? ").strip()
    birth_year = int(input("Год рождения: "))
    age = date.today().year - birth_year
    print(f"Привет, {name}! На конец этого года вам исполнится {age}.")


if __name__ == "__main__":
    main()
