"""Voir le tampon que Python prépare pour une interface native."""

import ctypes


def main():
    titre = "été"
    octets = titre.encode("utf-8")
    tampon = ctypes.create_string_buffer(octets)
    print("Longueur du texte :", len(titre))
    print("Longueur utile du tampon :", len(tampon.value))
    print("Taille allouée avec le NUL :", ctypes.sizeof(tampon))
    print("Caractère final :", tampon.raw[-1])
    assert len(titre) == 3 and len(tampon.value) == 5
    assert ctypes.sizeof(tampon) == 6 and tampon.value == octets


if __name__ == "__main__":
    main()
