# Problem: Encrypt and decrypt text with a shift key. Letters wrap around (z → a) and keep their case.
# Other characters are unchanged. Sample: Hello, World!, shift 3 → Khoor, Zruog!

words = input("Enter words : ")
x = input("Type 'e' to encrypt or 'd' to decrypt: ").strip().lower()
shift = int(input("Enter shift :  "))
step = 0


if x == "e":
    step += shift
elif x == "d":
    step -= shift


for char in words:

    if char.isalpha():

        if char.isupper():
            base = ord('A')
        else:
            base = ord('a')

        pos = ord(char) - base
        pos += step
        pos %= 26
        print(chr(pos + base), end="")

    else:
        print(char, end="")
