
import importlib

def check_package(name):
    try:
        module = importlib.import_module(name)
        return module, True
    except Exception:
        return None, False

if __name__ == "__main__":
    print("LOADING STATUS: Loading programs...")
    print("Checking dependencies:")
    packages = ["pandas", "numpy", "matplotlib"]
    loaded = {}
    for pkg in packages:
        module, stat = check_package(pkg)
        if stat:
            print(f"[OK] {pkg} loaded")
            loaded[pkg] = module
        else:
            print(f"[ERROR] {pkg} missing")
    if len(loaded) != len(packages):
        print("\nInstall with:")
        print("pip install -r requirements.txt")
        print("or")
        print("poetry install")
    else:
        np = loaded["numpy"]
        pd = loaded["pandas"]
        plt = loaded["matplotlib"]

        print("\nAnalyzing Matrix data...")

        data = np.random.randn(1000)
        df = pd.DataFrame(data, columns=["values"])

        df.plot(kind="hist")

        plt.savefig("matrix_analysis.png")

        print("Analysis complete!")
        print("Results saved to: matrix_analysis.png")

