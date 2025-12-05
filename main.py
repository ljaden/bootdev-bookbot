from stats import get_book_text, get_num_words, get_num_chars, sort_dict
import sys

def main():
    book = get_book_text(sys.argv[1])
    word_count = get_num_words(book)
    chars_count = get_num_chars(book)
    a = sort_dict(chars_count)


    print(f"Found {word_count} total words")

    for i in a:
        if i["char"].isalpha():
            print(f"{i["char"]}: {i["num"]}" )


if len(sys.argv) != 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)
else:
    main()

