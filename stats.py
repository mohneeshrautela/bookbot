def count_words(text):
    word_count = text.split()
    return len(word_count)

def character_count(text):
    counts = {}
    for char in text:
        char = char.lower()
        if char in counts:
            counts[char] += 1
        else:
            counts[char] = 1
    return counts 

def sort_on(tuple_value):
    return tuple_value[1]

def chars_dict_to_sorted_list(counts):
    sorted_list = []
    for key in counts:
        sorted_list.append((key,counts[key]))
    return sorted(sorted_list, key=sort_on, reverse=True)
    