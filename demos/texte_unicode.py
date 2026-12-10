"""Observer caractères, octets et équivalence Unicode."""

from unicodedata import normalize


def main():
    compose = "été"
    decompose = "e\u0301te\u0301"
    tampon = compose.encode("utf-8")

    print("Caractères :", len(compose))
    print("Octets UTF-8 :", len(tampon), tampon.hex(" "))
    print("Saisies brutes égales :", compose == decompose)
    print("Après normalisation NFC :", compose == normalize("NFC", decompose))
    assert tampon.decode("utf-8") == compose
    assert len(compose) == 3 and len(tampon) == 5
    assert compose != decompose and normalize("NFC", decompose) == compose


if __name__ == "__main__":
    main()
