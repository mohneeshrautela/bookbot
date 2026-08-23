import sys 
from stats import count_words, character_count, chars_dict_to_sorted_list

def get_book_text(filepath):
    with open(filepath) as f:
        file_contents = f.read()
    return file_contents

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    text = get_book_text(sys.argv[1])
    num_words = count_words(text)
    char_count = character_count(text)
    sorted_list = chars_dict_to_sorted_list(char_count)
    print_report(sys.argv[1], num_words, sorted_list)

def print_report(filepath, num_words, sorted_list):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {filepath}")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for item in sorted_list:
        if item[0].isalpha() == True:
            print(f"{item[0]}: {item[1]}")
    print("============= END ===============")


main()

