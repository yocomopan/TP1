"""
Ivan Zheryakov 402
2025-09-24
Word count
"""


# 2 & 3. Define a new function which will contain a different variable (chaine).
# -> chaine will be associated with phrase's data
# -> transfers the data into the action below which will return it to count_word
def count_word(chaine):
    # Counts the number of words by splitting them.  Example: ["word1 "space" "word2"]
    # -> "word1" and "word2" are registered (counted) and "space" is ignored (not counted)
    return len(chaine.split(" "))


# 1. The beginning, type anything you want. It will go into the variable phrase
phrase = input("Type any text: ")

# 2 & 3. Sends phrase and its data to the function, and receives it after transformation
count_word(phrase)

# 4. Results, prints the number of words of phrase inside count_word function.
print(count_word(phrase))
