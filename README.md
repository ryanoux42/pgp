# 🔐 MY_PGP  

---

## 📖 Overview

**MY_PGP** is a cryptographic toolkit inspired by **Pretty Good Privacy (PGP)** — combining **symmetric** and **asymmetric encryption** to enable secure message exchange.  

It allows users to **cipher**, **decipher**, and **generate keys** using multiple algorithms:
- **XOR** (simple symmetric cipher)
- **AES-128** (strong symmetric cipher)
- **RSA** (asymmetric cryptosystem)
- **PGP-XOR** and **PGP-AES** (hybrid encryption combining RSA + symmetric methods)

This project demonstrates key cryptography principles — **data representation, key generation, encryption/decryption**, and **secure key exchange** — in a practical command-line application.

---

## 🧮 Nomenclature

- Data can be represented as:
  - A **sequence of bytes**
  - A **number** (displayed as a *little-endian hexadecimal*)
- **Example:**  
  The 32-bit integer `0x1234567` → **little-endian:** `67452301`
- Messages are always byte sequences; numbers are used for keys and intermediate computations.

---

## 🧰 Usage

```bash
./my_pgp CRYPTO_SYSTEM MODE [OPTIONS] [key]
```

### Arguments

| Argument | Description |
|-----------|--------------|
| **CRYPTO_SYSTEM** | Algorithm to use — `"xor"`, `"aes"`, `"rsa"`, `"pgp-xor"`, `"pgp-aes"` |
| **MODE** | `-c` (cipher), `-d` (decipher), `-g` (generate keys — RSA only) |
| **OPTIONS** | `-b` for **block mode** — encrypt one block (same size as key) |
| **key** | Symmetric or asymmetric key used for encryption/decryption |

The message is **read from standard input (stdin)**.

---

## 🧩 Modes

### 1. XOR — Simple Symmetric Cipher

A lightweight encryption method based on the **XOR operation**.

Formula:  
> `cipher = message ⊕ key`

#### Example (block mode)

```bash
echo "You know nothing, Jon Snow" > message
./my_pgp xor -c -b 576861742069732064656164206d6179206e6576657220646965 < message > ciphered
cat ciphered
# 20070f2700071c6a4449060a490515164e4e12190b190011063c
```

To decrypt:
```bash
./my_pgp xor -d -b 576861742069732064656164206d6179206e6576657220646965 < ciphered
```

✅ *XOR is simple but insecure unless the key is as long as the message and used once (One-Time Pad).*

---

### 2. AES — Symmetric 128-bit Cipher

Implements the **AES (Advanced Encryption Standard)** algorithm with a 128-bit key (4 × 32-bit words).

#### Example

```bash
echo "All men must die" > message
./my_pgp aes -c -b 57696e74657220697320636f6d696e67 < message > ciphered
cat ciphered
# 744ce22c385958348f0df26eceb62eef
```

Decrypt:
```bash
./my_pgp aes -d -b 57696e74657220697320636f6d696e67 < ciphered
# All men must die
```

In stream mode, AES processes the message in blocks, padding the last one with zeros if needed.

---

### 3. RSA — Asymmetric Encryption

Implements **key generation**, **encryption**, and **decryption** using the **RSA algorithm**.

- Key generation (`-g P Q`):
  - `P`, `Q` are prime numbers.
  - Computes:
    - **Public key:** `(e, n)`
    - **Private key:** `(d, n)`
  - Uses **Carmichael’s totient function** for key exponents.
  - Chooses **e** as the largest valid Fermat prime.

#### Example

```bash
./my_pgp rsa -g d3 e3
# public key: 0101-19bb
# private key: 9d5b-19bb
```

Encrypt:
```bash
echo "WF" | ./my_pgp rsa -c 0101-19bb
# 8f84
```

Decrypt:
```bash
echo "8f84" | ./my_pgp rsa -d 9d5b-19bb
# WF
```

RSA always handles data as a **single number** (little-endian encoded bytes).

---

### 4. PGP — Hybrid Encryption

Combines the **speed of symmetric encryption** with the **security of RSA**.

Two variants:
- `pgp-xor` → XOR + RSA  
- `pgp-aes` → AES + RSA  

#### Encryption process
1. Pick a symmetric key.
2. Encrypt the **message** with the symmetric algorithm.
3. Encrypt the **symmetric key** with **RSA**.
4. Output both:
   - Line 1 → encrypted symmetric key
   - Line 2 → encrypted message

#### Example (PGP-AES)

```bash
echo "All men must die" | ./my_pgp pgp-aes -c -b 57696e74657220697320636f6d696e67:010001-c9f9...
```

Output:
```
97f2af4c1b712008c1e46935f446756443a8a700f20581d138e4e6916afe5c5f...
744ce22c385958348f0df26eceb62eef
```

Decryption reverses the process using the **private RSA key**.

---

## 🧾 Exit Codes

| Code | Meaning |
|------|----------|
| **0** | Success / normal execution |
| **1** | Decryption failed / invalid state |
| **84** | Error (invalid argument, key, or map) |

---

## 🧠 Key Concepts Illustrated

- **Little-endian hexadecimal encoding**
- **Symmetric vs Asymmetric encryption**
- **RSA key generation using Carmichael’s totient**
- **PGP hybrid model** for secure key exchange
- **Block and stream cipher modes**
- **Data padding**

---

## 👥 Authors

- Ryan Hercule (ryan.hercule@epitech.eu | [Linkedin](https://www.linkedin.com/in/ryan-hercule/))
- Jean-garice Denoncin (jean-garice.denoncin@epitech.eu | [Linkedin](https://www.linkedin.com/in/jean-garice-denoncin/))


