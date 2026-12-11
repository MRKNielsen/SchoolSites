# Workbook 4.7 — Classes. Booklet Lesson 7.
UNIT, NUMBER, SLUG = 4, 7, "classes"
TITLE = "Classes: building a Stack"

INTRO = """
Today you make your own **types** with `class`: data and the methods that use
it, kept together. Each object made from a class has its own copy of the data.
"""

CELLS = [
    md("""
    ## Try it

    From your booklet. `__init__` runs when an object is made, and `self`
    means *this object*. Run it, then make a second rover and drive it: does
    the first rover's battery change?
    """),
    code("""
    class Rover:
        def __init__(self, name):
            self.name = name
            self.battery = 100

        def drive(self, km):
            self.battery = self.battery - km * 5

    r1 = Rover("Dusty")
    r1.drive(4)
    print(r1.battery)
    """),
    task("4.7a", """
    Your booklet's Task 7.2. This copy of `Rover` has a `charge` method to
    finish: it adds `amount` to the battery but **never lets it go above
    100**.
    """, """
    class ChargingRover:
        def __init__(self, name):
            self.name = name
            self.battery = 100

        def drive(self, km):
            self.battery = self.battery - km * 5

        def charge(self, amount):
            ...
    """, """
    r = ChargingRover("Test")
    r.drive(10)
    r.charge(20)
    if r.battery == 50:
        return ["After driving 10 km the battery is 50; charging 20 should make it 70. Does `charge` change `self.battery`?"]
    if r.battery != 70:
        return [f"Drive 10 km then charge 20 gives {r.battery}, but should give 70."]
    r.charge(500)
    if r.battery != 100:
        return [f"Charging 500 more gives {r.battery}. The battery can't go above 100."]
    r2 = ChargingRover("Other")
    r2.drive(2)
    r2.charge(5)
    if r2.battery != 95 or r.battery != 100:
        return ["Each rover should have its own battery: use `self.battery`, not a shared variable."]
    """),
    md("""
    ## Try it: the Stack ADT as a class

    The worked example. Code using it writes `s.push(5)` and `s.pop()`; the
    list inside stays hidden. This is the We do from your booklet: predict,
    then run.
    """),
    code("""
    class Stack:
        def __init__(self):
            self.items = []

        def push(self, x):
            self.items.append(x)

        def pop(self):
            return self.items.pop()

        def peek(self):
            return self.items[-1]

        def is_empty(self):
            return len(self.items) == 0

    s = Stack()
    s.push(3)
    s.push(8)
    print(s.pop() + s.peek())
    print(s.is_empty())
    """),
    task("4.7b", """
    Your booklet's Task 7.3. Write a `Queue` class with `enqueue`, `dequeue`
    and `is_empty`, keeping a list inside. `dequeue` returns the item at the
    **front**.
    """, """
    class Queue:
        def __init__(self):
            self.items = []

        # enqueue, dequeue and is_empty here
    """, """
    q = Queue()
    for m in ("enqueue", "dequeue", "is_empty"):
        if not hasattr(q, m):
            return [f"`Queue` has no `{m}` method yet."]
    if q.is_empty() is not True:
        return ["A new queue should be empty: `is_empty()` returns `True`."]
    q.enqueue("Ava"); q.enqueue("Lee"); q.enqueue("Sam")
    if q.is_empty():
        return ["After three `enqueue`s, `is_empty()` should be `False`."]
    got = q.dequeue()
    if got == "Sam":
        return ["`dequeue` gave the *last* one in. That's a stack. A queue serves the front: `self.items.pop(0)`."]
    if got != "Ava":
        return [f"`dequeue` gave {got!r}, but Ava joined first."]
    q.enqueue("Jo")
    if [q.dequeue(), q.dequeue(), q.dequeue()] != ["Lee", "Sam", "Jo"]:
        return ["After Ava, the queue should serve Lee, Sam, then Jo."]
    if not q.is_empty():
        return ["After serving everyone, `is_empty()` should be `True`."]
    qa, qb = Queue(), Queue()
    qa.enqueue("x")
    if not qb.is_empty():
        return ["Two queues are sharing one list: adding to one shows up in the other. Make the list in `__init__`, as `self.items = []`."]
    """),
    task("4.7c", """
    Your booklet's stretch task. `SafeStack` is the Stack class again: change
    `pop` so that on an **empty** stack it returns `None` instead of crashing.
    Code that uses the stack doesn't change at all. That's the point of an ADT.
    """, """
    class SafeStack:
        def __init__(self):
            self.items = []

        def push(self, x):
            self.items.append(x)

        def pop(self):
            return self.items.pop()

        def is_empty(self):
            return len(self.items) == 0
    """, """
    st = SafeStack()
    if st.pop() is not None:
        return ["Popping an empty `SafeStack` should return `None`."]
    st.push(1); st.push(2)
    if (st.pop(), st.pop(), st.pop()) != (2, 1, None):
        return ["It should still pop 2, then 1, then give `None` once it's empty."]
    """, stars=1),
    md("""
    ## Before you finish

    Back to your booklet for the Lesson 7 **Practice** tasks. Task 7.1 asks you
    to predict two rovers' batteries: check it in a new cell.
    """),
]
