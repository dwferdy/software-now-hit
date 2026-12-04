# Text Analyzer
# Group 5 - Sotfware Now HIT
# Dewa Putu Ferdi Yoga Pratama - S407781
# Thi Hong Nguyen - S407686
# Nethhini Wicakramaarachchi - S410267
# Hiruni Karunamuni - S410009

# ==============================================
# TEXT ANALYSER
# Task 1: Character Census
# Task 2: Case and Vowel Breakdown
# Task 3: Word Statistics
# Task 4: Line and Sentence Analysis
# ==============================================

# ------ INPUT: Read text from user ------
text = "we are a good group"

# ==============================================
# TASK 1: Character Census (Dewa Putu Ferdi Yoga Pratama - S407781)
# ==============================================

total      = 0
letters    = 0
digits     = 0
whitespace = 0
other     = 0

for char in text:
    total += 1
    if 'a' <= char <= 'z' or 'A' <= char <= 'Z':
        letters += 1
    elif '0' <= char <= '9':
        digits += 1
    elif char == ' ' or char == '\t' or char == '\n':
        whitespace += 1
    else:
        other += 1

# Print the original text

print("text:", text)

# Print Task 1 report

print("\nTask 1: Character census")
print("Total characters :", total)
print("Letters          :", letters)
print("Digits           :", digits)
print("Whitespace       :", whitespace)
print("Other characters :", other)

# self-check — print "Self-check: PASSED" or "Self-check: FAILED"
# Self-check
if letters + digits + whitespace + other == total:
    print("Self-check: PASSED")
else:
    print("Self-check: FAILED")

# ==============================================
# TASK 2: Case and Vowel Breakdown (Thi Hong Nguyen - S407686)
# ==============================================

# ------ INPUT: Read text from user ------
text = "we are a good group"

# Initialise counters
uppercase = 0
lowercase = 0
vowels = 0
consonants = 0

# Initialise individual vowel counters
a_count = 0
e_count = 0
i_count = 0
o_count = 0
u_count = 0

# Scan the text one character at a time
for char in text: 

    # 1. Count uppercase and lowercase letters
    if 'A' <= char <= 'Z':
        uppercase += 1
    elif 'a' <= char <= 'z':
        lowercase += 1

    # 2. Count vowels and consonants
    if 'a' <= char <= 'z' or 'A' <= char <= 'Z':
        if char in 'aeiouAEIOU':
            vowels +=1

            # 3. Count each individual vowel
            if char == 'a' or char == 'A':
                a_count += 1
            elif char == 'e' or char == 'E':
                e_count += 1
            elif char == 'i' or char == 'I':
                i_count += 1
            elif char == 'o' or char == 'O':
                o_count += 1
            elif char == 'u' or char == 'U':
                u_count += 1
        else:
            consonants += 1

# 4. Find the most common vowel
most_common = 'a'
highest_count = a_count

if e_count > highest_count:
    most_common = 'e'
    highest_count = e_count

if i_count > highest_count:
    most_common = 'i'
    highest_count = i_count

if o_count > highest_count:
    most_common = 'o'
    highest_count = o_count

if u_count > highest_count:
    most_common = 'u'
    highes_count = u_count

if vowels == 0:
    most_common = 'None'

# 5. calculate the vowel percentage
if letters > 0:
    vowel_percentage = (vowels / letters) * 100
else:
    vowel_percentage = 0

# Print task 2 report
print("\nTask 2: CASE AND VOWEL BREAKDOWN")
print("Uppercase letters :", uppercase)
print("Lowercase letters :", lowercase)
print("Vowels            :", vowels)
print("Consonants.       :", consonants)
print("Vowel a           :", a_count)
print("Vowel e           :", e_count)
print("Vowel i           :", i_count)
print("Vowel o           :", o_count)
print("Vowel u           :", u_count)
print("Most common vowel :", most_common)
print(f"Vowel percentage : {vowel_percentage:.1f}%")




# ================================================================
# TASK 4: Line and Sentence Analysis - Hiruni Karunamuni - S410009
# ================================================================

# ------ 4.1 and 4.2: Lines, non-empty lines, longest line ------
line_count          = 0
non_empty_lines     = 0
longest_line_number = 0
longest_line_length = 0

if len(text) > 0:                      # immediate END means zero lines
    current_length   = 0               # characters in the current line
    current_has_text = False           # line has a non-whitespace char?
    line_number      = 1

    # The final line is not followed by a newline character ("\n"),
    # so the loop runs one additional iteration beyond the end of the
    # text to ensure the final line is also counted and measured.
    for i in range(len(text) + 1):
        if i == len(text) or text[i] == "\n":
            # End of the current line reached: update the line counts and
            # check whether this line is the longest so far.
            line_count += 1
            if current_has_text:
                non_empty_lines += 1    
            # A strictly greater-than (>) comparison is used so that, when two
            # or more lines share the same maximum length, the first such line
            # is reported, as required by the task specification.
            if line_number == 1 or current_length > longest_line_length:
                longest_line_number = line_number
                longest_line_length = current_length
            # Reset for the next line
            line_number      += 1
            current_length   = 0
            current_has_text = False
        else:
            current_length += 1
            if not (text[i] == ' ' or text[i] == '\t'):
                current_has_text = True

# ------ 4.3: Sentences ------
# has_words is set to True when a letter is found. A terminator
# (".", "!" or "?") ends a sentence only if has_words is True, and
# the flag is then reset. So "..." or "?!" ends only one sentence,
# and terminators with no words before them are ignored.

sentences = 0
has_words = False
for char in text:
    if 'a' <= char <= 'z' or 'A' <= char <= 'Z':
        has_words = True
    elif char == '.' or char == '!' or char == '?':
        if has_words:
            sentences += 1
            has_words = False

# If words remain after the final terminator, they are counted
# as one additional sentence.
if has_words:
    sentences += 1

# ------ 4.4: Average words per sentence ------
# Words are counted using the definition given in Task 3: a word is a
# run of letters, and an apostrophe is part of a word only when it has
# a letter on both sides (e.g. "isn't" is one word).

t4_words   = 0
t4_in_word = False
for i in range(len(text)):
    char = text[i]
    if 'a' <= char <= 'z' or 'A' <= char <= 'Z':
        if not t4_in_word:             # a new word starts here
            t4_words += 1
            t4_in_word = True
    elif char == "'" and t4_in_word and i + 1 < len(text):
        # Apostrophe stays inside the word (e.g. isn't) only if the
        # next character is a letter, otherwise it ends the word
        next_char = text[i + 1]
        if not ('a' <= next_char <= 'z' or 'A' <= next_char <= 'Z'):
            t4_in_word = False
    else:
        t4_in_word = False             # anything else ends the word

if sentences > 0:
    avg_words_per_sentence = round(t4_words / sentences, 1)
else:
    avg_words_per_sentence = 0.0       # to avoid a division-by-zero error.

print()
print("===== TASK 4: LINE AND SENTENCE ANALYSIS =====")
print("Number of lines            :", line_count)
print("Non-empty lines            :", non_empty_lines)
if line_count > 0:
    print("Longest line               : line", longest_line_number,
          "(" + str(longest_line_length) + " characters)")
else:
    print("Longest line               : none")
print("Number of sentences        :", sentences)
print("Average words per sentence :", avg_words_per_sentence)