#!/usr/bin/env python3
##
## EPITECH PROJECT, 2024
## my_pgp
## File description:
## python
##
import sys
from xor import get_hex_message, for_pgp_crypt_xor, for_pgp_decrypt_xor
from rsa import for_pgp_crypt_rsa, for_pgp_decrypt_rsa

def crypt_pgp_xor(key, one_block):
    # two_key = key.split(':')
    # message = sys.stdin.readline()
    # if message == "\n":
    #     return 84
    # hex_message = get_hex_message(message)
    # print(for_pgp_crypt_rsa(two_key[1], two_key[0], one_block))
    # print(for_pgp_crypt_xor(two_key[0], hex_message, one_block))
    return 0

def decrypt_pgp_xor(key, one_block):
    # two_key = key.split(':')
    # message = sys.stdin.readline()
    # if message == "\n":
    #     return 84
    # xor_key = for_pgp_decrypt_rsa(two_key[1], two_key[0], one_block)
    # print(for_pgp_decrypt_xor(xor_key, message, one_block))
    return 0
