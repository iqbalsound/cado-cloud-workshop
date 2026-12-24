"""Create the synthetic financial files for the CADO cloud lab.
No personal data. Run: python tools/make_data.py"""
import csv, random
from datetime import datetime, timedelta

random.seed(2611)
BRANCHES = ["KHI-Clifton", "KHI-Saddar", "KHI-Gulshan", "KHI-Korangi",
            "KHI-Nazimabad", "KHI-DHA", "KHI-Landhi", "KHI-Malir",
            "KHI-Tariq-Road", "KHI-Port-Qasim"]
TYPES = ["PAYMENT", "TRANSFER", "DEPOSIT", "WITHDRAWAL"]
CHANNELS = ["BRANCH", "MOBILE", "WEB", "ATM"]
start = datetime(2026, 7, 1, 8, 0, 0)

with open("data/transactions.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["txn_id", "txn_datetime", "branch", "txn_type",
                "amount_pkr", "channel"])
    rows = []
    for _ in range(20000):
        d = start + timedelta(days=random.randint(0, 91),
                              hours=random.randint(0, 11),
                              minutes=random.randint(0, 59))
        amt = min(int(random.lognormvariate(10.3, 0.9)), 900000)
        rows.append((d, random.choice(BRANCHES), random.choice(TYPES),
                     amt, random.choice(CHANNELS)))
    rows.sort()
    for i, (d, b, t, a, c) in enumerate(rows, 1):
        w.writerow([f"TX{i:06d}", d.strftime("%Y-%m-%d %H:%M:%S"),
                    b, t, a, c])

open("data/trial_balance_Q3.csv", "w").write("""account,type,debit_pkr,credit_pkr
Cash at Bank,Asset,4200000,0
Accounts Receivable,Asset,2850000,0
Inventory,Asset,1950000,0
Equipment,Asset,3400000,0
Prepaid Expenses,Asset,300000,0
Accounts Payable,Liability,0,2100000
Bank Loan,Liability,0,3000000
Share Capital,Equity,0,5000000
Retained Earnings,Equity,0,1550000
Sales Revenue,Income,0,6800000
Cost of Sales,Expense,3600000,0
Salaries Expense,Expense,1500000,0
Rent Expense,Expense,400000,0
Utilities Expense,Expense,250000,0
TOTAL,,18450000,18450000
""")

open("data/expense_report_Sep.csv", "w").write("""department,category,amount_pkr
Operations,Cloud hosting,540000
Operations,Internet and telecom,180000
Engineering,Software licences,320000
Engineering,Training,150000
Finance,Audit fees,210000
Marketing,Advertising,460000
HR,Recruitment,175000
Admin,Office supplies,90000
""")
print("data files created")
