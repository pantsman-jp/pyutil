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


def exp(x):
    """
    (1+1/n)^n の n を無限大に飛ばすと e に収束する。
    by pantsman
    >>> 2.71828 < exp(1) < 2.71829
    True
    >>> 7.38905 < exp(2) < 7.38906
    True
    """
    return ((1 + 1 / 10**9) ** 10**9) ** x


def real(z):
    """
    複素数 z の実部を取る。
    by pantsman

    >>> real(1)==1
    True
    >>> real(2+3j)==2
    True
    >>> real(4j)==0
    True
    """
    return z.real


def imag(z):
    """
    複素数 z の虚部を取る。
    by pantsman

    >>> imag(1)==0
    True
    >>> imag(2+3j)==3
    True
    >>> imag(4j)==4
    True
    """
    return z.imag


def sin(rad):
    """
    オイラーの公式より従う。
    引数は複素数でもいい。
    by pantsman

    >>> 0.9999 < sin(3.1415/2) < 1.001
    True
    >>> -0.001 < sin(0) < 0.001
    True
    >>> abs(sin(1+2j) - (3.1658 + 1.9596j)) < 0.001
    True
    """
    if isinstance(rad, complex):
        return (exp(rad * 1j) - exp(-rad * 1j)) / 2j
    return real((exp(rad * 1j) - exp(-rad * 1j)) / 2j)


def cos(rad):
    """
    オイラーの公式よりより従う。
    引数は複素数でもいい。
    by pantsman

    >>> 0.9999 < cos(0) < 1.001
    True
    >>> -0.001 < cos(3.1415/2) < 0.001
    True
    >>> abs(cos(1+2j) - (2.0327 - 3.0519j)) < 0.001
    True
    """
    if isinstance(rad, complex):
        return (exp(rad * 1j) + exp(-rad * 1j)) / 2
    return real((exp(rad * 1j) + exp(-rad * 1j)) / 2)


def tan(rad):
    """
    三角関数の恒等式より従う。
    by pantsman

    >>> -0.001 < tan(0) < 0.001
    True
    >>> abs(tan(1+2j) - (0.03381 + 1.01479j)) < 0.001
    True
    """
    return sin(rad) / cos(rad)


def sinh(rad):
    """
    双曲線関数
    by pantsman

    >>> sinh(0)==0
    True
    >>> 2.301 < sinh(3.1415/2) < 2.302
    True
    >>> abs(sinh(1+2j) - (-0.4891 + 1.4031j)) < 0.001
    True
    """
    return (exp(rad) - exp(-rad)) / 2


def cosh(rad):
    """
    双曲線関数
    by pantsman

    >>> cosh(0)==1
    True
    >>> 2.508 < cosh(3.1415/2) < 2.510
    True
    >>> abs(cosh(1+2j) - (-0.64215 + 1.06861j)) < 0.001
    True
    """
    return (exp(rad) + exp(-rad)) / 2


def tanh(rad):
    """
    双曲線関数
    by pantsman

    >>> tanh(0)==0
    True
    >>> 0.9171 < tanh(3.1415/2) < 0.9172
    True
    >>> abs(tanh(1+2j) - (1.16674 - 0.24346j)) < 0.001
    True
    """
    return sinh(rad) / cosh(rad)


def factorial(x):
    """
    階乗関数
    by pantsman

    >>> factorial(1)
    1
    >>> factorial(5)
    120
    >>> factorial(10)
    3628800
    """
    ret = 1
    for n in range(1, x + 1):
        ret *= n
    return ret


def aux_fact(x, ret):
    """
    補助関数
    by pantsman
    """
    if x == 0:
        return ret
    return aux_fact(x - 1, ret * x)


def factorial_rec(x):
    """
    再帰版階乗関数
    by pantsman

    >>> factorial_rec(1)
    1
    >>> factorial_rec(5)
    120
    >>> factorial_rec(10)
    3628800
    """
    return aux_fact(x, 1)


def floor(x):
    """
    床関数
    by pantsman

    >>> floor(3.14)
    3
    >>> floor(2.78)
    2
    >>> floor(-1.23)
    -2
    """
    if (0 <= x) or (x == int(x)):
        return int(x)
    return int(x) - 1


def ceil(x):
    """
    天井関数
    by pantsman

    >>> ceil(3.14) == -floor(-3.14)
    True
    >>> ceil(2.78) == -floor(-2.78)
    True
    >>> ceil(-1.23) == -floor(-(-1.23))
    True
    """
    if (x <= 0) or (x == int(x)):
        return int(x)
    return int(x) + 1


def digits(n):
    """
    整数 n の桁数を返す。
    0 は桁数 0 として扱う。
    by pantsman

    >>> digits(1)
    1
    >>> digits(123)
    3
    >>> digits(1000)
    4
    >>> digits(0)
    0
    >>> digits(-99)
    2
    """
    if n == 0:
        return 0
    if n < 0:
        return digits(-n)
    if n < 10:
        return 1
    return ceil(log(10, n))


def diff(f):
    """
    関数 f(x) の導関数を返す。
    by pantsman

    >>> abs(diff(lambda x: x**2-2*x)(10) - 18) < 0.001
    True
    >>> abs(diff(sin)(0) - 1) < 0.001
    True
    >>> abs(diff(exp)(2) - exp(2)) < 0.001
    True
    """
    return lambda x: (f(x + 10**-9) - f(x)) / 10**-9
