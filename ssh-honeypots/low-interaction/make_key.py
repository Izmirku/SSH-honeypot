import paramiko
from pathlib import Path
def make_key():
    key_file = Path("host_key")


    if not key_file.is_file():
        key = paramiko.RSAKey.generate(2048)
        key.write_private_key_file(key_file)
        print("made a new key")
    else:
        print("key already exits")
        key = paramiko.RSAKey.from_private_key_file(str(key_file))


    return key