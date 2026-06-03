import datetime
from typing import List, Dict, Any

VALID_TYPES = ["纪念日", "生日", "节日", "截止日", "其他"]
VALID_REPEATS = ["每年", "每月", "单次"]


def validate_event_type(event_type: str) -> bool:
    return event_type in VALID_TYPES


def validate_repeat_type(repeat: str) -> bool:
    return repeat in VALID_REPEATS


def parse_date(date_str: str) -> datetime.date:
    return datetime.datetime.strptime(date_str, "%Y-%m-%d").date()


def get_next_occurrence(event_date: datetime.date, repeat: str, today: datetime.date = None) -> datetime.date:
    if today is None:
        today = datetime.date.today()
    
    if repeat == "单次":
        return event_date
    
    if repeat == "每年":
        next_date = event_date.replace(year=today.year)
        if next_date < today:
            next_date = next_date.replace(year=today.year + 1)
        return next_date
    
    if repeat == "每月":
        try:
            next_date = event_date.replace(year=today.year, month=today.month)
        except ValueError:
            import calendar
            last_day = calendar.monthrange(today.year, today.month)[1]
            next_date = event_date.replace(year=today.year, month=today.month, day=last_day)
        
        if next_date < today:
            if today.month == 12:
                next_year = today.year + 1
                next_month = 1
            else:
                next_year = today.year
                next_month = today.month + 1
            try:
                next_date = event_date.replace(year=next_year, month=next_month)
            except ValueError:
                import calendar
                last_day = calendar.monthrange(next_year, next_month)[1]
                next_date = event_date.replace(year=next_year, month=next_month, day=last_day)
        return next_date
    
    return event_date


def get_last_occurrence(event_date: datetime.date, repeat: str, today: datetime.date = None) -> datetime.date:
    if today is None:
        today = datetime.date.today()
    
    if repeat == "单次":
        return event_date
    
    if repeat == "每年":
        last_date = event_date.replace(year=today.year)
        if last_date > today:
            last_date = last_date.replace(year=today.year - 1)
        return last_date
    
    if repeat == "每月":
        try:
            last_date = event_date.replace(year=today.year, month=today.month)
        except ValueError:
            import calendar
            last_day = calendar.monthrange(today.year, today.month)[1]
            last_date = event_date.replace(year=today.year, month=today.month, day=last_day)
        
        if last_date > today:
            if today.month == 1:
                last_year = today.year - 1
                last_month = 12
            else:
                last_year = today.year
                last_month = today.month - 1
            try:
                last_date = event_date.replace(year=last_year, month=last_month)
            except ValueError:
                import calendar
                last_day = calendar.monthrange(last_year, last_month)[1]
                last_date = event_date.replace(year=last_year, month=last_month, day=last_day)
        return last_date
    
    return event_date


def calculate_days(target_date: datetime.date, today: datetime.date = None) -> int:
    if today is None:
        today = datetime.date.today()
    return (target_date - today).days


def get_occurrence_this_period(event_date: datetime.date, repeat: str, today: datetime.date = None) -> datetime.date:
    if today is None:
        today = datetime.date.today()
    
    if repeat == "单次":
        return event_date
    
    if repeat == "每年":
        return event_date.replace(year=today.year)
    
    if repeat == "每月":
        try:
            return event_date.replace(year=today.year, month=today.month)
        except ValueError:
            import calendar
            last_day = calendar.monthrange(today.year, today.month)[1]
            return event_date.replace(year=today.year, month=today.month, day=last_day)
    
    return event_date


def get_event_display_date(event: Dict[str, Any], repeat: str = None) -> str:
    if repeat is None:
        repeat = event.get("repeat", "单次")
    event_date = parse_date(event["date"])
    today = datetime.date.today()
    
    if repeat == "单次":
        return event["date"]
    elif repeat == "每年":
        next_date = get_next_occurrence(event_date, repeat, today)
        return f"{event_date.month}月{event_date.day}日"
    elif repeat == "每月":
        return f"每月{event_date.day}日"
    return event["date"]
