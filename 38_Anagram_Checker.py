# Problem: Decide whether two strings are anagrams (ignore case and spaces).
# Sample: Listen, Silent -> Anagrams


# remove spaces and make lowercase
first = input("Enter first : ").replace(" ", "").lower()
second = input("Enter second : ").replace(" ", "").lower()

# count letters in the first string
count_first = {}
for char in first:
    count_first[char] = count_first.get(char, 0) + 1

# count letters in the second string
count_second = {}
for char in second:
    count_second[char] = count_second.get(char, 0) + 1

# compare letter counts to decide if they are anagrams
if count_first == count_second:
    print("Anagrams")
else:
    print("Not")
