from datetime import datetime, timedelta

today = datetime.today()
week_day = (today.weekday() + 1) % 7
first_day_of_week = today - timedelta(days=week_day)
last_day_of_week = first_day_of_week + timedelta(days=6)
print(first_day_of_week)

title_week = today.strftime("%B ") + first_day_of_week.strftime("%d") + " – " + last_day_of_week.strftime("%d, %Y")

print(title_week)
title_day = today.strftime("%B %d, %Y")
print(title_day)
title_month = today.strftime("%B %Y")

data_testcase_two = {
    "expected_title_week": title_week,
    "expected_title_month": title_month,
    "expected_title_day": title_day
}
