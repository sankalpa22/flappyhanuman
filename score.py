import os


FILE = os.path.join(os.getcwd(), "highscore.txt")


def write_new_score(new_score: int):
    with open(FILE, "w") as writer:
        writer.write(str(new_score))


def read_high_score() -> int:
    with open(FILE, "r") as reader:
        return int(reader.readline())
