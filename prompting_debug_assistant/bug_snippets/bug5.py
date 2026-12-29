def is_palindrome(word):
    reversed_word = word[::-1]

    if word == reversed_word:
        return False
    else:
        return True

print(is_palindrome("level"))
