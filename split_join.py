"""
Reverse characters in each word of a sentence, keeping word order.
"""

def main():
    s = input()
    reversed_words = ' '.join(word[::-1] for word in s.split())
    print(reversed_words)

if __name__ == "__main__":
    main()