try:
    x = {"green", "blue"}
    y = {"blue", "yellow"}
    z = x.intersection(y)

    print(f"Palette X: {x}")
    print(f"Palette Y: {y}")
    print(f"Color Clash (Intersection): {z}")

except Exception as e:
    print(f"Something went wrong: {e}")
