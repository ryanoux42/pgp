#!/usr/bin/env python3
##
## EPITECH PROJECT, 2024
## my_pgp
## File description:
## python
##

import re
import sys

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

def get_hex_message(message):
    hex_msg = []
    message = message[:-1]

    for c in message:
        hex_value = str(hex(ord(c))[2:])
        if len(hex_value) == 1:
            hex_value = '0' + hex_value[0]
        hex_msg.append(hex_value)
    return hex_msg

def xor_block(key, msg_block):
    res = []
    for i in range(len(key)):
        res_elem = int(key[i], 16) ^ int(msg_block[i], 16)
        res_elem = hex(res_elem)[2:]
        if len(res_elem) != 2:
            res_elem = '0' + res_elem
        res.append(res_elem)
    return res

def crypt_xor(key, one_block):
    hex_key = get_hex_key(key)
    if hex_key == -1:
        return 84
    hex_key.reverse()
    # print('key :',hex_key)
    message = sys.stdin.readline()
    if message == "\n":
        return 84
    hex_message = get_hex_message(message)
    if hex_message == -1:
        return 84
    # print('msg :',hex_message)
    if one_block == True:
        if len(hex_key) != len(hex_message):
            return 84
        res = xor_block(hex_key, hex_message)
        res.reverse()
        print(''.join(res))
    else:
        # print('stream mode')
        len_key = len(hex_key)
        while len(hex_message) % len_key != 0:
            hex_message.append('00')
        # print(hex_message)
        res = []
        for i in range(0, len(hex_message), len_key):
            block = hex_message[i:i+len_key]
            # print('block :',block)
            res.extend(xor_block(hex_key, block))
        res.reverse()
        print(''.join(res))
    return 0

def decrypt_xor(key, one_block):
    hex_key = get_hex_key(key)
    if hex_key == -1:
        return 84
    hex_key.reverse()
    # print('key :',hex_key)
    message = sys.stdin.readline()
    if message == "\n":
        return 84
    hex_message = get_hex_key(message[:-1])
    if hex_message == -1:
        return 84
    # print('msg :',hex_message)
    hex_message.reverse()
    if one_block == True:
        if len(hex_key) != len(hex_message):
            return 84
        res = xor_block(hex_key, hex_message)
        decipher_text = ''
        for i in range(len(res)):
            decipher_text += chr(int(res[i], 16))
        print(decipher_text)
    else:
        # print('stream mode')
        len_key = len(hex_key)
        while len(hex_message) % len_key != 0:
            hex_message.append('00')
        # print(hex_message)
        res = []
        for i in range(0, len(hex_message), len_key):
            block = hex_message[i:i+len_key]
            # print('block :',block)
            res.extend(xor_block(hex_key, block))
        res = [elem for elem in res if elem != '00']
        decipher_text = ''
        for i in range(len(res)):
            decipher_text += chr(int(res[i], 16))
        print(decipher_text)
    return 0

def for_pgp_crypt_xor(key, hex_message, one_block):
    hex_key = get_hex_key(key)
    if hex_key == -1:
        return 84
    hex_key.reverse()
    if one_block == True:
        if len(hex_key) != len(hex_message):
            return 84
        res = xor_block(hex_key, hex_message)
        res.reverse()
    else:
        len_key = len(hex_key)
        while len(hex_message) % len_key != 0:
            hex_message.append('00')
        res = []
        for i in range(0, len(hex_message), len_key):
            block = hex_message[i:i+len_key]
            res.extend(xor_block(hex_key, block))
        res.reverse()
    return ''.join(res)

def for_pgp_decrypt_xor(hex_key, message, one_block):
    hex_key.reverse()
    hex_message = get_hex_key(message[:-1])
    if hex_message == -1:
        return 84
    hex_message.reverse()
    if one_block == True:
        if len(hex_key) != len(hex_message):
            return 84
        res = xor_block(hex_key, hex_message)
        decipher_text = ''
        for i in range(len(res)):
            decipher_text += chr(int(res[i], 16))
    else:
        len_key = len(hex_key)
        while len(hex_message) % len_key != 0:
            hex_message.append('00')
        res = []
        for i in range(0, len(hex_message), len_key):
            block = hex_message[i:i+len_key]
            res.extend(xor_block(hex_key, block))
        res = [elem for elem in res if elem != '00']
        decipher_text = ''
        for i in range(len(res)):
            decipher_text += chr(int(res[i], 16))
    return decipher_text
