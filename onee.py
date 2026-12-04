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
    highest_count = u_count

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

