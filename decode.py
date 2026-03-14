def decode(encoded):

    prefix = "8uij"
    suffix = "pUz11"

    # remove prefix and suffix
    trimmed = encoded[len(prefix) : -len(suffix)]

    # reverse again
    original = trimmed[::-1]

    return original


encoded_text = input("Enter encoded password: ")

print("Decoded password:", decode(encoded_text))
