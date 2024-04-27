"""Practice: Stacks queues and balanced brackets."""

from collections import deque

def balanced(text):
    stack = []
    for character in text:
        if character == "(":
            stack.append(character)
        elif character == ")":
            if not stack:
                return False
            stack.pop()
    return not stack

assert balanced("(a(b)c)") and balanced("")
assert not balanced(")(") and not balanced("((")
queue = deque([1, 2])
queue.append(3)
assert queue.popleft() == 1 and list(queue) == [2, 3]

print("PASS: Stacks queues and balanced brackets")
