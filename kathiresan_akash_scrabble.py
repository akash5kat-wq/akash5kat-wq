# Program 1: scrabble.py

# Dictionary containing Scrabble letter point values
scrabble_points = {
    'A': 1, 'B': 3, 'C': 3, 'D': 2, 'E': 1, 
    'F': 4, 'G': 2, 'H': 4, 'I': 1, 'J': 8, 
    'K': 5, 'L': 1, 'M': 3, 'N': 1, 'O': 1, 
    'P': 3, 'Q': 10, 'R': 1, 'S': 1, 'T': 1, 
    'U': 1, 'V': 4, 'W': 4, 'X': 8, 'Y': 4, 
    'Z': 10
}

def calculate_word_value(word, points_dict):
    """Calculates the total point value of a word."""
    total_score = 0
    for char in word.upper():
        if char in points_dict:
            total_score += points_dict[char]
    return total_score

def main():
    while True:
        user_input = input(":> ").strip()
        
        # Check for stop words (case-insensitive)
        if user_input.lower() in ['quit', 'q']:
            break
            
        if user_input:
            score = calculate_word_value(user_input, scrabble_points)
            print(f"{user_input.upper()} is worth {score} points.")

if __name__ == "__main__":
    main()