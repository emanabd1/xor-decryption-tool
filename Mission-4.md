Mission 04–XOR: The Missing Key
For this challenge, we were given a ciphertext in hexadecimal format. The message was encrypted using single-byte XOR, but the key was unknown.
First, I opened CyberChef and entered the ciphertext. I used the From Hex operation to convert the hexadecimal data into bytes.
Next, I used the XOR Brute Force operation to test possible single-byte keys. After checking the results, I found a readable message that followed the required flag format.
The correct key was 42 in decimal (2A in hexadecimal). I then verified the result using the normal XOR operation.
Recovered plaintext:
astuEC{xor_needs_a_key}
How XOR Works
XOR is a logical operation that compares two bits. The same key can be used for encryption and decryption because applying XOR with the same value twice restores the original data.
The property is:
(A XOR K) XOR K = A
Python Implementation
I developed a Python program that accepts an XOR key and hexadecimal ciphertext from the user. It converts the ciphertext into bytes, performs XOR decryption, and displays the plaintext.
Testing
I tested the program using two different examples:
Key 42: Successfully decrypted the challenge ciphertext into astuEC{xor_needs_a_key}.
Key 7: Successfully decrypted another ciphertext into Hello.
Both tests produced the expected results.
Conclusion
Through this challenge, I learned how single-byte XOR encryption works, how to recover an unknown key using brute force, and how to implement XOR decryption using Python.
