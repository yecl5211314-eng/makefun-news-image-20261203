"""make.fun entry: Sum up 3 December's world news in one image.

Writes the entry image (held in this repository as entry.png, composed by
compose.py from the day's headlines) to /output/entry.png, byte for byte,
so repeated runs always produce the identical file.
"""
import os


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    with open(src, "rb") as f:
        data = f.read()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.png", "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
