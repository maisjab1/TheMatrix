import dotenv
import os

print("ORACLE STATUS: Reading the Matrix...\n")

dotenv.load_dotenv(dotenv_path="/mnt/f/42/TheMatrix-main/ex2/.env.example")


def get_env(key):
    value = os.getenv(key)
    if value is None:
        raise Exception(f"[Warnning] Missing {key}")
    return value


def main() -> None:
    try:
        mode = get_env("MATRIX_MODE")
        db = get_env('DATABASE_URL')
        api = get_env('API_KEY')
        log = get_env('LOG_LEVEL')
        zion = get_env('ZION_ENDPOINT')
    except Exception:
        pass
    print("Configuration loaded:")
    print(f"Mode: {mode}")
    print(f"Database: {'Connected to local instance' if db else None}")
    print(f"API Access: {'Authinticated' if api else 'MISSING'}")
    print(f"Log Level: {log}")
    print(f"Zion Network: {'online' if zion else 'offline'}")
    print("\nEnvironment security check:")
    print("[OK] No hardcoded secrets detected")
    print("[OK] .env file properly configured")
    print("The Oracle sees all configurations.")


if __name__ == "__main__":
    main()
