from termcolor import colored

def main():
    caption = colored("Age category detector", "green", attrs=["bold"])
    print(caption)

    age = int(input("Enter age: "))

    if age < 0:
        print("Invalid age!")
    elif age == 1:
        print("You are a baby.")
    elif 2 <= age <= 12:
        print("You are a child.")
    elif 13 <= age <= 19:
        print("You are a teenager.")
    elif 20 <= age <= 64:
        print("You are an adult.")
    else:
        print("You are a senior.")

if __name__ == "__main__":
    main()