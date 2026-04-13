import sys
import os
if __name__ == "__main__":

    if (sys.base_prefix != sys.prefix):
        vir = True
    else:
        vir = False
    print("MATRIX STATUS:"
          f"{'Welcome to the construct' if vir else 'You’re still plugged in'}"
          "\n")
    print(f"Current Python: {sys.executable}")
    print("virtual Environment:"
          f"{os.path.basename(sys.prefix) if vir else 'None Detected'}")
    if not vir:
        print("\nWARNING: You’re in the global environment!\nThe machines can"
              "see everything you install.")
        print("\nTo enter the construct, run:")
        print("python -m venv matrix_env")
        print("source matrix_env/bin/activate # On Unix")
        print("matrix_env\\Scripts\\activate # On Windows")
        print("\nThen run this program again.")
    else:
        print(f"Environment path: {sys.prefix}")
        print("\nSUCCESS: You’re in an isolated environment!")
        print("Safe to install packages without affecting the global system.")
        print("\nPackage installation path:")
        print(f"{sys.prefix}/lib/python3.11/site-packages")
