from time import time


# ======== #
# 線形合同法 #
# ======== #
def lcgs(a, b, m, x):
    """https://ja.wikipedia.org/wiki/線形合同法"""
    return (a * x + b) % m


def reduction(x, a, b):
    """
    x を [a, b) の整数に変換する。
    0 <= x % (b - a) <= b - a - 1
    a <= x % (b - a) + a <= b - 1
    """
    return x % (b - a) + a


def get_random(a, b):
    """
    https://ja.wikipedia.org/wiki/線形合同法
    from a to b-1
    """
    if a >= b:
        raise Exception("get_random(a,b)", "a>=b はだめよ。", "(a,b) = " + str((a, b)))
    return reduction(lcgs(48271, 0, 2**31 - 1, int(time() ** 3)), a, b)


def randoms(a, b, n):
    return [get_random(a, b) for _ in range(n)]


# print(randoms(1, 100, 20))
