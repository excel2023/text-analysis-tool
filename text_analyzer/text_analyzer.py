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
    normalized_text = rawtext.replace("!", ".").replace("?",".")
    sentences = []
    for sentence in normalized_text.split("."):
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

def analyze_text(text):
    sentences, words = tokenize_text(text)
    total_words = len(words)
    total_sentences = len(sentences)

    total_word_char = 0
    for word in words:
        total_word_char += len(word)
    average_word_length = round(total_word_char/total_words, 2) if total_words > 0 else 0
    average_sentence_length = round(total_words/total_sentences, 2) if total_sentences > 0 else 0

    word_count = {}
    for word in words:
        if word in word_count:
            word_count[word] += 1
        else:
            word_count[word] = 1
    # add logic here to extract the top 5 most frequent words
    

    return {"Word count" : total_words, 
            "Sentence count" : total_sentences, 
            "Average word length" : average_word_length, 
            "Average sentence length" : average_sentence_length}, word_count

rt = "I love programming. Programming is fun? i love solving problems!"
sentences, words = tokenize_text(rt)
print("Sentences: ", sentences)
print("words: ", words)
print(analyze_text(rt))