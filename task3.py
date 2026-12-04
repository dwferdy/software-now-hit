# ==============================================
# TASK 3: WORD STATISTICS
# ==============================================

# Initialising variables
word_count = 0  # Counts total words
total_word_length = 0  # Add length of all words
capital_words = 0  # Count words starting with capital letters

longest_word = ""  # Longest word
shortest_word = ""  # Shortest word
longest_length = 0
shortest_length = 0

current_word = ""  # Stores the word being constructed
current_length = 0  # Stores the number of letters of the current word
first_letter = ""  # Stores the first letter of the current word

index = 0

# Process the text character by character
while index <= len(text):

    # Get current character
    if index < len(text):
        char = text[index]
    else:
        char = ""

    # Check whether the character is a letter
    is_letter = char.isalpha()

    # Check whether apostrophe is between two letters
    valid_apostrophe = False  # Initially assume current character is not a valid apostrophe

    if char == "'" and index > 0 and index < len(text) - 1:
        if (text[index - 1].isalpha() and  # Checking the character before the apostrophe
                text[index + 1].isalpha()):  # Checking the character after the apostrophe
            valid_apostrophe = True  # if both are letters that is a valid apostrophe

    # Build the current word
    if is_letter: # When character is a letter

        if current_length == 0: # Finding the first letter of a word
            first_letter = char

        current_word = current_word + char  # Add character to the current word
        current_length += 1  # Increase the word length by one

    elif valid_apostrophe and current_length > 0: # If there is a valid apostrophe

        current_word = current_word + char  # Add character to current word but length is not increasing

    else: # The end of the word

        # Process the completed word
        if current_length > 0:

            word_count += 1 # Add that word to total word count
            total_word_length += current_length  # Add the length of that word to total word length

            # Find the longest word
            if word_count == 1 or current_length > longest_length: 
                longest_word = current_word
                longest_length = current_length

            # Find the shortest word
            if word_count == 1 or current_length < shortest_length: 
                shortest_word = current_word
                shortest_length = current_length

            # Count words starting with a capital letter
            if first_letter.isupper():
                capital_words += 1

            # Reset variables for the next word
            current_word = ""
            current_length = 0
            first_letter = ""

    index += 1


# Calculate average word length
if word_count > 0:
    average_length = round(total_word_length / word_count, 1)
else:
    average_length = 0


# Display Task 3 results
print()
print("========= TASK 3: WORD STATISTICS =========")
print("Total number of words                          :", word_count)
print("Longest word                                   :", longest_word)
print("The length of the Longest word                 :", longest_length)
print("Shortest word                                  :", shortest_word)
print("The length of the Shortest word                :", shortest_length)
print("Average word length                            :", average_length)
print("Number of words starting with a Capital letter :", capital_words)
