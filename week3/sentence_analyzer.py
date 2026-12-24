# Week 3 - Task 3: Sentence Analyzer

def analyze_sentence(sentence):
    words = sentence.lower().split()

    word_count = len(words)

    if not words:
        return 0, "No words found", {}

    longest_word = max(words, key=len)

    word_frequency = {}

    for word in words:
        word_frequency[word] = word_frequency.get(word, 0) + 1

    return word_count, longest_word, word_frequency


sentence = input("Enter a sentence: ")

count, longest, frequency = analyze_sentence(sentence)

print("\n----- SENTENCE ANALYSIS -----")
print("Total Number of Words:", count)
print("Longest Word:", longest)
print("Word Frequency:")

for word, times in frequency.items():
    print(word, ":", times)
