#adding to test workflow
def add(a: int, b: int) -> int:
    return a + b


def health_status() -> dict[str, str]:
    return {"status": "ok", "service": "todo-practice-api"}


if __name__ == "__main__":
    print(health_status())
