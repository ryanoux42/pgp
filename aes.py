#!/usr/bin/env python3
##
## EPITECH PROJECT, 2024
## my_pgp
## File description:
## python
##
import re
import sys

SBOX = [
    [0x63, 0x7c, 0x77, 0x7b, 0xf2, 0x6b, 0x6f, 0xc5, 0x30, 0x01, 0x67, 0x2b, 0xfe, 0xd7, 0xab, 0x76],
    [0xca, 0x82, 0xc9, 0x7d, 0xfa, 0x59, 0x47, 0xf0, 0xad, 0xd4, 0xa2, 0xaf, 0x9c, 0xa4, 0x72, 0xc0],
    [0xb7, 0xfd, 0x93, 0x26, 0x36, 0x3f, 0xf7, 0xcc, 0x34, 0xa5, 0xe5, 0xf1, 0x71, 0xd8, 0x31, 0x15],
    [0x04, 0xc7, 0x23, 0xc3, 0x18, 0x96, 0x05, 0x9a, 0x07, 0x12, 0x80, 0xe2, 0xeb, 0x27, 0xb2, 0x75],
    [0x09, 0x83, 0x2c, 0x1a, 0x1b, 0x6e, 0x5a, 0xa0, 0x52, 0x3b, 0xd6, 0xb3, 0x29, 0xe3, 0x2f, 0x84],
    [0x53, 0xd1, 0x00, 0xed, 0x20, 0xfc, 0xb1, 0x5b, 0x6a, 0xcb, 0xbe, 0x39, 0x4a, 0x4c, 0x58, 0xcf],
    [0xd0, 0xef, 0xaa, 0xfb, 0x43, 0x4d, 0x33, 0x85, 0x45, 0xf9, 0x02, 0x7f, 0x50, 0x3c, 0x9f, 0xa8],
    [0x51, 0xa3, 0x40, 0x8f, 0x92, 0x9d, 0x38, 0xf5, 0xbc, 0xb6, 0xda, 0x21, 0x10, 0xff, 0xf3, 0xd2],
    [0xcd, 0x0c, 0x13, 0xec, 0x5f, 0x97, 0x44, 0x17, 0xc4, 0xa7, 0x7e, 0x3d, 0x64, 0x5d, 0x19, 0x73],
    [0x60, 0x81, 0x4f, 0xdc, 0x22, 0x2a, 0x90, 0x88, 0x46, 0xee, 0xb8, 0x14, 0xde, 0x5e, 0x0b, 0xdb],
    [0xe0, 0x32, 0x3a, 0x0a, 0x49, 0x06, 0x24, 0x5c, 0xc2, 0xd3, 0xac, 0x62, 0x91, 0x95, 0xe4, 0x79],
    [0xe7, 0xc8, 0x37, 0x6d, 0x8d, 0xd5, 0x4e, 0xa9, 0x6c, 0x56, 0xf4, 0xea, 0x65, 0x7a, 0xae, 0x08],
    [0xba, 0x78, 0x25, 0x2e, 0x1c, 0xa6, 0xb4, 0xc6, 0xe8, 0xdd, 0x74, 0x1f, 0x4b, 0xbd, 0x8b, 0x8a],
    [0x70, 0x3e, 0xb5, 0x66, 0x48, 0x03, 0xf6, 0x0e, 0x61, 0x35, 0x57, 0xb9, 0x86, 0xc1, 0x1d, 0x9e],
    [0xe1, 0xf8, 0x98, 0x11, 0x69, 0xd9, 0x8e, 0x94, 0x9b, 0x1e, 0x87, 0xe9, 0xce, 0x55, 0x28, 0xdf],
    [0x8c, 0xa1, 0x89, 0x0d, 0xbf, 0xe6, 0x42, 0x68, 0x41, 0x99, 0x2d, 0x0f, 0xb0, 0x54, 0xbb, 0x16]
    ]

RCON = [0x00000000, 0x01000000, 0x02000000,
		0x04000000, 0x08000000, 0x10000000, 
		0x20000000, 0x40000000, 0x80000000, 
		0x1b000000, 0x36000000]

INV_SBOX = [
    [0x52, 0x09, 0x6a, 0xd5, 0x30, 0x36, 0xa5, 0x38, 0xbf, 0x40, 0xa3, 0x9e, 0x81, 0xf3, 0xd7, 0xfb],
    [0x7c, 0xe3, 0x39, 0x82, 0x9b, 0x2f, 0xff, 0x87, 0x34, 0x8e, 0x43, 0x44, 0xc4, 0xde, 0xe9, 0xcb],
    [0x54, 0x7b, 0x94, 0x32, 0xa6, 0xc2, 0x23, 0x3d, 0xee, 0x4c, 0x95, 0x0b, 0x42, 0xfa, 0xc3, 0x4e],
    [0x08, 0x2e, 0xa1, 0x66, 0x28, 0xd9, 0x24, 0xb2, 0x76, 0x5b, 0xa2, 0x49, 0x6d, 0x8b, 0xd1, 0x25],
    [0x72, 0xf8, 0xf6, 0x64, 0x86, 0x68, 0x98, 0x16, 0xd4, 0xa4, 0x5c, 0xcc, 0x5d, 0x65, 0xb6, 0x92],
    [0x6c, 0x70, 0x48, 0x50, 0xfd, 0xed, 0xb9, 0xda, 0x5e, 0x15, 0x46, 0x57, 0xa7, 0x8d, 0x9d, 0x84],
    [0x90, 0xd8, 0xab, 0x00, 0x8c, 0xbc, 0xd3, 0x0a, 0xf7, 0xe4, 0x58, 0x05, 0xb8, 0xb3, 0x45, 0x06],
    [0xd0, 0x2c, 0x1e, 0x8f, 0xca, 0x3f, 0x0f, 0x02, 0xc1, 0xaf, 0xbd, 0x03, 0x01, 0x13, 0x8a, 0x6b],
    [0x3a, 0x91, 0x11, 0x41, 0x4f, 0x67, 0xdc, 0xea, 0x97, 0xf2, 0xcf, 0xce, 0xf0, 0xb4, 0xe6, 0x73],
    [0x96, 0xac, 0x74, 0x22, 0xe7, 0xad, 0x35, 0x85, 0xe2, 0xf9, 0x37, 0xe8, 0x1c, 0x75, 0xdf, 0x6e],
    [0x47, 0xf1, 0x1a, 0x71, 0x1d, 0x29, 0xc5, 0x89, 0x6f, 0xb7, 0x62, 0x0e, 0xaa, 0x18, 0xbe, 0x1b],
    [0xfc, 0x56, 0x3e, 0x4b, 0xc6, 0xd2, 0x79, 0x20, 0x9a, 0xdb, 0xc0, 0xfe, 0x78, 0xcd, 0x5a, 0xf4],
    [0x1f, 0xdd, 0xa8, 0x33, 0x88, 0x07, 0xc7, 0x31, 0xb1, 0x12, 0x10, 0x59, 0x27, 0x80, 0xec, 0x5f],
    [0x60, 0x51, 0x7f, 0xa9, 0x19, 0xb5, 0x4a, 0x0d, 0x2d, 0xe5, 0x7a, 0x9f, 0x93, 0xc9, 0x9c, 0xef],
    [0xa0, 0xe0, 0x3b, 0x4d, 0xae, 0x2a, 0xf5, 0xb0, 0xc8, 0xeb, 0xbb, 0x3c, 0x83, 0x53, 0x99, 0x61],
    [0x17, 0x2b, 0x04, 0x7e, 0xba, 0x77, 0xd6, 0x26, 0xe1, 0x69, 0x14, 0x63, 0x55, 0x21, 0x0c, 0x7d]
]

def add_round_key(key, message):
    round_key = [[], [], [], []]

    for i in range(4):
        for j in range(4):
            res = int(key[i][j], 16) ^ int(message[i][j], 16)
            res = str(hex(res)[2:])
            if len(res) != 2:
                res = '0' + res[0]
            round_key[i].append(res)
    return round_key

def rot_word(word):
	return word[1:] + word[:1]

def shift_rows(msg):
    msg = transpose_matrix(msg)
    msg[1] = msg[1][1:] + msg[1][:1]
    msg[2] = msg[2][2:] + msg[2][:2]
    msg[3] = msg[3][3:] + msg[3][:3]
    msg = transpose_matrix(msg)
    return msg

def inv_shift_rows(msg):
    msg = transpose_matrix(msg)
    msg[1] = msg[1][-1:] + msg[1][:-1]
    msg[2] = msg[2][-2:] + msg[2][:-2]
    msg[3] = msg[3][-3:] + msg[3][:-3]
    msg = transpose_matrix(msg)
    return msg

def sub_word(word):
    new_word = []

    for i in range(4):
        y = int(word[i][0], 16)
        x = int(word[i][1], 16)
        sbox_value = str(hex(SBOX[y][x])[2:])
        if len(sbox_value) != 2:
            sbox_value = '0' + sbox_value[0]
        new_word.append(sbox_value)
    # print('subword ',new_word)
    return new_word

def sub_byte(msg):

    for i in range(4):
        msg[i] = sub_word(msg[i])
    return msg

def inv_sub_word(word):
    new_word = []

    for i in range(4):
        y = int(word[i][0], 16)
        x = int(word[i][1], 16)
        sbox_value = str(hex(INV_SBOX[y][x])[2:])
        if len(sbox_value) != 2:
            sbox_value = '0' + sbox_value[0]
        new_word.append(sbox_value)
    # print('subword ',new_word)
    return new_word

def inv_sub_byte(msg):

    for i in range(4):
        msg[i] = inv_sub_word(msg[i])
    return msg

def mult_aes_gf(fix_matrix, msg):
    result = 0

    for i in range(8):
        if msg & 1:
            result ^= fix_matrix
        fix_matrix <<= 1
        if fix_matrix & 0x100:
            fix_matrix ^= 0x11B
        msg >>= 1
    return result

def mult_matrix_aes_gf(fixed_matrix, msg):
    res = [[0] * 4 for _ in range(4)]

    for i in range(4):
        for j in range(4):
            for x in range(4):
                res[i][j] = res[i][j] ^ mult_aes_gf(fixed_matrix[i][x], msg[x][j])
    return res

def transpose_matrix(matrix):
    new_matrix = []

    for i in range(4):
        new_row = []
        for j in range(4):
            new_row.append(matrix[j][i])
        new_matrix.append(new_row)
    return new_matrix

def mix_columns(msg):
    matrix = [
        ['02', '03', '01', '01'],
        ['01', '02', '03', '01'],
        ['01', '01', '02', '03'],
        ['03', '01', '01', '02']
    ]

    msg = transpose_matrix(msg)
    matrix_int = [[int(x, 16) for x in row] for row in matrix]
    key_int = [[int(x, 16) for x in row] for row in msg]
    # print('matrix :',matrix_int)
    # print('msg :', key_int)
    result = mult_matrix_aes_gf(matrix_int, key_int)
    # print(result)
    for (i, row) in enumerate(result):
        for j in range(4):
            hex_value = str(hex(row[j])[2:])
            if len(hex_value) == 1:
                hex_value = '0' + hex_value[0]
            msg[i][j] = hex_value
    msg = transpose_matrix(msg)
    # print('result hex :',msg)
    return msg

def inv_mix_columns(msg):
    matrix = [
        ['0e', '0b', '0d', '09'],
        ['09', '0e', '0b', '0d'],
        ['0d', '09', '0e', '0b'],
        ['0b', '0d', '09', '0e']
    ]

    msg = transpose_matrix(msg)
    matrix_int = [[int(x, 16) for x in row] for row in matrix]
    key_int = [[int(x, 16) for x in row] for row in msg]
    # print('matrix :',matrix_int)
    # print('msg :', key_int)
    result = mult_matrix_aes_gf(matrix_int, key_int)
    # print(result)
    for (i, row) in enumerate(result):
        for j in range(4):
            hex_value = str(hex(row[j])[2:])
            if len(hex_value) == 1:
                hex_value = '0' + hex_value[0]
            msg[i][j] = hex_value
    msg = transpose_matrix(msg)
    # print('result hex :',msg)
    return msg

def split_hex_word(hex_str):
    word = []
    matchs = re.findall(r'[\da-f][\da-f]', hex_str)

    for pair in matchs:
        hex_value = int(pair, 16)
        hex_value = str(hex(hex_value)[2:])
        if len(hex_value) == 1:
            hex_value = '0' + hex_value[0]
        word.append(hex_value)
    return word

def key_expansion(key):
    words = [None] * 44

    for i in range(4):
        words[i] = [key[4 * i], key[4 * i + 1], key[4 * i + 2], key[4 * i + 3]]
    for i in range(4, 44):
        ok = 0
        temp = words[i - 1]
        if i % 4 == 0:
            res_sub_word = sub_word(rot_word(temp))
            res_sub_word = ''.join(res_sub_word)
            rcon = bin(RCON[int(i / 4)])
            res_sub_word = bin(int(res_sub_word, 16))
            temp = int(res_sub_word, 2) ^ int(rcon, 2)
            temp = hex(temp)[2:]
            ok = 1
        if ok == 0:
            temp = ''.join(temp)
        word = words[i - 4]
        word = ''.join(word)
        # print('word: ',bin(int(str(word), 16)))
        # print('temp: ',bin(int(str(temp), 16)))
        res = int(word, 16) ^ int(temp, 16)
        res = hex(res)[2:]
        while len(res) != 8:
            res = '0' + res
        # print('res :',res)
        words[i] = [res[:2], res[2:4], res[4:6], res[6:8]]
    sub_keys = []
    for i in range(0, len(words), 4):
        sub_keys.append(words[i:i+4])
    return sub_keys

def get_hex_key(key):
    hex_key = []
    matchs = re.findall(r'[\da-f][\da-f]', key)

    if len(matchs) != 16:
        return -1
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
    if len(hex_msg) != 16:
        return -1
    hex_msg = [hex_msg[i:i + 4] for i in range(0, len(hex_msg), 4)]
    return hex_msg

def crypt_aes(key, one_block):
    if len(key) != 32:
        print("need key 128 bytes")
        return 84
    hex_key = get_hex_key(key)
    if hex_key == -1:
        return 84
    message = sys.stdin.readline()
    if message == "\n":
        return 84
    hex_message = get_hex_message(message)
    if hex_message == -1:
        return 84
    # print('msg :',hex_message)
    hex_key_grp = [hex_key[i:i + 4] for i in range(0, len(hex_key), 4)]
    # print('key little endian :', hex_key_grp)
    hex_key = []
    for i in range(4):
        hex_key_grp[i].reverse()
        hex_key.extend(hex_key_grp[i])
    # print('og key big endian :',hex_key)
    sub_keys = key_expansion(hex_key)
    # print('all sub keys :')
    # for i in range(len(sub_keys)):
    #     print('key ',i,sub_keys[i])
    hex_message = add_round_key(sub_keys[0], hex_message)
    # print('round 0 add round key :', hex_message)
    for i in range(1, 10):
        # print('round :', i)
        hex_message = sub_byte(hex_message)
        # print('sub_byte: ',hex_message)
        hex_message = shift_rows(hex_message)
        # print('shift_rows: ',hex_message)
        hex_message = mix_columns(hex_message)
        # print('mix_columns :', hex_message)
        hex_message = add_round_key(sub_keys[i], hex_message)
        # print('used sub key :', sub_keys[i])
        # print('add round key :', hex_message)
    # print('round : 10')
    hex_message = sub_byte(hex_message)
    # print('sub_byte: ',hex_message)
    hex_message = shift_rows(hex_message)
    # print('shift_rows: ',hex_message)
    hex_message = add_round_key(sub_keys[10], hex_message)
    # print('add round key :', hex_message)
    cipher_text = ''.join(hex_message[0][::-1]) + ''.join(hex_message[1][::-1]) + ''.join(hex_message[2][::-1]) + ''.join(hex_message[3][::-1])
    print(cipher_text)
    return 0

def decrypt_aes(key, one_block):
    if len(key) != 32:
        print("need key 128 bytes")
        return 84
    hex_key = get_hex_key(key)
    if hex_key == -1:
        return 84
    message = sys.stdin.readline()
    if message == "\n":
        return 84
    hex_message = get_hex_key(message)
    if hex_message == -1:
        return 84
    hex_message = [hex_message[i:i + 4] for i in range(0, len(hex_message), 4)]
    for i in range(4):
        hex_message[i].reverse()
    # print('msg :',hex_message)
    hex_key_grp = [hex_key[i:i + 4] for i in range(0, len(hex_key), 4)]
    # print('key little endian :', hex_key_grp)
    hex_key = []
    for i in range(4):
        hex_key_grp[i].reverse()
        hex_key.extend(hex_key_grp[i])
    # print('og key big endian :',hex_key)
    sub_keys = key_expansion(hex_key)
    # print('all sub keys :')
    # for i in range(len(sub_keys)):
    #     print('key ',i,sub_keys[i])
    hex_message = add_round_key(sub_keys[10], hex_message)
    # print('round 10 add round key :', hex_message)
    for i in range(9, 0, -1):
        # print('round :', i)
        hex_message = inv_shift_rows(hex_message)
        # print('inv_shift_rows: ',hex_message)
        hex_message = inv_sub_byte(hex_message)
        # print('inv_sub_byte: ',hex_message)
        hex_message = add_round_key(sub_keys[i], hex_message)
        # print('add round key :', hex_message)
        hex_message = inv_mix_columns(hex_message)
        # print('inv_mix_columns :', hex_message)
    # print('round : 0')
    hex_message = inv_shift_rows(hex_message)
    # print('inv_shift_rows: ',hex_message)
    hex_message = inv_sub_byte(hex_message)
    # print('inv_sub_byte: ',hex_message)
    hex_message = add_round_key(sub_keys[0], hex_message)
    # print('add round key :', hex_message)
    decipher_text = ''
    for i in range(4):
        for j in range(4):
            decipher_text += chr(int(hex_message[i][j], 16))
    print(decipher_text)
    return 0

def for_pgp_crypt_aes(key, hex_message, one_block):
    if len(key) != 32:
        print("need key 128 bytes")
        return 84
    hex_key = get_hex_key(key)
    if hex_key == -1:
        return 84
    hex_key_grp = [hex_key[i:i + 4] for i in range(0, len(hex_key), 4)]
    hex_key = []
    for i in range(4):
        hex_key_grp[i].reverse()
        hex_key.extend(hex_key_grp[i])
    sub_keys = key_expansion(hex_key)
    hex_message = add_round_key(sub_keys[0], hex_message)
    for i in range(1, 10):
        hex_message = sub_byte(hex_message)
        hex_message = shift_rows(hex_message)
        hex_message = mix_columns(hex_message)
        hex_message = add_round_key(sub_keys[i], hex_message)
    hex_message = sub_byte(hex_message)
    hex_message = shift_rows(hex_message)
    hex_message = add_round_key(sub_keys[10], hex_message)
    cipher_text = ''.join(hex_message[0][::-1]) + ''.join(hex_message[1][::-1]) + ''.join(hex_message[2][::-1]) + ''.join(hex_message[3][::-1])
    return cipher_text

def for_pgp_decrypt_aes(hex_key, message, one_block):
    if len(hex_key) != 16:
        print("need key 16 bytes")
        return 84
    hex_message = get_hex_key(message)
    if hex_message == -1:
        return 84
    hex_message = [hex_message[i:i + 4] for i in range(0, len(hex_message), 4)]
    for i in range(4):
        hex_message[i].reverse()
    hex_key_grp = [hex_key[i:i + 4] for i in range(0, len(hex_key), 4)]
    hex_key = []
    for i in range(4):
        hex_key_grp[i].reverse()
        hex_key.extend(hex_key_grp[i])
    sub_keys = key_expansion(hex_key)
    hex_message = add_round_key(sub_keys[10], hex_message)
    for i in range(9, 0, -1):
        hex_message = inv_shift_rows(hex_message)
        hex_message = inv_sub_byte(hex_message)
        hex_message = add_round_key(sub_keys[i], hex_message)
        hex_message = inv_mix_columns(hex_message)
    hex_message = inv_shift_rows(hex_message)
    hex_message = inv_sub_byte(hex_message)
    hex_message = add_round_key(sub_keys[0], hex_message)
    decipher_text = ''
    for i in range(4):
        for j in range(4):
            decipher_text += chr(int(hex_message[i][j], 16))
    return decipher_text
