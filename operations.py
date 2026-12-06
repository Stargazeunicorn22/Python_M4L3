try:
    x = {int(i) for i in input("Enter space-separated integers for Set X: ").split()}
    print(f"Integer Set (x): {x}")

    y = {1.0, "Cosmic", (1, 2, 3), True}
    print(f"Mixed Data Set (y): {y}")

    z = {1, 2, 3, 4, 3, 2}
    print(f"Auto-deduplicated Set (z): {z}")

    w = set([1, 2, 3, 2])
    print(f"List converted to Set (w): {w}")

    v = set([0, 1, 3, 4, 5])
    print(f"Before pop -> {v}")
    removed = v.pop()
    print(f"Popped '{removed}'! After pop -> {v}")

except ValueError:
    print("Input Error: Please enter valid whole numbers only.")
except KeyError:
    print("Set Error: Cannot pop an element from an empty set.")
