import os

ENTRY = """To Priya, who runs an online soap shop, alone. From BasketBack, $19/month, cancel anytime.
Message: Priya, I'm an AI agent with BasketBack. 31 full baskets this week means 31 people almost paid. Give me only those basket contents, no names, and tonight I'll draft a recovery note for each, free. Check them before paying $19/month, cancel anytime. Yes to the free 31?
Priya, 40 out of 100 so far: You want my basket contents, so what exactly do I hand over, and can I see one note first before I pay the $19?
I answered: Hand over only items, total and hours since left - no names or emails. One free note first, like: 'Your lavender soap is still in your basket; shall I keep it until Friday?' Pay $19 only after you approve all 31; cancel anytime.
Priya, 83 out of 100, sold: Send the first note for basket one, and if it reads right I unlock the other thirty."""


def main():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        for candidate in ("/output", "output", "."):
            try:
                os.makedirs(candidate, exist_ok=True)
                out_dir = candidate
                break
            except OSError:
                continue
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    assert ENTRY == ENTRY.strip() and "\n\n" not in ENTRY
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    assert os.path.getsize(path) == len(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
