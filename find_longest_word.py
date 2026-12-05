
def find_longest_word(text):
    longest_word = text[0]
    
    for t in text[1:]:
        if len(t) > len(longest_word):
            longest_word = t

    return longest_word
