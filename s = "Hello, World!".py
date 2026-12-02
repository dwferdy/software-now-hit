def top_students(grades):
    if not grades:
        return None
    highest = max(grades.values())
    top = [name for name, g in grades.items() if g == highest]
    if len(top) == 1:
        return top[0]
    return top

print(top_students({"Ana": 90, "Budi": 100}))   # Ana
print(top_students({"Ana": 90, "Budi": 90}))   # ['Ana', 'Budi']