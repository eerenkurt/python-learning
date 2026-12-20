def main():
    name_surname = input("What's your name? ")
    print(initials(name_surname))

    user_sentence = input("Enter a sentence: ")
    print(reverse_words(user_sentence))


def initials(name):
    
    words = name.split()
    letters = []

    for word in words:
        letters.append(word[0])

    result = "".join(letters)
    return result.upper()


def reverse_words(sentence):
    words = sentence.split()
    words = words[::-1]

    result = " ".join(words)
    return result

if __name__ == "__main__":
    main()