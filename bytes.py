# Example 1: Creating bytes from a string
# Convert string to bytes

text = "hello"
byte_data = text.encode("utf-8")
if isinstance(byte_data, bytes):
    print(byte_data)
else:
    print("Conversion failed.")


# Example 2: Checking if a byte sequence contains a value
# Check if byte value exists

data = b"python"
if 112 in data:  # ASCII for 'p'
    print("Byte found.")
else:
    print("Byte not found.")


# Example 3: Iterating over bytes
# Iterate over bytes

b = b"ABC"
for byte in b:
    print(byte)
else:
    print("Iteration complete.")


# Example 4: Counting specific byte occurrences
# Count specific byte

b = b"banana"
count = 0
for byte in b:
    if byte == 97:  # ASCII for 'a'
        count += 1
else:
    print("Byte 'a' occurs", count, "times.")


# Example 5: Converting bytes back to string
# Convert bytes back to string

b = b"hello"
decoded = b.decode("utf-8")
if decoded == "hello":
    print("Decoded string:", decoded)
else:
    print("Decoding failed.")


# Example 6: Slicing bytes
# Slice bytes

b = b"Python"
part = b[:2]
if part == b"Py":
    print(part)
else:
    print("Slice mismatch.")


# Example 7: Creating bytes from integers
# Create bytes from integers

byte_array = bytes([65, 66, 67])  # ASCII codes
if byte_array == b"ABC":
    print(byte_array)
else:
    print("Bytes creation failed.")


# Example 8: Comparing two byte sequences
# Compare two bytes

b1 = b"Data"
b2 = b"Data"
if b1 == b2:
    print("Byte sequences are equal.")
else:
    print("Byte sequences are different.")


# Example 9: Removing spaces from byte data
# Remove spaces from bytes

data = b"Hello World "
result = b""
i = 0
while i < len(data):
    if data[i] != 32:  # ASCII for space
        result += bytes([data[i]])
    i += 1
else:
    print(result)


# Example 10: Checking if bytes are empty
# Check for empty bytes

b = b""
if len(b) == 0:
    print("Byte object is empty.")
else:
    print("Byte object has data.")

