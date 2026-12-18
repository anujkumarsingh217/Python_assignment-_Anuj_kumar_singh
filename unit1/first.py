# Name: Anuj Kumar Singh
# ERP:RU-25-10250
# Unit: 1
# Question Number: 1.2
# Text Forensics & Password Policy Auditor

import re

paragraph = input("Enter a multi-word paragraph: ")
password = input("Enter a candidate password: ")

words = re.findall(r"\b[\w']+\b", paragraph)
sentences = [s for s in re.split(r"[.!?]+", paragraph) if s.strip()]

upper = sum(ch.isupper() for ch in paragraph)
lower = sum(ch.islower() for ch in paragraph)
digits = sum(ch.isdigit() for ch in paragraph)
spaces = sum(ch.isspace() for ch in paragraph)
special = sum(not ch.isalnum() and not ch.isspace() for ch in paragraph)

print("\n--- TEXT FORENSICS REPORT ---")
print("Word count:", len(words))
print("Sentence count:", len(sentences))
print("Uppercase:", upper)
print("Lowercase:", lower)
print("Digits:", digits)
print("Special symbols:", special)
print("Spaces:", spaces)

palindrome_words = [w for w in words if len(w) > 1 and w.lower() == w[::-1].lower()]
print("Palindrome words:", palindrome_words if palindrome_words else "None")
print("Reversed words:", [w[::-1] for w in words])

# Mask email addresses and phone-like digit sequences in the paragraph.
masked = re.sub(r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}", "[MASKED_EMAIL]", paragraph)
masked = re.sub(r"\b\d{10}\b", "[MASKED_PHONE]", masked)
print("Masked preview:", masked)

checks = [
    ("Length at least 10", len(password) >= 10),
    ("Contains uppercase and lowercase", any(c.isupper() for c in password) and any(c.islower() for c in password)),
    ("Contains a digit", any(c.isdigit() for c in password)),
    ("Contains a symbol", any(not c.isalnum() and not c.isspace() for c in password)),
    ("Contains no spaces", not any(c.isspace() for c in password))
]

print("\n--- PASSWORD AUDIT ---")
for rule, passed in checks:
    print(f"{rule}: {'PASS' if passed else 'FAIL'}")
score = sum(result for _, result in checks)
print(f"Strength score: {score}/5")
if score == 5:
    print("Strength: Strong")
elif score >= 3:
    print("Strength: Moderate")
else:
    print("Strength: Weak")
