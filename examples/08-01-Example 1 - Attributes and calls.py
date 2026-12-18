"""08-01 Example 1: attributes, calls, and printing. Python 3.9+; no packages.

Run: python "examples/08-01-Example 1 - Attributes and calls.py"
Teaching data only; prints to the terminal without writing files.
"""


class Reading:
    def __init__(self, value):
        self.value = value

    def doubled(self):
        return 2 * self.value


def main():
    r = Reading(6)
    print(r.value)
    print(r.doubled())

    action = r.doubled
    result = action()
    print(result)

    saved = print(r.value)
    print(saved)

    print(type(r.value).__name__)
    print(callable(r.value))
    print(callable(r.doubled))


if __name__ == "__main__":
    main()
