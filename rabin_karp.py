def polynomial_hash(s, base=256, modulus=101):
    # Calculate the polynomial hash of a string
    n = len(s)
    hash_value = 0
    for i, char in enumerate(s):
        power_of_base = pow(base, n - i - 1) % modulus
        hash_value = (hash_value + ord(char) * power_of_base) % modulus
    return hash_value

def rabin_karp_search(text, substring):
    # Rabin-Karp search implementation
    substring_length = len(substring)
    main_string_length = len(text)

    # Base and modulus for hashing
    base = 256 
    modulus = 101  
    
    # Hash values for the substring and the current slice in the main string
    substring_hash = polynomial_hash(substring, base, modulus)
    current_slice_hash = polynomial_hash(text[:substring_length], base, modulus)

    # Previous value for rehashing
    h_multiplier = pow(base, substring_length - 1) % modulus
    
    # Traverse the main string
    for i in range(main_string_length - substring_length + 1):
        if substring_hash == current_slice_hash:
            if text[i:i+substring_length] == substring:
                return i

        if i < main_string_length - substring_length:
            current_slice_hash = (current_slice_hash - ord(text[i]) * h_multiplier) % modulus
            current_slice_hash = (current_slice_hash * base + ord(text[i + substring_length])) % modulus
            if current_slice_hash < 0:
                current_slice_hash += modulus

    return -1
