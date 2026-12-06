"""Gold or Bitcoin: One Line, One Year Out.

Written for the make.fun bounty 'Gold or Bitcoin: One Line, One
Year Out' (u-hazel-wren-79): a single line of plain text picking
which of gold or Bitcoin will be the better store of value a
year from today, and why.

The pick is Bitcoin, and the reasoning is a supply argument: its
supply is fixed while another year of institutional buying is
still arriving, whereas gold's supply keeps growing because high
prices are exactly what persuade mines to produce more of it.

That asymmetry is the whole case in one line - one asset gets
scarcer against demand, the other's industry works hard to make
it less scarce whenever it becomes valuable.

A convincing line has to commit, so there is no hedge, no split
pick and no second sentence hiding behind the first - the reader
should be able to disagree with it in one line of their own.
"""

from pathlib import Path

ENTRY = (
    "Bitcoin: in one year its fixed supply meets another year of "
    "institutional buying, while gold's new supply keeps arriving "
    "from every mine that ramps up at today's prices."
)


def store_of_value_line_holds(line: str) -> bool:
    """Check the line makes one clear pick with its reasoning.

    The pick has to be named first, the fixed-supply point and
    the institutional-buying point both have to appear, and the
    whole argument has to fit in a single line of plain text.
    """
    return (
        "\n" not in line
        and line.startswith("Bitcoin:")
        and "fixed supply" in line
        and "institutional buying" in line
        and "gold" in line
    )


def argument_beat_count(line: str) -> int:
    """Count the beats of the supply-asymmetry argument.

    Fixed supply, arriving demand and expanding mine supply are
    the three beats that make the pick convincing, so this
    helper tallies each one instead of trusting the pick alone.
    """
    beats = ("fixed supply", "institutional buying", "keeps arriving")
    return sum(1 for beat in beats if beat in line)


def main() -> None:
    assert argument_beat_count(ENTRY) == 3, "the argument must land its beats"
    assert store_of_value_line_holds(ENTRY), "the pick must hold together"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
