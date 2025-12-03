#!/usr/bin/env python3
"""
Remove Duplicates - Remove all duplicate characters from a string

This script removes duplicate characters from a string using a loop,
keeping only the first occurrence of each character.
"""

def remove_duplicates(text):
    """
    Remove all duplicate characters from a string using a loop.
    
    Args:
        text (str): Input string
    
    Returns:
        str: String with duplicates removed
    """
    result = ""
    
    # Loop through each character in the input string
    for char in text:
        # Only add character if it's not already in result
        if char not in result:
            result += char
    
    return result


if __name__ == "__main__":
    # Test cases
    test_cases = [
        "hello",
        "programming",
        "mississippi",
        "aabbccdd",
        "Hello World!",
        "12345123",
        "data analyst"
    ]
    
    print("Remove Duplicates - Test Cases")
    print("="*60)
    
    for text in test_cases:
        result = remove_duplicates(text)
        print(f"Input:  '{text}'")
        print(f"Output: '{result}'")
        print("-" * 60)
    
    print("\nInteractive Mode:")
    print("Enter text to remove duplicates (or 'quit' to exit)")
    
    while True:
        try:
            user_input = input("\nText: ").strip()
            
            if user_input.lower() in ['quit', 'exit', 'q']:
                print("Goodbye!")
                break
            
            if not user_input:
                print("Please enter some text")
                continue
            
            result = remove_duplicates(user_input)
            print(f"Result: '{result}'")
            
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
