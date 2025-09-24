"""
Ivan Zheryakov 402
2025-09-24
Word count
"""
phrase = input("Type any text ")
chine = phrase  # Letter count, but not word count
print(chine.split(" "))
print(f"number of characters in your text : {len(chine)}")
print(f'number of words in your text : {len(chine.split(" "))}')
