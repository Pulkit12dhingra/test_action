import os


def main() -> None:
    """Report whether TEST_SECRET is configured without revealing its value."""
    if os.getenv("TEST_SECRET"):
        print("TEST_SECRET is configured.")
    else:
        print("TEST_SECRET is not configured.")


if __name__ == "__main__":
    main()
