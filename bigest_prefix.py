n = int(input())  # Read the number of words
words = [input().strip() for _ in range(n)]  # Read the words and remove surrounding whitespace
prefix = words[0]  # Initialize the prefix with the first word
for w in words[1:]:  # Iterate over the remaining words
    while not w.startswith(prefix):  # While the current word doesn't start with the prefix
        prefix = prefix[:-1]  # Remove the last character from the prefix
        if not prefix:  # If the prefix becomes empty
            break  # Exit the while loop
print(prefix)  # Print the longest common prefix found