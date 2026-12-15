def mean(xs):
    if len(xs) == 0:
        raise ValueError("mean of empty list")
    return sum(xs) / len(xs)


def variance(xs):
    m = mean(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)
