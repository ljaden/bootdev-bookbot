def get_book_text(path):
    # read text content
    with open(path) as f:
        book_contents = f.read()

    return book_contents

def get_num_words(text):
    # return # of words in given text 
    words = text.split()
    return len(words)

def get_num_chars(text):
    # returns a dict of character count
    char_dict = {}
    words = list(text.lower())

    for word in words:
        if word in char_dict:
            char_dict[word] += 1
        else:
            char_dict[word] = 1

    return char_dict

def sort_dict(dict):
    # {'t':29493} => [{"char":"t","num":29493}]
    list_of_dict = []

    for i in dict:
        list_of_dict.append({"char":i,"num":dict[i]})

    list_of_dict.sort(reverse=True, key=sort_on)
    
    return list_of_dict

def sort_on(items):
    return items["num"]
