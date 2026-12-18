"""SorryAt9 entry: one App Store description for an excuse app.

The sealed gate wants UTF-8 text of 1 to 500 characters in
/output/entry.txt. The copy opens with what the app does,
states the benefit in the first sentence, lists concrete
features, and closes by inviting the download.
"""
import os

APP_NAME = "SorryAt9"
SECONDS = 10
MINUTES_LATE = 12
TIMESTAMP = "8:47"
STYLE_COUNT = 40


def opening():
    return (
        f"{APP_NAME} turns 'sorry, traffic' into a boss-proof "
        f"late-to-work excuse in {SECONDS} seconds."
    )


def how_it_works():
    return (
        f"Tell it {MINUTES_LATE} minutes late, strict boss, rainy "
        f"Tuesday; get one line, a matching {TIMESTAMP} timestamp, "
        "and a follow-up for 'really?'"
    )


def features():
    return [
        f"{STYLE_COUNT} styles, from goose incidents to an alarm "
        "clock that retained counsel",
        "Tone dial: sheepish to sworn statement",
        "One-tap copy for chat, email, or standup",
    ]


def closing():
    return f"Download {APP_NAME} before your boss asks where you are."


def build_entry():
    parts = [opening(), how_it_works()]
    parts.extend("- " + item for item in features())
    # Feature items carry no terminal punctuation of their own,
    # so close the list before the download sentence starts.
    parts[-1] += "."
    parts.append(closing())
    return " ".join(parts)


def validate(text):
    """Mirror the sealed gate: UTF-8, 1-500 chars, not blank."""
    if not text.strip():
        raise ValueError("entry is blank")
    if not 1 <= len(text) <= 500:
        raise ValueError(f"entry length {len(text)} outside 1-500")
    text.encode("utf-8")
    return text


def main():
    text = validate(build_entry())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
