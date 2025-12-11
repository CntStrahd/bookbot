import sys
from stats import get_word_count
from stats import get_letter_count
from stats import sort_count

def get_book_text(path_to_file):
    with open(path_to_file) as f:
    # f is a file object
        file_contents = f.read()
    return file_contents

def main():
    if len(sys.argv) == 1:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    #file_path = "books/"
    file_path = sys.argv[1]
    #book_name = "frankenstein.txt"
    #book_contents = get_book_text(file_path + book_name)
    book_contents = get_book_text(file_path)
    # print(book_contents)
    
    num_words = get_word_count(book_contents)
    print(f"Found {num_words} total words")
    
    num_letters = get_letter_count(book_contents)
    for char, count in num_letters.items():
        print(f"'{char}': {count}")

    sort_count_letters = sort_count(num_letters)
    for key, value in sort_count_letters.items():
        if key.isalpha() and key != "space": 
            print(f"{key}: {value}")


main()