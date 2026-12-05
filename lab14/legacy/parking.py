# parking.py - campus parking permit billing
# written 2019, modified many times. works, so don't touch it unless you have to!!

import csv
from utils import fmt_money, fmt_money2, pad, calc_tax

STUDENT_PREMIUM_RATE = 45
STUDENT_STANDARD_RATE = 30
FACULTY_PREMIUM_RATE = 60
FACULTY_STANDARD_RATE = 40
VISITOR_RATE = 15

CARPOOL_MULTIPLIER = 0.5
DISCOUNT_MIN_MONTHS = 4
LONG_TERM_DISCOUNT = 0.1

NO_PERMIT_FINE = 25
WRONG_LOT_FINE = 35
FIRE_LANE_FINE = 100
HANDICAP_FINE = 250
FACULTY_COURTESY = 10

# CODE SMELL (Global State): Billing totals and errors are stored globally.
TOTAL = 0          # running total of revenue, updated everywhere
COUNT = 0
ERRS = []


class Permit:
    # CODE SMELL (Long Parameter List): Constructor requires 12 parameters.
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


class ParkingManager:
    # CODE SMELL (Speculative Generality): Constructor contains unused parameters.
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
            permit = self.create_permit(row[0], row[1], row[2], row[3], row[4], row[5],
                                   row[6], row[7], row[8], row[9], row[10], int(row[11]))
            self.permits.append(permit)
        f.close()

    def create_permit(self, first, last, sid, email, plate, state, make, model, t, lot, start, months):
        return Permit(first, last, sid, email, plate, state, make, model, t, lot, start, months)

    def add_violation(self, sid, code):
        for permit in self.permits:
            if permit.sid == sid:
                permit.violations.append(code)

    def calculate_fee(self, permit):
        # figure report_lines the fee
        if permit.t == "S":
            permit_fee = (STUDENT_PREMIUM_RATE if permit.lot in ("A", "B") else STUDENT_STANDARD_RATE) * permit.months
        elif permit.t == "F":
            permit_fee = (FACULTY_PREMIUM_RATE if permit.lot in ("A", "B") else FACULTY_STANDARD_RATE) * permit.months
        elif permit.t == "C":
            permit_fee = (STUDENT_PREMIUM_RATE if permit.lot in ("A", "B") else STUDENT_STANDARD_RATE) * permit.months * CARPOOL_MULTIPLIER
        elif permit.t == "V":
            return VISITOR_RATE * permit.months
        else:
            return None

        if permit.months >= DISCOUNT_MIN_MONTHS:
            permit_fee = permit_fee - (permit_fee * LONG_TERM_DISCOUNT)
        return permit_fee

    def calculate_fines(self, permit):
        # violations
        fines = 0
        for violation_code in permit.violations:
            if violation_code == "NP":        # no permit displayed
                fines += NO_PERMIT_FINE
            elif violation_code == "WL":      # wrong lot
                fines += WRONG_LOT_FINE
            elif violation_code == "FL":      # fire lane
                fines += FIRE_LANE_FINE
            elif violation_code == "HC":      # handicap spot
                fines += HANDICAP_FINE

        if permit.t == "F" and fines > 0:
            fines -= FACULTY_COURTESY    # faculty courtesy
        return fines

    def calculate_end_date(self, permit):
        # end date
        mm, dd, yy = map(int, permit.start.split("/"))
        mm += permit.months
        while mm > 12:
            mm -= 12
            yy += 1

        return str(mm).zfill(2) + "/" + str(dd).zfill(2) + "/" + str(yy)

    # CODE SMELL (Long Method): Handles multiple unrelated responsibilities.
    # CODE SMELL (Poor Naming): Method and variable names are unclear.
    def generate_billing(self):
        global TOTAL, COUNT
        report_lines = []

        for permit in self.permits:
            permit_fee = self.calculate_fee(permit)

            if permit_fee is None:
                ERRS.append("unknown type " + permit.t + " for " + permit.sid)
                continue

            fines = self.calculate_fines(permit)

            # tax only on permit not on fines
            tax = calc_tax(permit_fee)
            total_due = permit_fee + tax + fines
            end = self.calculate_end_date(permit)

            permit.paid = total_due
            TOTAL += total_due
            COUNT += 1

            # build the line
            if permit.t == "S":
                type_name = "Student"
            elif permit.t == "F":
                type_name = "Faculty/Staff"
            elif permit.t == "C":
                type_name = "Carpool"
            elif permit.t == "V":
                type_name = "Visitor"

            line = pad(permit.last + ", " + permit.first, 20) + pad(type_name, 15) + pad("Lot " + permit.lot, 7)
            line = line + pad(permit.start + "-" + end, 23) + fmt_money(permit_fee) + fmt_money(tax) + fmt_money(fines) + fmt_money(total_due)
            report_lines.append(line)

        return report_lines

    def vehicle_report(self):
        report_lines = []
        for permit in self.permits:
            report_lines.append(Report().vehicle_desc(permit))
        return report_lines


class Report:
    def vehicle_desc(self, permit):
        # describe the vehicle
        line = permit.plate.upper() + " (" + permit.state.upper() + ") " + permit.make + " " + permit.model
        if len(permit.violations) > 0:
            line = line + "  violations: " + ",".join(permit.violations)
        line = line + "  owner: " + permit.first + " " + permit.last + " <" + permit.email + ">"
        return line

    def summary(self):
        line = "Permits billed: " + str(COUNT) + "\n"
        line = line + "Total revenue: " + fmt_money2(TOTAL) + "\n"
        if COUNT > 0:
            line = line + "Average per permit: " + fmt_money2(TOTAL / COUNT)
        else:
            line = line + "Average per permit: " + fmt_money2(0)
        return line