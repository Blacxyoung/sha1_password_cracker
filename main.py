from password_cracker import crack_sha1_hash

def main():
    print("Ejecutando pruebas SHA-1 Password Cracker\n")

    # Pruebas sin salts
    print("Pruebas sin salts:")
    print("Hash: b305921a3723cd5d70a375cd21a61e60aabb84ec")
    print("Resultado esperado: sammy123")
    print("Resultado real:   ", crack_sha1_hash("b305921a3723cd5d70a375cd21a61e60aabb84ec"))
    print()

    print("Hash: c7ab388a5ebefbf4d550652f1eb4d833e5316e3e")
    print("Resultado esperado: abacab")
    print("Resultado real:   ", crack_sha1_hash("c7ab388a5ebefbf4d550652f1eb4d833e5316e3e"))
    print()

    print("Hash: 5baa61e4c9b93f3f0682250b6cf8331b7ee68fd8")
    print("Resultado esperado: password")
    print("Resultado real:   ", crack_sha1_hash("5baa61e4c9b93f3f0682250b6cf8331b7ee68fd8"))
    print()

    # Pruebas con salts
    print("Pruebas con salts:")
    print("Hash: 53d8b3dc9d39f0184144674e310185e41a87ffd5")
    print("Resultado esperado: superman")
    print("Resultado real:   ", crack_sha1_hash("53d8b3dc9d39f0184144674e310185e41a87ffd5", True))
    print()

    print("Hash: da5a4e8cf89539e66097acd2f8af128acae2f8ae")
    print("Resultado esperado: q1w2e3r4t5")
    print("Resultado real:   ", crack_sha1_hash("da5a4e8cf89539e66097acd2f8af128acae2f8ae", True))
    print()

    print("Hash: ea3f62d498e3b98557f9f9cd0d905028b3b019e1")
    print("Resultado esperado: bubbles1")
    print("Resultado real:   ", crack_sha1_hash("ea3f62d498e3b98557f9f9cd0d905028b3b019e1", True))
    print()

if __name__ == "__main__":
    main()
