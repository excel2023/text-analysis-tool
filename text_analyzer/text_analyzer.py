# """
# Text Analysis Tool for Student Research.

# This command-line utility reads plain text files and generates a formatted
# summary report containing word counts, sentence counts, character counts,
# average word and sentence lengths, and the top 5 most frequent words.
#"""

# def read_text_file(filename):
#     try:
#         with open(filename, "r") as file:
#             return file.read()
#     except FileNotFoundError:
#         print(f"Error: The file '{filename}' was not found.")
#         return None

def tokenize_text(rawtext):
    sentences = []
    for sentence in rawtext.split("."):
        cleaned_sentence = sentence.strip()
        if cleaned_sentence:
            sentences.append(cleaned_sentence)

    punctuations = '.,!?;:\'"()[]{}'
    words = []
    for raw_word in rawtext.lower().split():
        cleaned_word = raw_word.strip(punctuations)
        if cleaned_word:
            words.append(cleaned_word)
    return sentences, words

rt = "i love programming. programming is fun. i love solving problems."
sentences, words = tokenize_text(rt)
print("Sentences: ", sentences)
print(f"words: {words}")