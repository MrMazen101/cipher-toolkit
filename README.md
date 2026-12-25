# Classical and Modern Ciphers: Desktop Demo

A CustomTkinter app for encrypting and decrypting text, built to learn how the algorithms work.

![The app encrypting a message with the Vigenère cipher](docs/app.png)

| Algorithm | Implementation |
|---|---|
| Vigenère, Vernam, Playfair, RC4 | Written from scratch |
| RSA (small numbers) | Written from scratch |
| MD5, SHA-256 | Written from scratch |
| DES, AES (single block) | PyCryptodome |

> For learning only. Several of these algorithms are broken or used here without padding, so do not
> protect real data with this tool.

## Run it

```bash
pip install -r requirements.txt
python security.py
```
