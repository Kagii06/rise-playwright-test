import calendar

def get_today_info(self):
    return str(self.today.day), self.today.strftime('%Y-%m-%d')


def get_last_day_info(self):
    last_day = calendar.monthrange(self.today.year, self.today.month)[1]
    last_day_date = self.today.replace(day=last_day)
    return str(last_day), last_day_date.strftime('%Y-%m-%d')