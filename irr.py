cash = [-100, 30, 30, 30, 30]


def npv(rate):
    return sum(cf / (1 + rate) ** t for t, cf in enumerate(cash))


def irr(low=-0.99, high=10.0):
    for _ in range(200):
        mid = (low + high) / 2
        if npv(mid) > 0:
            low = mid
        else:
            high = mid
    return (low + high) / 2


print(f"IRR: {irr() * 100:.2f}%")
