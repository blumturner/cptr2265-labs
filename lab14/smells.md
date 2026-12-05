# Lab 14 - Code Smells

| Code Smell | Location | Problem | Refactoring Technique |
|---|---|---|---|
| Long Method | parking.py - doIt() | Handles billing, fines, dates, and report formatting in one method. | Extract Method |
| Long Parameter List | parking.py - Permit constructor | Takes 12 parameters, making it difficult to read and maintain. | Introduce Parameter Object |
| Magic Numbers | parking.py and utils.py | Fees, discounts, fines, and tax rates are hardcoded. | Replace Magic Number with Symbolic Constant |
| Duplicate Code | utils.py - fmt_money() and fmt_money2() | Both functions repeat the same money formatting logic. | Extract Method |
| Global State | parking.py - TOTAL, COUNT, ERRS | Global variables make the program harder to test and maintain. | Encapsulate Variable |
| Dead Code | utils.py - calc_tax_old() and old_calc_fee() | Unused functions add unnecessary code. | Remove Dead Code |
| Poor Naming | parking.py - doIt(), x, v, tx, d | Names do not clearly describe their purpose. | Rename Method and Variable |
| Speculative Generality | parking.py - ParkingManager constructor | Unused parameters add unnecessary complexity. | Remove Parameter |
