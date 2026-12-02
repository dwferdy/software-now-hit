# ─────────────────────────────────────────────
# Text Analyser
# ─────────────────────────────────────────────

print("Enter your text (type END on a new line to finish):")
text = ""
lines_entered = 0
while True:
    line = input()
    if line == "END":
        break
    # Use a counter, not text == "", so leading blank lines are kept
    if lines_entered == 0:
        text = line
    else:
        text = text + "\n" + line
    lines_entered += 1

# ═══ TASK 1: Character Census ═════════════════
total = 0
letters = 0
digits = 0
whitespace = 0
others = 0

for char in text:
    total += 1
    if ('a' <= char <= 'z') or ('A' <= char <= 'Z'):
        letters += 1
    elif '0' <= char <= '9':
        digits += 1
    elif char.isspace():
        whitespace += 1
    else:
        others += 1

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

# ═══ TASK 2: Case and Vowel Breakdown ══════════
uppercase = 0
lowercase = 0
vowels_total = 0
consonants = 0
count_a = 0
count_e = 0
count_i = 0
count_o = 0
count_u = 0

for char in text:
    if ('a' <= char <= 'z') or ('A' <= char <= 'Z'):
        if char.isupper():
            uppercase += 1
        else:
            lowercase += 1
        c = char.lower()
        if c == 'a':
            count_a += 1
            vowels_total += 1
        elif c == 'e':
            count_e += 1
            vowels_total += 1
        elif c == 'i':
            count_i += 1
            vowels_total += 1
        elif c == 'o':
            count_o += 1
            vowels_total += 1
        elif c == 'u':
            count_u += 1
            vowels_total += 1
        else:
            consonants += 1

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

vowel_pct = round(vowels_total / letters * 100, 1) if letters > 0 else 0.0

print("\n--- Case and Vowel Breakdown ---")
print("Uppercase        :", uppercase)
print("Lowercase        :", lowercase)
print("Vowels           :", vowels_total)
print("Consonants       :", consonants)
print(f"  a={count_a}  e={count_e}  i={count_i}  o={count_o}  u={count_u}")
print("Most common vowel:", most_common_vowel)
print(f"Vowels % of letters: {vowel_pct}%")

# ═══ TASK 3: Word Statistics ══════════════════
word_count = 0
longest_word = ""
longest_len = 0
shortest_word = ""
shortest_len = -1
total_word_letters = 0
capital_words = 0

in_word = False
current_word = ""
current_letters = 0
pending_apos = False
first_letter = ""

for char in text:
    if ('a' <= char <= 'z') or ('A' <= char <= 'Z'):
        if not in_word:
            in_word = True
            current_word = char
            current_letters = 1
            first_letter = char
            pending_apos = False
        else:
            if pending_apos:
                current_word = current_word + "'" + char
                pending_apos = False
            else:
                current_word = current_word + char
            current_letters += 1
    # TODO(human): an apostrophe only joins a word when there is a letter on
    # BOTH sides. Right now "isn''t" becomes one word "isn't" because the
    # second ' just re-sets pending_apos. Fix this branch so that a second
    # apostrophe (or a stray one) instead falls through to the else-branch
    # below, which ends the current word.
    elif char == "'":
        if in_word:
            pending_apos = True
    else:
        if in_word:
            pending_apos = False
            word_count += 1
            total_word_letters += current_letters
            if current_letters > longest_len:
                longest_len = current_letters
                longest_word = current_word
            if shortest_len == -1 or current_letters < shortest_len:
                shortest_len = current_letters
                shortest_word = current_word
            if first_letter.isupper():
                capital_words += 1
            in_word = False
            current_word = ""
            current_letters = 0
            first_letter = ""

# Handle last word (no non-letter after it)
if in_word:
    word_count += 1
    total_word_letters += current_letters
    if current_letters > longest_len:
        longest_len = current_letters
        longest_word = current_word
    if shortest_len == -1 or current_letters < shortest_len:
        shortest_len = current_letters
        shortest_word = current_word
    if first_letter.isupper():
        capital_words += 1

avg_word_len = round(total_word_letters / word_count, 1) if word_count > 0 else 0.0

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

# ═══ TASK 4: Line and Sentence Analysis ════════
line_count = 0
non_empty_lines = 0
longest_line_num = 0
longest_line_len = 0
current_line_len = 0
current_line_has_content = False
current_line_num = 1

sentence_count = 0
has_words_since_boundary = False
in_terminator_run = False

if lines_entered > 0:
    line_count = 1

for char in text:
    # --- line tracking ---
    if char == '\n':
        if current_line_has_content:
            non_empty_lines += 1
        if current_line_len > longest_line_len:
            longest_line_len = current_line_len
            longest_line_num = current_line_num
        line_count += 1
        current_line_num += 1
        current_line_len = 0
        current_line_has_content = False
    else:
        current_line_len += 1
        if not char.isspace():
            current_line_has_content = True

    # --- sentence tracking ---
    if ('a' <= char <= 'z') or ('A' <= char <= 'Z'):
        has_words_since_boundary = True
        in_terminator_run = False
    elif char == '.' or char == '!' or char == '?':
        if has_words_since_boundary:
            if not in_terminator_run:
                sentence_count += 1
                has_words_since_boundary = False
            in_terminator_run = True
    else:
        in_terminator_run = False

# Handle last line (not ended by \n)
if lines_entered > 0:
    if current_line_has_content:
        non_empty_lines += 1
    if current_line_len > longest_line_len:
        longest_line_len = current_line_len
        longest_line_num = current_line_num

# Words after last terminator = one more sentence
if has_words_since_boundary:
    sentence_count += 1

avg_wps = round(word_count / sentence_count, 1) if sentence_count > 0 else 0.0

print("\n--- Line and Sentence Analysis ---")
print("Total lines      :", line_count)
print("Non-empty lines  :", non_empty_lines)
if longest_line_num > 0:
    print(f"Longest line     : line {longest_line_num} ({longest_line_len} chars)")
else:
    print("Longest line     : none")
print("Sentences        :", sentence_count)
print(f"Avg words/sentence: {avg_wps}")
