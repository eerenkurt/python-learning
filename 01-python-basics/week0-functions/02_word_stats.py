def count_vowels(word):
    vowels = "aeiou"
    count = 0
    for letter in word:
        if letter.lower() in vowels:
            count = count + 1
    return count


def is_long(word, min_length = 6):
    if len(word) >= min_length:
        return True
    else:
        return False


def longest(words):
    if len(words) == 0:
        return None
    longest_word = words[0]
    for word in words:
        if len(word) > len(longest_word):
            longest_word = word
    return longest_word


def main():
    words = []
    while True:
        a = input("Word: ")
        if a.lower() == "done":
            break
        else:
            words.append(a)

    if not words:
        print("No words entered.")
        return

    tot_vowels = 0
    for word in words:
        v = count_vowels(word)
        tot_vowels = tot_vowels + v

        if is_long(word):
            label = "long"
        else:
            label = "short"

        print(f"{word}: {v} vowels ({label})")

    print(f"Total vowels: {tot_vowels}")
    print(f"Longest word: {longest(words)}")
    print(is_long("cat", 3))

main()