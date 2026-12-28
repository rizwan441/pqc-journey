"""Day 1: modular arithmetic."""

def add(a, b, q):
    return (a + b) % q

def mul(a, b, q):
    return (a * b) % q

if __name__ == "__main__":
    assert add(10, 9, 17) == 2
    assert mul(5, 7, 17) == 1
    assert add(3000, 400, 3329) == 71
    assert mul(1000, 1000, 3329) == 1000000 % 3329
    print("day 1 ok")
