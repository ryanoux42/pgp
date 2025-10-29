#!/usr/bin/env python3
##
## EPITECH PROJECT, 2024
## my_pgp
## File description:
## python
##

from math import gcd
import sys

def chunker(seq, size):
    return (seq[pos:pos + size] for pos in range(0, len(seq), size))

def modinv(a, m):
    m0, x0, x1 = m, 0, 1
    if m == 1:
        return 0
    while a > 1:
        q = a // m
        m, a = a % m, m
        x0, x1 = x1 - q * x0, x0
    if x1 < 0:
        x1 += m0
    return x1

def int_to_little_endian(num):
    hex_repr = hex(num)[2:]
    if len(hex_repr) % 2 != 0:
        hex_repr = '0' + hex_repr
    return ''.join([hex_repr[i:i+2] for i in range(0, len(hex_repr), 2)][::-1])

def little_endian_to_int(little_endian_hex):
    big_endian_hex = ''.join(reversed([little_endian_hex[i:i+2] for i in range(0, len(little_endian_hex), 2)]))
    return int(big_endian_hex, 16)

def is_hexadecimal_string(string):
    return all(c in '0123456789abcdef' for c in string)

def get_e_value(phi):
    fermat_prime = [3, 5, 17, 257, 65537]
    check_value = []
    e = 0
    for i in range(5):
        if gcd(fermat_prime[i], phi) == 1:
            check_value.append(True)
        else:
            check_value.append(False)
    for i in range(5):
        if check_value[i] == True and fermat_prime[i] < phi:
            e = fermat_prime[i]
    return e

def generate_key(p, q):
    if is_hexadecimal_string(p) == False or is_hexadecimal_string(q) == False:
        return 84 
    p = little_endian_to_int(p)
    q = little_endian_to_int(q)
    n = p * q
    phi = (p - 1) * (q - 1)
    e = get_e_value(phi)
    d = modinv(e, phi)
    print(f"public key: {int_to_little_endian(e)}-{int_to_little_endian(n)}")
    print(f"private key: {int_to_little_endian(d)}-{int_to_little_endian(n)}")
    return (e, n), (d, n)

def encrypt(message, e, n):
    # print('msg val :', int(message, 16))
    # print('e :', e)
    # print('n :', n)
    encrypted_text = pow(int(message, 16), e, n)
    return encrypted_text

import re

def get_hex_key(key):
    hex_key = []

    if len(key) % 2 != 0:
        return -1
    matchs = re.findall(r'[\da-f][\da-f]', key)
    for pair in matchs:
        hex_value = int(pair, 16)
        hex_value = str(hex(hex_value)[2:])
        if len(hex_value) == 1:
            hex_value = '0' + hex_value[0]
        hex_key.append(hex_value)
    return hex_key

def decrypt(encrypted_text, d, n):
    temp = little_endian_to_int(encrypted_text)
    decrypted = pow(temp, d, n)
    hex_decrypted = hex(decrypted)
    new_res = get_hex_key(hex_decrypted[2:])
    new_res.reverse()
    return new_res

def get_hex_message(message):
    hex_msg = []
    message = message[:-1]

    for c in message:
        hex_value = str(hex(ord(c))[2:])
        if len(hex_value) == 1:
            hex_value = '0' + hex_value[0]
        hex_msg.append(hex_value)
    return hex_msg

def crypt_rsa(key, one_block):
    e_str, n_str = key.split('-')
    e = little_endian_to_int(e_str)
    n = little_endian_to_int(n_str)
    message = sys.stdin.readline()
    if message == "\n":
        return 84
    hex_msg = get_hex_message(message)
    hex_msg.reverse()
    message = ''.join(hex_msg)
    encoded = encrypt(message, e, n)
    print(int_to_little_endian(encoded))
    return int_to_little_endian(encoded)

def decrypt_rsa(key, one_block):
    d_str, n_str = key.split('-')
    d = little_endian_to_int(d_str)
    n = little_endian_to_int(n_str)
    s = ''
    encoded = sys.stdin.readline()
    if encoded == "\n":
        return 84
    encoded = encoded[:-1]
    decrypted_num = decrypt(encoded, d, n)
    for num in decrypted_num:
        s += chr(int(num, 16))
    print(s)
    return s

def for_pgp_crypt_rsa(key, message, one_block):
    e_str, n_str = key.split('-')
    e = little_endian_to_int(e_str)
    n = little_endian_to_int(n_str)
    hex_msg = get_hex_key(message)
    hex_msg.reverse()
    message = ''.join(hex_msg)
    encoded = encrypt(message, e, n)
    return int_to_little_endian(encoded)

def for_pgp_decrypt_rsa(key, encoded, one_block):
    d_str, n_str = key.split('-')
    d = little_endian_to_int(d_str)
    n = little_endian_to_int(n_str)
    decrypted_num = decrypt(encoded, d, n)
    return decrypted_num
