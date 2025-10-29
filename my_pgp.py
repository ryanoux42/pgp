#!/usr/bin/env python3
##
## EPITECH PROJECT, 2024
## my_pgp
## File description:
## python
##

import sys
from xor import crypt_xor, decrypt_xor
from aes import crypt_aes, decrypt_aes
from rsa import crypt_rsa, decrypt_rsa, generate_key, little_endian_to_int
from pgp_xor import crypt_pgp_xor, decrypt_pgp_xor
from pgp_aes import crypt_pgp_aes, decrypt_pgp_aes

def display_help():
    print("USAGE")
    print("   ./my_pgp CRYPTO_SYSTEM MODE [OPTIONS] [key]")
    print("\nDESCRIPTION")
    print("The MESSAGE is read from standard input")
    print("  CRYPTO_SYSTEM")
    print('    "xor" computation using XOR algorithm')
    print('    "aes" computation using 128-bit AES algorithm')
    print('    "rsa" computation using RSA algorithm')
    print('    "pgp-xor" computation using both RSA and XOR algorithm')
    print('    "pgp-aes" computation using both RSA and 128-bit AES algorithm')
    print("  MODE")
    print("    -c MESSAGE is clear and we want to cipher it")
    print("    -d MESSAGE is ciphered and we want to decipher it")
    print("    -g P Q for RSA only: Don't read a MESSAGE, but instead generate a public and private key pair from the prime number P and Q")
    print("  OPTIONS")
    print("    -b for XOR, AES and PGP, only works on one block. The MESSAGE and the symmetric key must be the same size ")
    print("  key      Key used to cipher/decipher MESSAGE (incompatible with -g MODE)")
    return 0

crypto_system_functions = {
    "xor": crypt_xor,
    "aes": crypt_aes,
    "rsa": crypt_rsa,
    "pgp-xor": crypt_pgp_xor,
    "pgp-aes": crypt_pgp_aes
}

decrypto_system_functions = {
    "xor": decrypt_xor,
    "aes": decrypt_aes,
    "rsa": decrypt_rsa,
    "pgp-xor": decrypt_pgp_xor,
    "pgp-aes": decrypt_pgp_aes
}

def main() :
    if len(sys.argv) == 2 and sys.argv[1] == "-h":
        return display_help()
    if len(sys.argv) == 4:
        crypto_system = ["xor", "aes", "rsa", "pgp-xor", "pgp-aes"]
        if sys.argv[1] not in crypto_system:
            return 84
        else:
            if sys.argv[2] == "-c":
                return crypto_system_functions[sys.argv[1]](sys.argv[-1], False)
            elif sys.argv[2] == "-d":
                return decrypto_system_functions[sys.argv[1]](sys.argv[-1], False)
            else:
                return 84
    if len(sys.argv) == 5:
        crypto_system_bonus = ["xor", "aes", "rsa", "pgp-xor", "pgp-aes"]
        if sys.argv[1] == "rsa" and sys.argv[2] == "-g":
            return generate_key(sys.argv[3], sys.argv[4])
        if sys.argv[1] not in crypto_system_bonus:
            return 84
        else:
            if sys.argv[3] != "-b":
                return 84
            if sys.argv[2] == "-c":
                return crypto_system_functions[sys.argv[1]](sys.argv[-1], True)
            elif sys.argv[2] == "-d":
                return decrypto_system_functions[sys.argv[1]](sys.argv[-1], True)
            else:
                return 84
    return 84

if __name__ == "__main__" :
    if main() == 84 :
        exit(84)
