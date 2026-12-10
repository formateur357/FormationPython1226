import dis

def ttc(prix):
    return prix * 1.2

if __name__ == "__main__":
    print((len.__doc__ or "Pas de docstring").splitlines()[0])
    dis.dis(ttc)
