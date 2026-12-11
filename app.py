import sys

VERSION = "1.0.1"

def add(a, b):
return a + b

if __name__ == "__main__":
if "--smoke" in sys.argv:
    assert add(2, 2) == 4, "Smoke test failed!"
    print(f"SMOKE TEST OK: App version {VERSION} is healthy.")
    sys.exit(0)
print(f"=== Application v{VERSION} started in Production! ===")
