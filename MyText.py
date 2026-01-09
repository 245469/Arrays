# MyText.py

def word_count(text):
    # Zlicza słowa w tekście
    words = text.split()
    return len(words)

def words_by_length(text):
    # Tworzy listę słów posortowaną od najdłuższego do najkrótszego
    words = text.split()
    # Sortowanie bąbelkowe według długości (najdłuższe pierwsze)
    n = len(words)
    for i in range(n):
        for j in range(0, n-i-1):
            if len(words[j]) < len(words[j+1]):
                words[j], words[j+1] = words[j+1], words[j]
    return words

def words_alphabetically(text):
    # Tworzy listę słów posortowaną alfabetycznie
    words = text.split()
    # Sortowanie bąbelkowe alfabetyczne
    n = len(words)
    for i in range(n):
        for j in range(0, n-i-1):
            if words[j].lower() > words[j+1].lower():  # ignorujemy wielkość liter
                words[j], words[j+1] = words[j+1], words[j]
    return words