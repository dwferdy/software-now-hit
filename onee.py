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
# TASK 1: Character Census
# ==============================================
total      = 0
letters    = 0
digits     = 0
whitespace = 0
others     = 0

for char in text:
    total += 1
    if 'a' <= char <= 'z' or 'A' <= char <= 'Z':
        letters += 1
    elif '0' <= char <= '9':
        digits += 1
    elif char == ' ' or char == '\t' or char == '\n':
        whitespace += 1
    else:
        others += 1

print()
print("===== TASK 1: CHARACTER CENSUS =====")
print("Total characters :", total)
print("Letters          :", letters)
print("Digits           :", digits)
print("Whitespace       :", whitespace)
print("Other characters :", others)

# TODO(human): self-check — print "Self-check: PASSED" or "Self-check: FAILED"

