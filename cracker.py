import hashlib
import time

HASH_FILE = "hashes.txt"
WORDLIST_FILE = "wordlist.txt"
ALGORITHM = "sha256"  # md5 or sha256
SALT = ""
SALT_POSITION = "suffix"  # prefix or suffix


def hash_word(word):
    if SALT:
        word = SALT + word if SALT_POSITION == "prefix" else word + SALT
    if ALGORITHM == "md5":
        return hashlib.md5(word.encode()).hexdigest()
    if ALGORITHM == "sha256":
        return hashlib.sha256(word.encode()).hexdigest()
    raise ValueError("Unsupported algorithm")


def main():
    start = time.time()

    with open(HASH_FILE, "r") as f:
        target_hashes = {line.strip() for line in f if line.strip()}

    with open(WORDLIST_FILE, "r") as f:
        words = [line.strip() for line in f if line.strip()]

    cracked = {}

    for word in words:
        hashed = hash_word(word)
        if hashed in target_hashes:
            print(f"[+] CRACKED: {hashed} -> {word}")
            cracked[hashed] = word

    end = time.time()
    print(f"\nFinished in {round(end - start, 2)} seconds")
    print(f"Total cracked: {len(cracked)}")


if __name__ == "__main__":
    main()