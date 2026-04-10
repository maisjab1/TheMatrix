import sys
if __name__ == "__main__":

    if (sys.base_prefix != sys.prefix):
        vir = True
    else:
        vir = False
    print(f"MATRIX STATUS: { "Welcome to the construct" if vir else "You’re still plugged in"}")
    print(f"\nvirtual Environment: {sys.prefix if vir else "None"}")
    print(sys.executable)
