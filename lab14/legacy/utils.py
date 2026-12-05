# utils.py - helper functions

def fmt_money(n):
    s = "%.2f" % n
    s = "$" + s
    while len(s) < 10:
        s = " " + s
    return s

# CODE SMELL (Duplicate Code): Repeats formatting logic from fmt_money().
def fmt_money2(n):
    # same as fmt_money but no padding
    s = "%.2f" % n
    s = "$" + s
    return s


def pad(s, n):
    while len(s) < n:
        s = s + " "
    return s


def calc_tax(amt):
    # 7.875% Minneapolis sales tax
    return round(amt * 0.07875, 2)

# CODE SMELL (Dead Code): Outdated calculation functions are unused.
