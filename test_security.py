import hashlib

import pytest

import security as s


@pytest.mark.parametrize("text", ["", "abc", "a" * 55, "a" * 56, "a" * 64, "The quick brown fox" * 9])
def test_hashes_match_hashlib(text):
    assert s.md5_custom(text) == hashlib.md5(text.encode()).hexdigest()
    assert s.sha256_custom(text) == hashlib.sha256(text.encode()).hexdigest()


def test_vigenere_known_answer_and_round_trip():
    assert s.vigenere_encrypt("ATTACKATDAWN", "LEMON") == "LXFOPVEFRNHR"
    assert s.vigenere_decrypt("LXFOPVEFRNHR", "LEMON") == "ATTACKATDAWN"


def test_aes_known_answer():
    plain, key = "00112233445566778899AABBCCDDEEFF", "000102030405060708090A0B0C0D0E0F"
    cipher = s.aes_custom_encrypt(plain, key)
    assert cipher == "69C4E0D86A7B0430D8CDB78070B4C55A"
    assert s.aes_custom_decrypt(cipher, key) == plain


def test_des_round_trip():
    cipher = s.des_custom_encrypt("0123456789ABCDEF", "133457799BBCDFF1")
    assert cipher == "85E813540F0AB405"
    assert s.des_custom_decrypt(cipher, "133457799BBCDFF1") == "0123456789ABCDEF"


def test_rc4_round_trip():
    assert s.rc4_decrypt(s.rc4_encrypt("10 20 30", "1 2 3"), "1 2 3") == "10 20 30"
