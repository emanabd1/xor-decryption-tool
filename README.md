XOR Decryption Tool
Description
This project is a Python program that decrypts messages encrypted using single-byte XOR.
The user enters an XOR key and ciphertext in hexadecimal format. The program converts the ciphertext into bytes, performs XOR decryption, and displays the decrypted message.

Requirements
Python 3

How to Run
Clone or download this repository.
Open the project folder.
Run the following command:
python xor_decrypt.py
Enter the XOR key when requested.
Enter the ciphertext in HEX format.
View the decrypted message.

Example
Key:
42
Ciphertext:
4b595e5f6f695152455875444f4f4e59754b75414f5357
Output:
astuEC{xor_needs_a_key}

Testing
The program was tested with two different examples:
Key 42: astuEC{xor_needs_a_key}
Key 7: Hello
Both tests produced the expected results.

Project Files
xor-decryption-tool/
│
├── xor_decrypt.py
├── README.md
├── MISSION_04.md
└── screenshots/
The screenshots folder contains evidence of the CyberChef decryption process and Python program testing.
# xor-decryption-tool
# xor-decryption-tool
# xor-decryption-tool
# xor-decryption-tool
