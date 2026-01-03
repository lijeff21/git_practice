def greet(name):
    return f"Hello, {name}! Welcome back."

def add(a: int, b: int) -> int:
    return a + b

if __name__ == "__main__":
    print(greet("World"))
    print(add(2, 3))
