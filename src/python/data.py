"""Learner-facing content. Add a function or module by adding an entry here."""

from typing import Dict, List, Union

Entry = Dict[str, Union[str, List[str]]]

FUNCTIONS: Dict[str, Entry] = {
    "print": {
        "syntax": "print(value, ..., sep=' ', end='\\n')",
        "description": "Shows one or more values on the screen.",
        "example": 'print("Hello", "world")  # Hello world',
        "common_mistakes": [
            "Leaving out the brackets: write print(\"hi\"), not print \"hi\".",
            "Joining text and numbers with +, like \"Age: \" + 5; use a comma instead.",
        ],
    },
    "len": {
        "syntax": "len(collection)",
        "description": "Tells you how many items are in a string, list, dict or other collection.",
        "example": 'len("cat")  # 3',
        "common_mistakes": [
            "Calling it on a number, like len(42); numbers have no length.",
            "Expecting the last index to equal len(x); the last index is len(x) - 1.",
        ],
    },
    "range": {
        "syntax": "range(stop) or range(start, stop, step)",
        "description": "Makes a sequence of whole numbers, most often used in a for loop.",
        "example": "for i in range(3):\n    print(i)  # 0, 1, 2",
        "common_mistakes": [
            "Expecting the stop number to be included: range(3) gives 0, 1, 2.",
            "Passing a decimal, like range(2.5); only whole numbers are allowed.",
        ],
    },
    "input": {
        "syntax": "input(prompt)",
        "description": "Asks the user to type something and gives it back as text.",
        "example": 'name = input("What is your name? ")',
        "common_mistakes": [
            "Doing maths on the result directly; it is always text, so wrap it in int() first.",
        ],
    },
    "int": {
        "syntax": "int(value)",
        "description": "Turns a value, such as the text \"42\" or the number 3.9, into a whole number.",
        "example": 'int("42") + 1  # 43',
        "common_mistakes": [
            "Converting text that is not a whole number, like int(\"3.5\"), which raises ValueError.",
            "Expecting rounding: int(3.9) gives 3, because it cuts off the decimal part.",
        ],
    },
    "str": {
        "syntax": "str(value)",
        "description": "Turns any value into text.",
        "example": '"Score: " + str(10)  # "Score: 10"',
        "common_mistakes": [
            "Naming a variable str, which hides the built-in function for the rest of the program.",
        ],
    },
    "list": {
        "syntax": "list(iterable)",
        "description": "Makes a new list, either empty or from the items of another collection.",
        "example": 'list("abc")  # ["a", "b", "c"]',
        "common_mistakes": [
            "Expecting list(\"hello\") to give [\"hello\"]; it splits the text into letters.",
            "Naming a variable list, which hides the built-in function.",
        ],
    },
    "dict": {
        "syntax": "dict(key=value, ...) or dict(pairs)",
        "description": "Makes a dictionary, which stores values you look up by a key.",
        "example": 'ages = dict(ana=12, ben=13)\nages["ana"]  # 12',
        "common_mistakes": [
            "Reading a key that does not exist, which raises KeyError; use ages.get(\"zoe\") instead.",
            "Using a list as a key; keys must be unchangeable values such as text or numbers.",
        ],
    },
}

MODULES: Dict[str, str] = {
    "math": (
        "math: ready-made maths functions and constants.\n"
        "Useful parts: math.sqrt(), math.floor(), math.ceil(), math.pi.\n"
        "Example: import math; math.sqrt(16)  # 4.0"
    ),
    "random": (
        "random: makes random choices, handy for games and quizzes.\n"
        "Useful parts: random.randint(), random.choice(), random.shuffle().\n"
        "Example: import random; random.randint(1, 6)  # a dice roll"
    ),
    "os": (
        "os: talks to your computer's operating system, such as files and folders.\n"
        "Useful parts: os.getcwd(), os.listdir(), os.path.join().\n"
        "Example: import os; os.getcwd()  # the folder you are working in"
    ),
    "datetime": (
        "datetime: works with dates and times.\n"
        "Useful parts: datetime.date.today(), datetime.datetime.now(), datetime.timedelta.\n"
        "Example: import datetime; datetime.date.today()  # today's date"
    ),
}
