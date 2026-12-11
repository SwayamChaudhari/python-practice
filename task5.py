text = "apple banana banana cherry"
words_dict = {}
word = ""
for letter in text:
    if letter.isalpha() and letter != " ":
        word += letter
    else:
        if word.lower() not in words_dict and word.lower() != "":
            words_dict[word.lower()] = 1
            word = ""
        else:
            if word.lower() != "":
                words_dict[word.lower()] += 1
            word = ""

if word.lower() not in words_dict and word.lower() != "":
    words_dict[word.lower()] = 1
    word = ""
else:
    if word.lower() != "":
        words_dict[word.lower()] += 1
    word = ""

most_frequent_word = max(
    words_dict.items(),
    key=lambda x: x[1]
)
for word,count in words_dict.items():
    print(word,count)
print(most_frequent_word[0])
