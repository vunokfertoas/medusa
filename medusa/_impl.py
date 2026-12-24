import sys
def main():
    print("medusa ready — use: python -m medusa --help")
    if sys.argv[1:]: print("args:", " ".join(sys.argv[1:]))
