def encryptData(input_text):
    # Fix logic to ensure all text is encrypted
    if not input_text:
        return ''
    return ''.join([chr(ord(char) + 1) for char in input_text])