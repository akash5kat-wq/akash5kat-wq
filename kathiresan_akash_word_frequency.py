# Program 2: word_frequency.py

def build_dictionary(word_list):
    """Builds and returns a word frequency dictionary from a list of words."""
    freq_dict = {}
    for word in word_list:
        if word in freq_dict:
            freq_dict[word] += 1
        else:
            freq_dict[word] = 1
    return freq_dict

def main():
    # Prompt the user for text input
    user_input = input(":> ")
    
    # Convert input to lowercase and split into a list of words
    word_list = user_input.lower().split()
    
    print("\nWord List:")
    print(word_list)
    
    # Build the word frequency dictionary
    word_freq_dict = build_dictionary(word_list)
    
    print("\nBag of Words:")
    # Retrieve dictionary keys using a view object and sort them
    sorted_keys = sorted(word_freq_dict.keys())
    
    for key in sorted_keys:
        print(f"{key} - {word_freq_dict[key]}")

if __name__ == "__main__":
    main()