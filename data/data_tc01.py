import re
from datetime import datetime

from dateutil.relativedelta import relativedelta

today = datetime.today()

month_year_now = today.strftime("%B %Y")
month_next = today + relativedelta(months=1)
next_four_month = today + relativedelta(months=4)

expected_month_year_next = month_next.strftime("%B %Y")
expected_next_four_year = next_four_month.strftime("%B %Y")
print(expected_month_year_next)
print(expected_next_four_year)
print( re.compile(rf'^{today.strftime('%d')}\b'))

data = {
    "expected_color": "rgba(255, 220, 40, 0.15)",
    "month_year_now": month_year_now,
    "expected_month_year_next": expected_month_year_next,
    "expected_next_four_year": expected_next_four_year,
    "expected_today": re.compile(rf'^{today.strftime('%d')}\b')
}
