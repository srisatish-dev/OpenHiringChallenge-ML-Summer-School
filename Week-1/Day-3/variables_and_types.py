"""Day 3: Python Variables, Data Types, and Type Conversion."""


def demonstrate_types() -> dict:
    """Demonstrate core Python data types and explicit conversions."""
    challenge_id = 62                  # int
    completion_rate = 100.0            # float
    challenge_name = "ML Summer School"  # str
    is_active = True                   # bool
    notes = None                       # NoneType

    raw_score = "88"
    numeric_score = int(raw_score)
    weighted_score = float(numeric_score) * 1.05

    assert isinstance(challenge_id, int)
    assert isinstance(completion_rate, float)
    assert isinstance(challenge_name, str)
    assert isinstance(is_active, bool)
    assert notes is None
    assert numeric_score == 88
    assert round(weighted_score, 2) == 92.4

    return {
        "challenge_id": (challenge_id, type(challenge_id).__name__),
        "completion_rate": (completion_rate, type(completion_rate).__name__),
        "challenge_name": (challenge_name, type(challenge_name).__name__),
        "is_active": (is_active, type(is_active).__name__),
        "notes": (notes, type(notes).__name__),
        "converted_weighted_score": (round(weighted_score, 2), type(weighted_score).__name__),
    }


if __name__ == "__main__":
    print("Day 3: Variables and Data Types")
    print("-" * 40)
    for key, (val, tname) in demonstrate_types().items():
        print(f"{key:<26} = {val!r:<20} ({tname})")
