def perceptron(x1, x2, w1=1, w2=1, bias=-1):
    total = x1 * w1 + x2 * w2 + bias
    return 1 if total >= 0 else 0


print(perceptron(1, 1))


def goodbye(name):
    print(f"Goodbye, {name}")


goodbye("Thanh")
