import hashlib
import sys

def sha256_file(path, chunk_size=65536):
    h = hashlib.sha256()

    with open(path, "rb") as f:
        while chunk := f.read(chunk_size):
            h.update(chunk)

    return h.hexdigest()

print(sha256_file(sys.argv[1]))