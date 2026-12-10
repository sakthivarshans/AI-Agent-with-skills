---
name: security
description: Passwords, hashing, base64 encoding/decoding and random numbers.
keywords: [password, hash, sha256, md5, sha1, base64, encode, decode, encrypt, random, secure, checksum]
tools: [generate_password, hash_text, base64_encode, base64_decode, random_number]
---
# Security & encoding skill

## Tool guide
- `generate_password(length)`, `hash_text(text, algorithm)`,
- `base64_encode(text)` / `base64_decode(text)`, `random_number(low, high)`.

## Rules
Hashing is one-way: never claim a hash can be "decrypted". Base64 is encoding, NOT encryption.
