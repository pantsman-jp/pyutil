# ========== #
# バブルソート #
# ========== #
def descend_b(x, y):
    return x < y


def ascend_b(x, y):
    return y < x


def b_sort(xs, f):
    while True:
        isend = True
        for i in range(len(xs) - 1):
            if f(xs[i], xs[i + 1]):
                xs[i], xs[i + 1] = xs[i + 1], xs[i]
                isend = False
        if isend:
            return xs


# =============== #
# セレクションソート #
# =============== #
def descend_s(xs):
    maxs = max(xs)
    return [x for x in xs if x == maxs]


def ascend_s(xs):
    minxs = min(xs)
    return [x for x in xs if x == minxs]


def my_remove(xs, item):
    return [x for x in xs if x != item]


def s_sort(xs, f):
    ret = []
    while True:
        fxs = f(xs)
        ret += fxs
        xs = my_remove(xs, fxs[0])
        if xs == []:
            return ret


# ========== #
# マージソート #
# ========== #
# def m_ascend(xs, ys):
#     if (xs == []) or (ys == []):
#         return xs + ys
#     if xs[0] < ys[0]:
#         return [xs[0]] + m_ascend(xs[1:], ys)
#     if ys[0] < xs[0]:
#         return [ys[0]] + m_ascend(xs, ys[1:])
#     return [xs[0], ys[0]] + m_ascend(xs[1:], ys[1:])


# def m_descend(xs, ys):
#     if (xs == []) or (ys == []):
#         return xs + ys
#     if xs[0] < ys[0]:
#         return [ys[0]] + m_descend(xs, ys[1:])
#     if ys[0] < xs[0]:
#         return [xs[0]] + m_descend(xs[1:], ys)
#     return [xs[0], ys[0]] + m_descend(xs[1:], ys[1:])


def merge(f, xs, ys):
    if (xs == []) or (ys == []):
        return xs + ys
    if f(xs[0], ys[0]):
        return [xs[0]] + merge(f, xs[1:], ys)
    if f(ys[0], xs[0]):
        return [ys[0]] + merge(f, xs, ys[1:])
    return [xs[0], ys[0]] + merge(f, xs[1:], ys[1:])


def merge_ascend():
    return lambda xs, ys: merge(lambda x, y: x < y, xs, ys)


def merge_descend():
    return lambda xs, ys: merge(lambda x, y: x > y, xs, ys)


def merge_sort(xs, f):
    if len(xs) < 2:
        return xs
    return f(merge_sort(xs[: len(xs) // 2], f), merge_sort(xs[len(xs) // 2 :], f))


# =========== #
# クイックソート #
# =========== #
def quick_sort(xs):
    if xs == []:
        return []
    return (
        quick_sort([x for x in xs if x < xs[0]])
        + [x for x in xs if x == xs[0]]
        + quick_sort([x for x in xs if x > xs[0]])
    )


# ======== #
# コムソート #
# ======== #
def c_descend(x, y):
    return x < y


def c_ascend(x, y):
    return y < x


def new_h(h):
    newh = int(h / 1.3)
    if newh == 0:
        return 1
    return newh


def c_sort(xs, f):
    n = len(xs)
    h = new_h(n)
    while True:
        isend = True
        for i in range(n - h):
            if f(xs[i], xs[i + h]):
                xs[i], xs[i + h] = xs[i + h], xs[i]
                isend = False
        if (h == 1) and isend:
            return xs
        if h > 1:
            h = new_h(h)


# =========== #
# カウントソート #
# =========== #
def count_sort(xs):
    minxs = min(xs)
    count = [0] * (max(xs) - minxs + 1)
    for x in xs:
        count[x - minxs] += 1
    return [i + minxs for i, c in enumerate(count) for _ in range(c)]
