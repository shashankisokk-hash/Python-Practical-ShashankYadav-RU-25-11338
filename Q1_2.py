# Name: Shashank Yadav
# Roll Number: RU-25-11338
# Unit: 1
# Question: 1.2

import re
text = input("Paragraph: ")
p = input("Password: ")
words = re.findall(r"\w+", text)
print("Words:", len(words), "Sentences:", len([s for s in re.split(r"[.!?]+", text) if s.strip()]))
for name, test in [("Upper", str.isupper), ("Lower", str.islower), ("Digits", str.isdigit), ("Spaces", str.isspace), ("Special", lambda c: not c.isalnum() and not c.isspace())]:
    print(name, sum(test(c) for c in text))
print("Palindromes:", [w for w in words if w.lower() == w.lower()[::-1]])
print("Reversed:", [w[::-1] for w in words])
print("Masked:", re.sub(r"[\w.+-]+@[\w.-]+|\d{7,}", lambda m: m[0][:2] + "*" * (len(m[0])-2), text))
rules = [len(p)>=10, any(c.isupper() for c in p) and any(c.islower() for c in p), any(c.isdigit() for c in p), any(not c.isalnum() and not c.isspace() for c in p), not any(c.isspace() for c in p)]
print("Strength:", sum(rules), "/5")
