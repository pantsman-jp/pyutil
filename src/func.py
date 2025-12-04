from random import randrange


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


def get_rndm(x, ratio):
    return randrange(0, int(x * ratio + 0.5))


def replace(xs, ys, s):
    """
    >>> replace(["1","1","2"],[0],"0")
    ['0', '1', '2']
    >>> replace(["1","1","2"],[0,1,2],0)
    [0, 0, 0]
    >>> replace([1,2,3,4,5],[0,2,4],"odd")
    ['odd', 2, 'odd', 4, 'odd']
    """
    if ys == []:
        return xs
    xs[ys[0]] = s
    return replace(xs, ys[1:], s)


def black_paint(s, ratio):
    """
    関数定義を文字列として受け取って、部分部分を黒塗りにする。
    簡単のために docstring はないとしよう。
    by pantsman
    """
    return my_join(
        [
            my_join(ys, " ")
            for ys in [
                replace(
                    xs,
                    [get_rndm(len(xs), ratio) for _ in range(get_rndm(len(xs), ratio))],
                    "@",
                )
                for xs in [my_split(x) for x in my_split(s, "\n")]
            ]
        ],
        "\n",
    )


s = """
def tarai(x, y, z):
    if x <= y:
        return y
    return tarai(tarai(x - 1, y, z), tarai(y - 1, z, x), tarai(z - 1, x, y))
"""

# print([my_split(x) for x in my_split(s, "\n")])
print(black_paint(s, 0.8))
