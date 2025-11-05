# Example 1: Checking if a string is a palindrome
word = "madam"
if word == word[::-1]:
    print(word,"is a palindrome.")
else:
    print(word,"is not a palindrome.")


# Example 2: Counting vowels in a string

text ="hello world"
vowels = "aeiou"
count = 0
for char in text:
    if char in vowels:
        count +=1
else:
    print("Number of vowels:", count)


# Example 3: Reversing a string using while

original ="python"
reversed_text = ""
i = len(original)-1
while i>= 0:
    reversed_text += original[i]
    i -=1
else:
    print("Reversed string:", reversed_text)

# Example 4: Checking password strength

password = "python"
if len(password)<6:
    print("Weak password.")
elif password.isalnum() and any(ch.isdigit() for ch in password):
    print("Strong password")
else:
    print("Password need number and letters.")


# Example 5: Counting occurrences of a word
sentence = "apple banana apple orange"
words = sentence.split()
count = 0
for w in words:
    if w == "apple":
     count +=1
else:
    print("Word 'apple' occurs", count, "times")


# For all words count
sentence = "apple banana apple orange"
words = sentence.split()

word_counts = {}  

for w in words:
    if w in word_counts:
        word_counts[w] += 1
    else:
        word_counts[w] = 1
else:
    print("Word counts:", word_counts)


# Example 6: Finding the longest word

text = "cat dog elephant ant"
longest = ""
for w in text.split():
    if len(w)>len(longest):
        longest =w
else:
    print("Longest word:",longest)


# Example 7: Checking if a string contains digits

data = "abd123"
for ch in data:
    if ch.isdigit():
        print("Contains digits.")
        break
else:
    print("No digits found.")

# Example 8: Removing spaces from a string

text = "Hello World"
result = ""
i =0
while i<len(text):
    if text[i] !=' ':
        result +=text[i]
    i += 1
else:
    print("String without space:", result)


# Example 9: Converting string to uppercase
s= "hello"
if s.isupper():
    print("Already uppercase:", s)
else:
    print("converted text:", s.upper())

# Example 10: Checking for substring

sentence = "The cat is on the mat"
if "cat" in sentence:
    print("Substring found.")
else:
    print("Substring not found.")




