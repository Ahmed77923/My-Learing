import platform
import sys


def main() -> None:
    print("Running inside a container!")
    print(f"Python version: {sys.version.split()[0]}")
    print(f"Platform: {platform.platform()}")
    print(f"Hostname: {platform.node()}")


if __name__ == "__main__":
    main()
