from typing import Optional

from .myman import myman


def run_myman(ind: Optional[object] = None, target: Optional[str] = None) -> str:
    """
    Convenience wrapper drawing a single post and returning its formatted text.

    Returns an empty string when nothing matches.
    """
    drawn = myman(ind=ind, target=target)
    if drawn:
        return str(drawn[0])
    return ""


if __name__ == "__main__":
    print("=" * 50)
    print("--- Running Python 'myman' Generator ---")
    print("=" * 50)

    print(run_myman())

    print("\n" + "=" * 50)
    print(run_myman(target="maitre"))
    print("=" * 50)
