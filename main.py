from termcolor import colored


def main():
    caption = colored("Age category detector", "green", attrs=["bold"])
    print(caption)

    age = int(input("Enter age: "))

    if age < 0:
        print("Invalid age!")
    elif age < 18:
        print("Category: Child")
    elif age < 65:
        print("Category: Adult")
    else:
        print("Category: Senior")


if __name__ == "__main__":
    main()
