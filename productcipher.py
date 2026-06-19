def caesar_encrypt(text, shift):
    result = ""
    for ch in text:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            result += chr((ord(ch) - base + shift) % 26 + base)
        else:
            result += ch
    return result
def caesar_decrypt(text, shift):
    return caesar_encrypt(text, -shift)
def rail_encrypt(text, key):
    rail = ['' for _ in range(key)]
    row, down = 0, False
    for ch in text:
        rail[row] += ch
        if row == 0 or row == key-1:
            down = not down
        row += 1 if down else -1
    return ''.join(rail)
def rail_decrypt(cipher, key):
    pattern = list(range(key)) + list(range(key-2, 0, -1))
    result = [''] * len(cipher)
    idx = 0
    for r in range(key):
        for i in range(len(cipher)):
            if pattern[i % len(pattern)] == r:
                result[i] = cipher[idx]
                idx += 1
    return ''.join(result)

# Ask user for operation
choice = input("Do you want to (e)ncrypt or (d)ecrypt? ").strip().lower()
if choice == 'e':
    text = input("Enter text to encrypt: ")
    shift = int(input("Enter Caesar shift: "))
    key = int(input("Enter Rail Fence key: "))

    caesar_enc = caesar_encrypt(text, shift)
    print("After Caesar Encryption:", caesar_enc)

    final_enc = rail_encrypt(caesar_enc, key)
    print("Final Encrypted (Rail Fence):", final_enc)
elif choice == 'd':
    text = input("Enter text to decrypt: ")
    shift = int(input("Enter Caesar shift used: "))
    key = int(input("Enter Rail Fence key used: "))

    rail_dec = rail_decrypt(text, key)
    print("After Rail Fence Decryption:", rail_dec)

    final_dec = caesar_decrypt(rail_dec, shift)
    print("Final Decrypted Text:", final_dec)
else:
    print("Invalid choice! Please enter 'e' for encryption or 'd' for decryption.")
    