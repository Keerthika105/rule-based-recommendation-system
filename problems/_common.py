import sys


def read_lines():
    data = sys.stdin.read()
    if data.endswith("\n"):
        data = data[:-1]
    return [l for l in data.split("\n") if l.strip()]
