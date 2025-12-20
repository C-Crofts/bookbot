from stats import num_of_words, num_of_chars, sort_on, convert_and_sort
import sys

def get_book_text(book):
    with open(book) as f:
        file_contents = f.read()
        return file_contents


def main():
    letters_dict = {}
    letters_list = []
    final_list = []
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
        
    filepath = sys.argv[1]
    file_contents = get_book_text(filepath)
    num_words = num_of_words(file_contents)
    letters_dict = num_of_chars(file_contents)
    
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {filepath}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("---------Character Count -------")
    letters_list = convert_and_sort(letters_dict)
    
    for item in letters_list:
        print(f"{item['char']}: {item['num']}")

    print("============= END ===============")


main()
