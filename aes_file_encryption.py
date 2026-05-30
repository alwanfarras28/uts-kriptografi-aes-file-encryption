from Crypto.Cipher import AES
from Crypto.Protocol.KDF import PBKDF2
from Crypto.Random import get_random_bytes
from Crypto.Hash import SHA256
import os

BLOCK_SIZE = 16


def pad(data):
    padding_length = BLOCK_SIZE - len(data) % BLOCK_SIZE
    return data + bytes([padding_length]) * padding_length


def unpad(data):
    padding_length = data[-1]
    return data[:-padding_length]


def generate_key(password, salt):
    return PBKDF2(
        password,
        salt,
        dkLen=32,
        count=100000,
        hmac_hash_module=SHA256
    )


def encrypt_file(input_file, output_file, password):
    salt = get_random_bytes(16)
    iv = get_random_bytes(16)
    key = generate_key(password, salt)

    cipher = AES.new(key, AES.MODE_CBC, iv)

    with open(input_file, "rb") as file:
        plaintext = file.read()

    ciphertext = cipher.encrypt(pad(plaintext))

    with open(output_file, "wb") as file:
        file.write(salt + iv + ciphertext)

    print("\n=== ENKRIPSI BERHASIL ===")
    print("File asli       :", input_file)
    print("File terenkripsi:", output_file)
    print("Mode AES        : CBC")
    print("Ukuran key      : 256 bit")


def decrypt_file(input_file, output_file, password):
    with open(input_file, "rb") as file:
        data = file.read()

    salt = data[:16]
    iv = data[16:32]
    ciphertext = data[32:]

    key = generate_key(password, salt)
    cipher = AES.new(key, AES.MODE_CBC, iv)

    try:
        plaintext = unpad(cipher.decrypt(ciphertext))

        with open(output_file, "wb") as file:
            file.write(plaintext)

        print("\n=== DEKRIPSI BERHASIL ===")
        print("File terenkripsi:", input_file)
        print("File hasil      :", output_file)

    except Exception:
        print("\nDekripsi gagal! Password/key salah atau file rusak.")


def tampilkan_file(nama_file):
    if not os.path.exists(nama_file):
        print("\nFile tidak ditemukan.")
        return

    print("\n=== ISI FILE ===")
    print("Nama file:", nama_file)
    print("-" * 50)

    try:
        with open(nama_file, "r", encoding="utf-8") as file:
            print(file.read())
    except:
        print("File tidak dapat ditampilkan karena berbentuk biner/terenkripsi.")

    print("-" * 50)


def menu():
    while True:
        print("\n==============================================")
        print("     APLIKASI ENKRIPSI FILE AES PYTHON")
        print("==============================================")
        print("[1] Enkripsi File")
        print("[2] Dekripsi File")
        print("[3] Tampilkan Isi File")
        print("[4] Keluar")

        pilihan = input("\nPilih menu: ")

        if pilihan == "1":
            input_file = input("Masukkan nama file asli       : ")
            output_file = input("Masukkan nama file enkripsi   : ")
            password = input("Masukkan password/key         : ")
            encrypt_file(input_file, output_file, password)

        elif pilihan == "2":
            input_file = input("Masukkan nama file terenkripsi: ")
            output_file = input("Masukkan nama file hasil      : ")
            password = input("Masukkan password/key         : ")
            decrypt_file(input_file, output_file, password)

        elif pilihan == "3":
            nama_file = input("Masukkan nama file: ")
            tampilkan_file(nama_file)

        elif pilihan == "4":
            print("\nProgram selesai.")
            break

        else:
            print("\nPilihan tidak valid!")


menu()