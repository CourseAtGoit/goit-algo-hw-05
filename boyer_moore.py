def build_shift_table(pattern):
    # Create a shift table for the Boyer-Moore algorithm based on the given pattern
    table = {}
    length = len(pattern)
    # For each character in the pattern, set the shift equal to the length of the pattern
    for index, char in enumerate(pattern[:-1]):
        table[char] = length - index - 1
    # If a character is not in the table, the shift will be equal to the length of the pattern
    table.setdefault(pattern[-1], length)
    return table


def boyer_moore_search(text, pattern):
    # Create the shift table for the pattern (substring)
    shift_table = build_shift_table(pattern)
    i = 0  # Initialize the starting index for the main text
    # Traverse the main text, comparing with the substring
    while i <= len(text) - len(pattern):
        j = len(pattern) - 1  # Start from the end of the substring
        # Compare characters from the end of the substring to its beginning
        while j >= 0 and text[i + j] == pattern[j]:
            j -= 1  # Move to the beginning of the substring
        # If the entire substring matches, return its position in the text
        if j < 0:
            return i  # Substring found
        # Shift the index i based on the shift table
        # This allows "skipping" over non-matching parts of the text
        i += shift_table.get(text[i + len(pattern) - 1], len(pattern))

    # If the substring is not found, return -1
    return -1
