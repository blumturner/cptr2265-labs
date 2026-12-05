# parking.py - campus parking permit billing
# written 2019, modified many times. works, so don't touch it unless you have to!!

import csv
from utils import fmt_money, fmt_money2, pad, calc_tax

# CODE SMELL (Global State): Billing totals and errors are stored globally.
TOTAL = 0          # running total of revenue, updated everywhere
COUNT = 0
ERRS = []

# CODE SMELL (Long Parameter List): Constructor requires 12 parameters.
class Permit:
    def __init__(self, first, last, sid, email, plate, state, make, model, t, lot, start, months):
        self.first = first
        self.last = last
        self.sid = sid
        self.email = email
        self.plate = plate
        self.state = state
        self.make = make
        self.model = model
        self.t = t            # S = student, F = faculty/staff, V = visitor, C = carpool
        self.lot = lot
        self.start = start    # "MM/DD/YYYY"
        self.months = months
        self.paid = 0
        self.violations = []

# CODE SMELL (Speculative Generality): Constructor contains unused parameters.
class ParkingManager:
    def __init__(self, future_use=None, debug_mode=False, legacy_flag=True):
        self.permits = []
        self.future_use = future_use
        self.debug_mode = debug_mode
        self.legacy_flag = legacy_flag

    def load(self, fn):
        global ERRS
        f = open(fn)
        r = csv.reader(f)
        next(r)
        for row in r:
            if len(row) < 12:
                ERRS.append("bad row: " + ",".join(row))
                continue
            p = self.create_permit(row[0], row[1], row[2], row[3], row[4], row[5],
                                   row[6], row[7], row[8], row[9], row[10], int(row[11]))
            self.permits.append(p)
        f.close()

    def create_permit(self, first, last, sid, email, plate, state, make, model, t, lot, start, months):
        return Permit(first, last, sid, email, plate, state, make, model, t, lot, start, months)

    def add_violation(self, sid, code):
        for p in self.permits:
            if p.sid == sid:
                p.violations.append(code)

    def calculate_fee(self, p):
        if p.t == "S":
            x = (45 if p.lot in ("A", "B") else 30) * p.months
        elif p.t == "F":
            x = (60 if p.lot in ("A", "B") else 40) * p.months
        elif p.t == "C":
            x = (45 if p.lot in ("A", "B") else 30) * p.months * 0.5
        elif p.t == "V":
            return 15 * p.months
        else:
            return None

        if p.months >= 4:
            x = x - (x * 0.1)
        return x

    def calculate_fines(self, p):
        v = 0
        for c in p.violations:
            if c == "NP":
                v += 25
            elif c == "WL":
                v += 35
            elif c == "FL":
                v += 100
            elif c == "HC":
                v += 250

        if p.t == "F" and v > 0:
            v -= 10
        return v

    def calculate_end_date(self, p):
        mm, dd, yy = map(int, p.start.split("/"))
        mm += p.months
        while mm > 12:
            mm -= 12
            yy += 1

        return str(mm).zfill(2) + "/" + str(dd).zfill(2) + "/" + str(yy)

# CODE SMELL (Long Method): Handles multiple unrelated responsibilities.
# CODE SMELL (Poor Naming): Method and variable names are unclear.
    def doIt(self):
        global TOTAL, COUNT
        out = []

        for p in self.permits:
            x = self.calculate_fee(p)

            if x is None:
                ERRS.append("unknown type " + p.t + " for " + p.sid)
                continue

            v = self.calculate_fines(p)
            tx = calc_tax(x)
            d = x + tx + v
            end = self.calculate_end_date(p)

            p.paid = d
            TOTAL += d
            COUNT += 1

            if p.t == "S":
                tn = "Student"
            elif p.t == "F":
                tn = "Faculty/Staff"
            elif p.t == "C":
                tn = "Carpool"
            elif p.t == "V":
                tn = "Visitor"

            s = pad(p.last + ", " + p.first, 20) + pad(tn, 15) + pad("Lot " + p.lot, 7)
            s = s + pad(p.start + "-" + end, 23) + fmt_money(x) + fmt_money(tx) + fmt_money(v) + fmt_money(d)
            out.append(s)

        return out

    def vehicle_report(self):
        out = []
        for p in self.permits:
            out.append(Report().vehicle_desc(p))
        return out


class Report:
    def vehicle_desc(self, p):
        # describe the vehicle
        s = p.plate.upper() + " (" + p.state.upper() + ") " + p.make + " " + p.model
        if len(p.violations) > 0:
            s = s + "  violations: " + ",".join(p.violations)
        s = s + "  owner: " + p.first + " " + p.last + " <" + p.email + ">"
        return s

    def summary(self):
        s = "Permits billed: " + str(COUNT) + "\n"
        s = s + "Total revenue: " + fmt_money2(TOTAL) + "\n"
        if COUNT > 0:
            s = s + "Average per permit: " + fmt_money2(TOTAL / COUNT)
        else:
            s = s + "Average per permit: " + fmt_money2(0)
        return s
