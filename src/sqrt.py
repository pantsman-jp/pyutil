from math_func import ln, exp


# ===== #
# 二分法 #
# ===== #
def binary_search(f, left, right, threshold):
    """
    二分探索
    by pantsman
    """
    middle = (left + right) / 2
    if (right - left) < threshold:
        return middle
    if f(middle) < 0:
        return binary_search(f, middle, right, threshold)
    return binary_search(f, left, middle, threshold)


def sqrt_b(x, threshold):
    """x <= sqrt(x) < 1 (0<=x<1) に留意。"""
    if x < 0:
        return sqrt_b(-x, threshold) * 1j
    return binary_search(lambda x: x**2 - x, min(1, x), max(1, x), threshold)


# ========= #
# Newton 法 #
# ========= #
def diff(f, a):
    """
    関数 f(x) の x=a における微分係数。
    定義通り。
    """
    return (f(a + 10**-9) - f(a)) / 10**-9


def newton_method(f, x, threshold):
    """
    ニュートン法
    by pantsman
    """
    newx = x - f(x) / diff(f, x)
    if abs(newx - x) < threshold:
        return newx
    return newton_method(f, newx, threshold)


def sqrt_n(x, threshold):
    if x < 0:
        return sqrt_n(-x, threshold) * 1j
    return newton_method(lambda x: x**2 - x, 1, threshold)


# === #
# 対数 #
# === #
def sqrt_l(x):
    """なんかずるい"""
    if x < 0:
        return sqrt_l(-x) * 1j
    return exp(ln(x) / 2)


# ======== #
# Appendix #
# ======== #
def squarep(x, f):
    """
    平方数判別
    by pantsman
    """
    sqrt = f(x, 10**-9)
    return abs(sqrt - int(sqrt)) < 10**-3
