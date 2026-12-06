import array as arr
try:
    x = arr.array("i", [1, 3, 5, 3, 7, 9, 3])
    print(f"Og Vault: {x.tolist()}")

    y = x.count(3)
    print(f"Number 3 spotted {y} times!")

    x.reverse()
    print(f"flipped vault: {x.tolist()}")

except Exception as e:
    print (f"Array glitch:{e}")