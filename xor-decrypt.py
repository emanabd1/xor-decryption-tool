key = int(input("Enter XOR key: "))

if key < 0 or key > 255:
    print("Error: Key must be between 0 and 255.")
    exit()

ciphertext = input("Enter ciphertext (HEX): ")

try:
    encrypted_bytes = bytes.fromhex(ciphertext)

    decrypted_bytes = bytes(
        byte ^ key for byte in encrypted_bytes
    )

    plaintext = decrypted_bytes.decode("utf-8")
    print("\nDecrypted message:", plaintext)

except ValueError:
    print("Error: Invalid hexadecimal input.")

except UnicodeDecodeError:
    print("Error: Decrypted data is not valid UTF-8.")