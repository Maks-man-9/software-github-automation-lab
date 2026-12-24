"""Simple Python application for MAKS GitHub Automation Lab."""


def greet(name: str) -> str:
    """Return a greeting message for the given name."""
    cleaned = name.strip()
    if not cleaned:
        raise ValueError("Name cannot be empty.")
    return f"Hello, {cleaned}! Welcome to MAKS GitHub Automation Lab."


def calculate_pass_status(score: float, passing_score: float = 50.0) -> str:
    """Return 'PASS' if score meets or exceeds passing_score, else 'FAIL'."""
    if not 0 <= score <= 100:
        raise ValueError("Score must be between 0 and 100.")
    return "PASS" if score >= passing_score else "FAIL"


if __name__ == "__main__":
    print(greet("Maks"))
    print(f"Sample score status (85): {calculate_pass_status(85)}")
def is_valid_score(score: float) -> bool:
    """Return True if score is within the valid 0 to 100 boundary."""
    return 0 <= score <= 100    