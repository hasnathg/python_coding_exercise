# Example 1: Adding key-value pairs
# Create a dictionary and add key-value pairs
data = {}
keys = ['a', 'b', 'c']
values = [1, 2, 3]
i = 0
while i < len(keys):
    data[keys[i]] = values[i]
    i += 1
else:
    print("Dictionary filled:", data)


# Example 2: Accessing dictionary values
# Access value by key
person = {"name": "Alice", "age": 25}
if "name" in person:
    print("Value for key 'name':", person["name"])
else:
    print("Key not found.")


# Example 3: Updating dictionary values
# Update value in dictionary
item = {"item": "book", "price": 10}
if "price" in item:
    item["price"] = 15
    print("Updated dictionary:", item)
else:
    print("Price key missing.")


# Example 4: Deleting dictionary keys
# Remove all keys from dictionary
d = {"a": 1, "b": 2}
while d:
    key = list(d.keys())[0]
    del d[key]
else:
    print("All keys removed:", d)


# Example 5: Counting items in a dictionary
# Count number of items in dictionary
d = {"x": 10, "y": 20, "z": 30}
count = 0
for key in d:
    count += 1
else:
    print("Number of entries:", count)


# Example 6: Checking if a value exists
# Check if value exists
scores = {"Alice": 85, "Bob": 90}
if 90 in scores.values():
    print("Value found.")
else:
    print("Value not found.")


# Example 7: Iterating over key-value pairs
# Iterate through dictionary items
grades = {"Alice": 85, "Bob": 90}
for name in grades:
    print(name, "->", grades[name])
else:
    print("Iteration complete.")


# Example 8: Merging two dictionaries
# Merge two dictionaries manually
d1 = {"a": 1, "b": 2}
d2 = {"c": 3}
for key in d2:
    d1[key] = d2[key]
else:
    print("Merged dictionary:", d1)


# Example 9: Using dictionary for word frequency
# Count word frequency in a sentence
sentence = "apple banana apple orange"
freq = {}
for word in sentence.split():
    if word in freq:
        freq[word] += 1
    else:
        freq[word] = 1
else:
    print(freq)


# Example 10: Finding the key with the highest value
# Find key with highest value
scores = {"Alice": 85, "Bob": 92, "Charlie": 86}
highest = list(scores.keys())[0]
for name in scores:
    if scores[name] > scores[highest]:
        highest = name
else:
    print("Top scorer:", highest, "with", scores[highest])
