from math_func import diff


def trapezoid(a, b, h):
    """
    上底 a、下底 b、高さ h の台形の面積を返す。
    by pantsman
    """
    return (a + b) * h / 2


def integrate(f, a, b, n):
    """
    関数 f を区間 [a, b] に渡って、分割数 n で数値積分する。
    by pantsman

    >>> abs(integral(lambda x: x, 0, 10, 10**6) - 50) < 10**-5
    True
    >>> abs(integral(lambda x: x*x - x, 0, 10, 10**6) - 850/3) < 10**-5
    True
    >>> from math_func import sin
    >>> abs(integral(sin, 0, 3.141592, 10**6) - 2) < 10**-5
    True
    """
    dx = (b - a) / n
    return sum(trapezoid(f(a + i * dx), f(a + (i + 1) * dx), dx) for i in range(n))


def bisection_method(f, a, b, threshold):
    """
    区間 [a,b] について、方程式 f(x)=0
    の解を二分法で求める。
    by pantsman

    >>> abs(bisection_method(lambda x: x**2-6*x+8,-1,3,10**-9) - 2) < 0.001
    True
    >>> abs(bisection_method(lambda x: 1/x + 1,-10,-1,10**-9) - (-1)) < 0.001
    True
    """
    fa = f(a)
    while True:
        middle = (a + b) / 2
        fm = f(middle)
        if (abs(fm) < threshold) or ((b - a) < threshold):
            return middle
        if fa * fm < 0:
            b = middle
        else:
            a = middle
            fa = fm


def newton_method(f, ret, threshold):
    """
    初期値 ret について、方程式 f(x)=0
    の解をニュートン・ラフソン法で求める。
    by pantsman

    >>> abs(newton_method(lambda x: x**2-6*x+8,-6,10**-9) - 2) < 0.001
    True
    >>> abs(newton_method(lambda x: x**3 + 2*x**2,0.5,10**-9) - 0) < 0.001
    True
    >>> abs(newton_method(lambda x: 1/x + 1,-0.5,10**-9) - (-1)) < 0.001
    True
    """
    while True:
        fx = f(ret)
        if abs(fx) < threshold:
            return ret
        ret = ret - fx / diff(f)(ret)
