sentence = input("Enter a sentence: ")

words = sentence.split()

reverse_words = words[::-1]

print("Original sentence:", sentence)
print("Reversed words:", " ".join(reverse_words))
