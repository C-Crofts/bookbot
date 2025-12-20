def num_of_words(text):
    text_list = []
    text_list = text.split()
    return len(text_list)


def num_of_chars(text):
    dict = {}
    for ch in text:
        ch = ch.lower()
        if ch in dict:
            dict[ch] = dict[ch] + 1
        else:
            dict.update(({ch:1}))
    return dict

def sort_on(single_dict):
    return single_dict["num"]

def convert_and_sort(char_dict):
    my_list = []
    for key, val in char_dict.items():
        if key.isalpha():
            my_list.append({"char": key, "num": val})
    
    my_list.sort(reverse=True, key=sort_on)
    return my_list
