from termcolor import colored

def main():
    caption = colored("Age category detector", "green", attrs=["bold"])
    print(caption)

    age = int(input("Enter age: "))

    if age < 0:
        print("Invalid age!")
    elif age < 3:
        print("You are a baby.")
    elif age < 13:
        print("You are a child.")
    elif age < 18:
        print("You are a teenager.")
    elif age < 65:
        print("You are an adult.")
    else:
        print("You are a senior.")

if __name__ == "__main__":
    main()