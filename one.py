# ==============================================
# TEXT ANALYSER
# Task 1: Character Census
# Task 2: Case and Vowel Breakdown
# Task 3: Word Statistics
# Task 4: Line and Sentence Analysis
# ==============================================

# ------ INPUT: Read text from user ------
print("Enter your text (type END on a new line to finish):")
text = ""
lines_entered = 0

while True:
    line = input()
    if line == "END":
        break
    if lines_entered == 0:
        text = line
    else:
        text = text + "\n" + line
    lines_entered += 1

total_chars = len(text)

# ------ TASK 1: Character count variables ------
total     = 0
letters   = 0
digits    = 0
whitespace = 0
others    = 0

# ------ TASK 2: Case and vowel variables ------
uppercase = 0
lowercase = 0
count_a   = 0
count_e   = 0
count_i   = 0
count_o   = 0
count_u   = 0

# ------ TASK 3: Word variables ------
word_count        = 0
total_word_letters = 0
capital_words     = 0
longest_word      = ""
longest_len       = 0
shortest_word     = ""
shortest_len      = 0
current_word      = ""
current_letters   = 0

# Palindrome: minimum 2 letters (skip single letters like "a", "I")
MIN_PALINDROME_LEN = 2
palindrome_count  = 0
palindromes       = ""

# ------ TASK 4: Line and sentence variables ------
line_count        = 0
non_empty_lines   = 0
longest_line_num  = 0
longest_line_len  = 0
current_line_num  = 1
current_line_len  = 0
line_has_content  = False
sentence_count    = 0
words_since_terminator = 0

# ==============================================
# MAIN LOOP — scan every character once
# Extra step at i == total_chars uses char = ""
# so the last word and last line finish cleanly
# ==============================================
i = 0
while i <= total_chars:

    # Get current character (empty string signals end of text)
    if i < total_chars:
        char = text[i]
    else:
        char = ""

    is_upper  = 'A' <= char <= 'Z'
    is_lower  = 'a' <= char <= 'z'
    is_letter = is_upper or is_lower

    # --- TASK 1 & 2: Count every character ---
    if char != "":
        total += 1
        if is_letter:
            letters += 1
            if is_upper:
                uppercase += 1
            else:
                lowercase += 1
            # Count individual vowels
            if char == 'a' or char == 'A':
                count_a += 1
            elif char == 'e' or char == 'E':
                count_e += 1
            elif char == 'i' or char == 'I':
                count_i += 1
            elif char == 'o' or char == 'O':
                count_o += 1
            elif char == 'u' or char == 'U':
                count_u += 1
        elif '0' <= char <= '9':
            digits += 1
        elif char == ' ' or char == '\t' or char == '\n':
            whitespace += 1
        else:
            others += 1

    # --- TASK 3: Build words character by character ---
    # Apostrophe joins a word only when letters appear on BOTH sides
    next_is_letter = False
    if i + 1 < total_chars:
        nxt = text[i + 1]
        next_is_letter = ('a' <= nxt <= 'z') or ('A' <= nxt <= 'Z')

    if is_letter:
        current_word    = current_word + char
        current_letters += 1
    elif char == "'" and current_letters > 0 and next_is_letter:
        current_word = current_word + char   # apostrophe is part of the word
    elif current_letters > 0:
        # Any other character ends the current word — save it
        word_count             += 1
        words_since_terminator += 1
        total_word_letters     += current_letters

        if current_letters > longest_len:
            longest_len  = current_letters
            longest_word = current_word

        if shortest_len == 0 or current_letters < shortest_len:
            shortest_len  = current_letters
            shortest_word = current_word

        if 'A' <= current_word[0] <= 'Z':
            capital_words += 1

        # Palindrome check: strip apostrophes and compare to its reverse
        clean = ""
        for ch in current_word:
            if ch != "'":
                clean = clean + ch.lower()

        reversed_clean = ""
        for ch in clean:
            reversed_clean = ch + reversed_clean   # prepend to reverse

        if current_letters >= MIN_PALINDROME_LEN and clean == reversed_clean:
            palindrome_count += 1
            if palindromes == "":
                palindromes = current_word
            else:
                palindromes = palindromes + ", " + current_word

        current_word    = ""
        current_letters = 0

    # --- TASK 4: Count sentences ---
    # A terminator only ends a sentence if words came before it
    if char == '.' or char == '!' or char == '?':
        if words_since_terminator > 0:
            sentence_count         += 1
            words_since_terminator  = 0

    # --- TASK 4: Track lines ---
    if char == '\n' or (char == "" and lines_entered > 0):
        line_count += 1
        if line_has_content:
            non_empty_lines += 1
        if current_line_len > longest_line_len or longest_line_num == 0:
            longest_line_len = current_line_len
            longest_line_num = current_line_num
        current_line_num  += 1
        current_line_len   = 0
        line_has_content   = False
    elif char != "":
        current_line_len += 1
        if not (char == ' ' or char == '\t'):
            line_has_content = True

    i += 1

# Words left after the last terminator = one more sentence
if words_since_terminator > 0:
    sentence_count += 1

# ------ Calculate derived values ------
vowels_total = count_a + count_e + count_i + count_o + count_u
consonants   = letters - vowels_total

most_common_vowel = 'a'
max_v = count_a
if count_e > max_v:
    most_common_vowel = 'e'
    max_v = count_e
if count_i > max_v:
    most_common_vowel = 'i'
    max_v = count_i
if count_o > max_v:
    most_common_vowel = 'o'
    max_v = count_o
if count_u > max_v:
    most_common_vowel = 'u'
    max_v = count_u

vowel_pct    = round(vowels_total / letters * 100, 1) if letters > 0 else 0.0
avg_word_len = round(total_word_letters / word_count, 1) if word_count > 0 else 0.0
avg_wps      = round(word_count / sentence_count, 1) if sentence_count > 0 else 0.0

# ==============================================
# REPORT
# ==============================================
print("\n--- Character Census ---")
print("Total characters :", total)
print("Letters          :", letters)
print("Digits           :", digits)
print("Whitespace       :", whitespace)
print("Other            :", others)
if letters + digits + whitespace + others == total:
    print("Self-check: PASSED")
else:
    print("Self-check: FAILED")

print("\n--- Case and Vowel Breakdown ---")
print("Uppercase        :", uppercase)
print("Lowercase        :", lowercase)
print("Vowels           :", vowels_total)
print("Consonants       :", consonants)
print(f"  a={count_a}  e={count_e}  i={count_i}  o={count_o}  u={count_u}")
print("Most common vowel:", most_common_vowel)
print(f"Vowels % of letters: {vowel_pct}%")

print("\n--- Word Statistics ---")
print("Total words      :", word_count)
if word_count > 0:
    print(f"Longest word     : '{longest_word}' ({longest_len} letters)")
    print(f"Shortest word    : '{shortest_word}' ({shortest_len} letters)")
else:
    print("Longest word     : none")
    print("Shortest word    : none")
print(f"Average length   : {avg_word_len}")
print("Capital words    :", capital_words)
print("Palindromes      :", palindrome_count)
if palindrome_count > 0:
    print("  " + palindromes)

print("\n--- Line and Sentence Analysis ---")
print("Total lines      :", line_count)
print("Non-empty lines  :", non_empty_lines)
if line_count > 0:
    print(f"Longest line     : line {longest_line_num} ({longest_line_len} chars)")
else:
    print("Longest line     : none")
print("Sentences        :", sentence_count)
print(f"Avg words/sentence: {avg_wps}")
