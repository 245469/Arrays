# main.py
import MyText

text = "An apple a day keeps the doctor away"

print("Text:", text)

# Liczba słów
count = MyText.word_count(text)
print("Number of words:", count)

# Słowa od najdłuższego do najkrótszego
words_longest_first = MyText.words_by_length(text)
print("Words from the longest:", ','.join(words_longest_first))

# Słowa uporządkowane alfabetycznie
words_alpha = MyText.words_alphabetically(text)
print("Words ordered alphabetically:", ','.join(words_alpha))