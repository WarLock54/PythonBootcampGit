"""
Find sum of n-integer digits. n >= 0.
"""

def main():
    """Sum of number digits."""
    n = input()
    total = sum(int(digit) for digit in n)
    print(total)

if __name__ == "__main__":
    main()