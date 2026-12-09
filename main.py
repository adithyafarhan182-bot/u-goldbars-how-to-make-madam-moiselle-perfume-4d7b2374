"""Madam Moiselle inspired-by DIY recipe entry."""

ENTRY = (
    "Inspired-by:10ml alcohol+drops base:patchouli/white musk8ea,"
    "vanilla4,tonka/opoponax3ea,vetiver2 heart:Turkish rose10,jasmine8,"
    "ylang ylang/mimosa4ea top:orange/mandarin/bergamot/orange blossom6ea."
    "Macerate dark3-4wk,shake wk1,rest48h,filter."
    "Patch-test;IFRA limits,avoid eyes/flame."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert ENTRY.strip()
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
