def get_word_count(file_contents):
    word_count = len(file_contents.split())
    return word_count

def get_letter_count(file_contents):
  # Initialize an empty dictionary to store counts
    count_dict = {'spaces':0}
    #count_dict = {}

    # Loop through each character in the input string
    for char in file_contents:
        if char.isalpha():  # Check if it's a letter
            char = char.lower()  # Convert to lowercase for case insensitivity
        elif char.isdigit():  # Check if it's a digit
            pass
        elif char == ' ':  # Check if it's a space
            count_dict['spaces'] += 1
            continue

        # For characters not yet in the dictionary (letters or digits)
        if char.isalnum():  # If the character is a letter or digit
            count_dict[char] = count_dict.get(char, 0) + 1
        
    return count_dict

def sort_count(num_letters):
    count_sort = {k: v for k, v in sorted(num_letters.items(), key= lambda item: item[1], reverse=True)}
    return count_sort