import sys
from importlib.util import find_spec

if __name__ == "__main__":
    print("Python ::", sys.version.split()[0])
    print("version >= 3.12 : ", sys.version_info >= (3, 12))
    print("Executable : ", sys.executable)
    print("Dans un venv : ", sys.prefix != sys.base_prefix)
    
    if find_spec("tabulate") is not None:
        import tabulate
        print("tabulate :", tabulate.__file__)
    else:
        print("tabulate : not found")