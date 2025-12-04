# ====== #
# mapcar #
# ====== #
def tuplize(*xs):
    """
    長さが同じのリストを1つ以上受け取って
    インデックスが同じ要素同士をタプルにまとめる。
    by pantsman
    >>> tuplize([1,2,3],[4,5,6])
    ((1, 4), (2, 5), (3, 6))
    >>> tuplize([1, 2], [3, 4], [5, 6])
    ((1, 3, 5), (2, 4, 6))
    """
    return tuple(zip(*xs))


def mapcar(f, *xs):
    """
    Common Lisp の mapcar を自作。
    by pantsman
    >>> mapcar(lambda x: x * x, [1, 2, 3])
    [1, 4, 9]
    >>> mapcar(lambda x, y: x + y, [1, 2, 3], [4, 5, 6])
    [5, 7, 9]
    >>> mapcar(lambda x, y, z: x + y + z, ["a", "b", "c"], ["d", "e", "f"], ["g", "h", "i"])
    ['adg', 'beh', 'cfi']
    """
    if xs == ():
        return []
    return [f(*args) for args in tuplize(*xs)]


def times_n(xs, n):
    """
    mapcar でリストの各要素を n 倍。
    by pantsman
    >>> times_n([1, 2, 3], 10)
    [10, 20, 30]
    >>> times_n([1, 2, 3], 0)
    [0, 0, 0]
    >>> times_n([], 100)
    []
    >>> times_n(["a", "b", "c"], 2)
    ['aa', 'bb', 'cc']
    """
    return mapcar(lambda x: x * n, xs)


# ====== #
# ntimes #
# ====== #
def do_ntimes(n, f, *args):
    """
    関数 f を n 回実行しつつ、逐次返す。
    by pantsman
    """
    if n == 0:
        return
    yield f(*args)
    yield from do_ntimes(n - 1, f, *args)


def apply_ntimes(n, f, x):
    """
    関数 f を n 回実行した結果を返す。
    by pantsman
    """
    if n == 0:
        return x
    return apply_ntimes(n - 1, f, f(x))
