import hashlib

def crack_sha1_hash(hash_to_crack, use_salts=False):
    with open("top-10000-passwords.txt", "r", encoding="utf-8") as pw_file:
        passwords = [line.strip() for line in pw_file]

    if use_salts:
        with open("known-salts.txt", "r", encoding="utf-8") as salt_file:
            salts = [line.strip() for line in salt_file]
    else:
        salts = [""]  # lista con string vacío para iterar sin salts

    for password in passwords:
        for salt in salts:
            to_hash = f"{salt}{password}{salt}" if use_salts else password
            hashed = hashlib.sha1(to_hash.encode('utf-8')).hexdigest()
            if hashed == hash_to_crack:
                return password

    return "PASSWORD NOT IN DATABASE"
