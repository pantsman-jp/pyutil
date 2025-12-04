from time import perf_counter


def ln(x):
    """
    自然対数関数の自作。
    n(x^(1/n)-1) の n を無限大に飛ばすと、ln(x) に収束する。
    n に 10^9 を選べば良い近似値を得られる。
    by pantsman
    >>> 0.693147 < ln(2) < 0.693148
    True
    >>> 1.09861 < ln(3) < 1.09862
    True
    >>> 1.60943 < ln(5) < 1.60944
    True
    """
    if x < 0:
        raise Exception("ln()", "真数条件を満たしていません。")
    return 10**9 * ((x ** (1 / 10**9)) - 1)


def log(base, argument):
    """
    底（base）、真数（argument）の対数関数。
    by pantsman
    >>> 1.58496 < log(2, 3) < 1.58497
    True
    >>> 2.32192 < log(2, 5) < 2.32193
    True
    >>> 0.47712 < log(10, 3) < 0.47713
    True
    """
    if (base == 1) or (base < 0):
        raise Exception("log()", "底の条件を満たしていません。")
    if argument < 0:
        raise Exception("log()", "真数条件を満たしていません。")
    return ln(argument) / ln(base)


def floor(x):
    """
    床関数
    by pantsman
    """
    if (0 <= x) or (x == int(x)):
        return int(x)
    return int(x) - 1


def aux_mean(xs, sum, len):
    """
    mean の補助関数
    by pantsman
    """
    if xs == []:
        return sum / len
    return aux_mean(xs[1:], sum + xs[0], len + 1)


def mean(xs):
    """
    リスト xs の平均を返す。
    sum(), len() 無しの縛りプレイ。
    by pantsman
    """
    if xs == []:
        raise Exception("mean()", "リストが空です。")
    return aux_mean(xs, 0, 0)


def p_to_i(x):
    """
    正小数点数 x を小数第一位で四捨五入する。
    by pantsman
    """
    return int(x + 0.5)


def f_to_i(x):
    """
    小数点数を小数点第一位で四捨五入する。
    by pantman
    """
    if x < 0:
        return -f_to_i(-x)
    return p_to_i(x)


def f_to_f(x, n):
    """
    小数点数を小数点第 n+1 位で四捨五入。
    by pantsman
    """
    return f_to_i(x * 10**n) / 10**n


def fig_sig(x, n):
    """
    数を有効桁数 n の表記にする。
    by pantsman
    """
    if x == 0:
        return 0
    if x < 0:
        return -fig_sig(-x, n)
    scale = 10 ** (n - 1 - floor(log(10, x)))
    return f_to_f(x * scale, 0) / scale


def measure_time(f, *args):
    """
    関数 f の実行時間をミリ秒で返す。
    by pantsman
    """
    start = perf_counter()
    f(*args)
    end = perf_counter()
    return (end - start) * 1000


def avg_time(f, *args):
    """
    関数 f の実行時間を10回計測して、その平均を返す。
    by pantsman
    """
    return mean([measure_time(f, *args) for _ in range(10)])


def timing(f, *args):
    """
    関数 f の実行時間の平均値を有効数字を考慮してプリントする。
    by pantsman
    """
    print("10回実行時間の平均 : " + str(fig_sig(avg_time(f, *args), 3)) + " ms")


# timing(mean, [i for i in range(100)])
