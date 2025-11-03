from datetime import date, timedelta

class TestHelpers:
    @staticmethod
    def generate_date():
        current_date = date.today()
        next_day = current_date + timedelta(days=1)
        return next_day.strftime("%d.%m.%Y")