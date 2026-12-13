def uses_only(word: str, available: str) -> bool:
    # Add your code here
    return set(word.lower()).issubset(set(available.lower()))
def uses_all(word: str, required: str) -> bool:
    # Add your code here
    return set(required.lower()).issubset(set(word.lower()))
word = input()
letters = input()
print(uses_only(word, letters))
print(uses_all(word, letters))