import sys
import urllib.error
import urllib.request


def main() -> None:
    default_base = "http://localhost:5000"
    if len(sys.argv) >= 4:
        base_url = sys.argv[1].rstrip("/")
        a = float(sys.argv[2])
        b = float(sys.argv[3])
    else:
        raw_url = input(f"Enter service base URL (press Enter for {default_base}): ").strip()
        base_url = raw_url.rstrip("/") if raw_url else default_base
        a = float(input("Enter first number (a): ").strip())
        b = float(input("Enter second number (b): ").strip())

    print(f"\nCalling {base_url} ...")
    for path in ["/", "/api/info"]:
        with urllib.request.urlopen(f"{base_url}{path}") as resp:
            print(f"GET {path} [{resp.status}] -> {resp.read().decode('utf-8')}")

    for op in ["add", "subtract", "multiply", "divide"]:
        url = f"{base_url}/api/{op}?a={a}&b={b}"
        try:
            with urllib.request.urlopen(url) as resp:
                print(f"{op.upper()} [{resp.status}] -> {resp.read().decode('utf-8')}")
        except urllib.error.HTTPError as exc:
            print(f"{op.upper()} [{exc.code}] -> {exc.read().decode('utf-8')}")


if __name__ == "__main__":
    main()
