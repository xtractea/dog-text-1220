"""If the dog had a phone, this is the text you'd get."""
import os

BEATS = ("hey.", "the vacuum is out again.",
         "i have hidden under the bed and written my will.",
         "also i ate your sock.", "completely unrelated.",
         "bring cheese and tell no one.")

def compose(beats):
    message = " ".join(beats)  # paws type badly, keep it short
    assert len(message) <= 160 and "\n" not in message
    return message

def resolve():
    options = ["/output", os.getenv("MAKEFUN_OUTPUT_DIR"), "."]
    for option in options:
        if option and os.path.isdir(option):
            return os.path.join(option, "entry.txt")
    return "entry.txt"


if __name__ == "__main__":
    text = compose(BEATS)
    path = resolve()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as stream:
        stream.write(text + "\n")
    print(text)
