import re
text = "The following example creates an ArrayList with a capacity of 50 elements. Four elements are then added to the ArrayList and the ArrayList is trimmed accordingly."
words = re.findall(r"\b[aAeE]\w*",text)
print("words starting with 'a' or 'e':")
print(words)