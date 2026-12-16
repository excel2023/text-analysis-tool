# """
# Text Analysis Tool for Student Research.

# This command-line utility reads plain text files and generates a formatted
# summary report containing word counts, sentence counts, character counts,
# average word and sentence lengths, and the top 5 most frequent words.
#"""

def read_text_file(filename):
    try:
        with open(filename, "r") as file:
            return file.read()
    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found.")
        return None

