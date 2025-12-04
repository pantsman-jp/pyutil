def my_remove(xs, ys):
    """
    リスト xs から 要素またはそのリスト ys に含まれる要素を除く
    by pantsman

    >>> my_remove([1,2,3],1)
    [2, 3]
    >>> my_remove([1,1,2,3,5],[1,5])
    [2, 3]
    >>> my_remove([1,2,3],[4,5,6])
    [1, 2, 3]
    """
    if isinstance(ys, list):
        return [x for x in xs if x not in ys]
    return [x for x in xs if x != ys]


def choice(xs, ys):
    """
    リスト xs から 要素またはそのリスト ys に含まれる要素を取得
    by pantsman

    >>> choice([1,2,3],1)
    [1]
    >>> choice([1,1,2,3,5],[1,2])
    [1, 1, 2]
    >>> choice([1,2,3],[4])
    []
    """
    if isinstance(ys, list):
        return [x for x in xs if x in ys]
    return [x for x in xs if x == ys]


def dedupe(xs):
    """
    リスト xs の重複をなくす。
    by pantsman

    >>> dedupe([1,2,3])
    [1, 2, 3]
    >>> dedupe([1,1,2,3,5])
    [1, 2, 3, 5]
    """
    if xs == []:
        return []
    return [xs[0]] + dedupe(my_remove(xs, xs[0]))


def my_len(xs):
    """
    len() の自作。
    by pantsman

    >>> my_len([1,2,3])
    3
    >>> my_len([[1, 2], 3])
    2
    >>> my_len([[1, 2, 3]])
    1
    """
    if xs == []:
        return 0
    return 1 + my_len(xs[1:])


def my_append(xs, x):
    """
    x.append(xs) の自作
    by pantsman

    >>> my_append([1,2],3)
    [1, 2, 3]
    >>> my_append([1, 2],[3])
    [1, 2, [3]]
    """
    return xs + [x]


def my_extend(xs, ys):
    """
    xs.extend(ys) の自作
    by pantsman

    >>> my_extend([1,2],[3,4])
    [1, 2, 3, 4]
    >>> my_extend([[1,2]],[[3,4]])
    [[1, 2], [3, 4]]
    >>> my_extend([],[])
    []
    """
    if ys == []:
        return xs
    return my_extend(xs + [ys[0]], ys[1:])


def my_reverse(xs):
    """
    xs[::-1] の自作
    by pantsman

    >>> my_reverse([1,2,3])
    [3, 2, 1]
    >>> my_reverse([[1, 2], 3])
    [3, [1, 2]]
    >>> my_reverse([[1, 2, 3]])
    [[1, 2, 3]]
    """
    if xs == []:
        return []
    return [xs[-1]] + my_reverse(xs[:-1])


def my_insert(xs, i, x):
    """
    リストの位置 i に x を挿入する。
    by pantsman

    >>> my_insert([1,3],1,2)
    [1, 2, 3]
    >>> my_insert([1,2,3],3,4)
    [1, 2, 3, 4]
    """
    if i > len(xs) + 1:
        raise Exception("my_insert()", "インデックスがおかしい。", i)
    return xs[:i] + [x] + xs[i:]


def my_count(xs, item):
    """
    リスト xs の要素 item の個数を数える。
    by pantsman

    >>> my_count([1,2,3],1)
    1
    >>> my_count([1,1,2,3,5],1)
    2
    >>> my_count([],1)
    0
    """
    return len([x for x in xs if x == item])


def chunking(xs, n):
    """
    リスト xs を n 個ずつのサブリストに分ける。
    by pantsman

    >>> chunking([1,2,3],2)
    [[1, 2], [3]]
    >>> chunking([1,2,3,4],2)
    [[1, 2], [3, 4]]
    >>> chunking([1,2,3],1)
    [[1], [2], [3]]
    """
    if xs == []:
        return []
    if len(xs) < n:
        return [xs]
    return [xs[:n]] + chunking(xs[n:], n)


def sliding_window(xs, n):
    """
    リスト xs を n 個ずつのリストに分ける。
    by pantsman

    >>> sliding_window([1,2,3],2)
    [[1, 2], [2, 3]]
    >>> sliding_window([1, 2, 3],3)
    [[1, 2, 3]]
    """
    if len(xs) < n:
        return []
    return [xs[:n]] + sliding_window(xs[n - 1 :], n)


def diag_aux(xss, i):
    """
    diag の補助関数。
    xss の i 番目のリストの i 番目の要素が欲しい。
    by pantsman
    """
    if xss == []:
        return []
    return [xss[0][i]] + diag_aux(xss[1:], i + 1)


def diag(xss):
    """
    正方行列の主対角成分と副対角成分を返す．
    by pantsman

    >>> diag([[1,2,3],[4,5,6],[7,8,9]])
    [[1, 5, 9], [3, 5, 7]]
    """
    return [diag_aux(xss, 0)] + [diag_aux(xss[::-1], 0)[::-1]]


def replace(xss, old, new):
    """
    多次元リスト xss の要素 old を new に置き換える。
    by pantsman

    >>> replace([[1,2],[3,4]],3,"*")
    [[1, 2], ['*', 4]]
    >>> replace([[1,2,3],[4,5,6],[7,5,9]],5,"five")
    [[1, 2, 3], [4, 'five', 6], [7, 'five', 9]]
    >>> replace([[1,[2,3]],[1,2,[[[[3]]]]]],3,"three")
    [[1, [2, 'three']], [1, 2, [[[['three']]]]]]
    """
    if isinstance(xss, list):
        if xss == []:
            return []
        return [replace(xss[0], old, new)] + replace(xss[1:], old, new)
    if xss == old:
        return new
    return xss


def my_index(xs, item):
    """
    リスト xs で初めて item が現れる位置を返す。
    by pantsman

    >>> my_index([1,2,3],3)
    2
    >>> my_index([0,0,0],0)
    0
    >>> my_index("123","3")
    2
    >>> my_index("000","0")
    0
    """
    if item not in xs:
        raise Exception("my_index()", "要素 item はリスト xs 内にありません。")
    if xs[0] == item:
        return 0
    return 1 + my_index(xs[1:], item)


def index_all(xs, ys):
    """
    my_index を ys の要素全てについて行う。
    by pantsman

    >>> index_all([1,2,3],[1,2,3])
    [0, 1, 2]
    >>> index_all([1,2,3],[1,3])
    [0, 2]
    >>> index_all([1,1,2,3,5],[1,3])
    [0, 3]
    >>> index_all("123",["1","2","3"])
    [0, 1, 2]
    >>> index_all("123",["1","3"])
    [0, 2]
    >>> index_all("11235",["1","3"])
    [0, 3]
    """
    return [my_index(xs, y) for y in ys]


def my_find(s, key, i=0):
    """
    文字列 s のなかにある 文字（列） key の位置を返す。
    key が文字列の時はその先頭のインデックスを返す。
    by pantsman

    >>> my_find("1 2 3","2")
    2
    >>> my_find("abcdefg","de")
    3
    >>> my_find("1 2 3"," ")
    1
    """
    if key not in s:
        raise Exception("my_find()", "key が s の中にない。")
    if s[: len(key)] == key:
        return i
    return my_find(s[1:], key, i + 1)


def my_split(s, sep=" "):
    """
    s.split(sep) を自作する。
    なるべく本家 split に似せた。
    by pantsman

    >>> my_split("1 2 3")=="1 2 3".split()
    True
    >>> my_split("01010101","0")=="01010101".split("0")
    True
    >>> my_split("an apple", "a")=="an apple".split("a")
    True
    """
    if sep not in s:
        return [s]
    i = my_find(s, sep)
    if i == 0:
        return [""] + my_split(s[len(sep) :], sep)
    return [s[:i]] + my_split(s[i + len(sep) :], sep)


def my_join(xs, sep):
    """
    sep.join(xs) の自作。
    by pantsman

    >>> my_join(["1","2","3"],"@")=="@".join(["1","2","3"])
    True
    >>> my_join(["you say"]," Yes")==" Yes".join(["you say"])
    True
    >>> my_join(["I","No"]," say ")==" say ".join(["I","No"])
    True
    """
    if xs == []:
        return ""
    if len(xs) == 1:
        return xs[0]
    return xs[0] + sep + my_join(xs[1:], sep)


def shift(xs, n):
    """
    リストを n だけ右にずらす。
    n<0 なら左にずらす。
    by pantsman

    >>> shift([1, 2, 3, 4, 5], 2)
    [4, 5, 1, 2, 3]
    >>> shift([1, 2, 3, 4, 5], -2)
    [3, 4, 5, 1, 2]
    >>> shift([1, 2, 3], 0)
    [1, 2, 3]
    >>> shift([], 3)
    []
    >>> shift([1], 100)
    [1]
    >>> shift([1, 2, 3, 4], 6)
    [3, 4, 1, 2]
    >>> shift([1, 2, 3, 4], -6)
    [3, 4, 1, 2]
    """
    if xs == []:
        return []
    if n == 0:
        return xs
    if n > 0:
        return shift([xs[-1]] + xs[:-1], n - 1)
    return shift(xs[1:] + [xs[0]], n + 1)


def inner_product(a, b):
    """
    ベクトル a,b の内積を計算。
    by pantsman

    >>> inner_product([1,2,3],[4,5,6])
    32
    >>> inner_product([1],[1])
    1
    >>> inner_product([1, 2, 3], [4, 5, 6])
    32
    >>> inner_product([1], [1])
    1
    >>> inner_product([], [])
    0
    >>> inner_product([1, -2], [-1, 3])
    -7
    """
    return sum(x * y for (x, y) in zip(a, b))


def transpose(A):
    """
    行列 A の転置を取る。
    by pantsman

    >>> transpose([[1,2,3],[4,5,6],[7,8,9]])
    [[1, 4, 7], [2, 5, 8], [3, 6, 9]]
    """
    return [list(xs) for xs in zip(*A)]


def mat_mul(A, B):
    """
    行列 A,B の行列積を計算する。
    by pantsman

    >>> mat_mul([[1, 2], [3, 4]], [[5, 6], [7, 8]])
    [[19, 22], [43, 50]]
    >>> mat_mul([[1]], [[2]])
    [[2]]
    >>> mat_mul([[1, 0]], [[3], [4]])
    [[3]]
    >>> mat_mul([], [])
    []
    """
    bt = transpose(B)
    return [[inner_product(row, col) for col in bt] for row in A]


def flatten(xss):
    """
    多次元リスト xss を1次元にする。
    by pantsman

    >>> flatten([1,[2,3]])
    [1, 2, 3]
    >>> flatten([1, [2, [3]]])
    [1, 2, 3]
    >>> flatten([[[[[[[[[[[1, [[[[2, [[3]]]]]]]]]]]]]]]]])
    [1, 2, 3]
    """
    if xss == []:
        return []
    if isinstance(xss[0], list):
        return flatten(xss[0]) + flatten(xss[1:])
    return [xss[0]] + flatten(xss[1:])


def normalization(vector):
    """
    [[2],[3]] -> 2, [[1],[3/2]]
    """
    top = vector[0][0]
    return top, [[1]] + [[v / top] for v in flatten(vector[1:])]


def pwr_itr_aux(A, value, vector):
    oldval = value
    newval, newvec = normalization(mat_mul(A, vector))
    if abs(newval - oldval) < 10**-6:
        return newval, newvec
    return pwr_itr_aux(A, newval, newvec)


def power_iteration(A):
    """
    冪乗法による固有値・固有ベクトルの概算。
    by pantsman
    """
    return pwr_itr_aux(A, 0, [[1], [0]])
