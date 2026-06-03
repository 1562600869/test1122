import datetime
from typing import Dict, Any
from collections import defaultdict

from storage import load_events, add_event
from event import (
    validate_event_type,
    validate_repeat_type,
    parse_date,
    get_next_occurrence,
    get_last_occurrence,
    get_occurrence_this_period,
    calculate_days,
    get_event_display_date,
    VALID_TYPES,
    VALID_REPEATS
)


def cmd_add(name: str, date: str, event_type: str, repeat: str, notes: str = "") -> None:
    if not validate_event_type(event_type):
        print(f"错误：类型必须是以下之一：{', '.join(VALID_TYPES)}")
        return
    
    if not validate_repeat_type(repeat):
        print(f"错误：重复方式必须是以下之一：{', '.join(VALID_REPEATS)}")
        return
    
    try:
        parse_date(date)
    except ValueError:
        print("错误：日期格式必须是 YYYY-MM-DD")
        return
    
    event = {
        "name": name,
        "date": date,
        "type": event_type,
        "repeat": repeat,
        "notes": notes
    }
    
    add_event(event)
    print(f"已添加事件：{name}")


def cmd_upcoming(days: int) -> None:
    events = load_events()
    today = datetime.date.today()
    upcoming_events = []
    
    for event in events:
        event_date = parse_date(event["date"])
        occurrence_date = get_occurrence_this_period(event_date, event["repeat"], today)
        days_diff = calculate_days(occurrence_date, today)
        
        if 0 <= days_diff <= days:
            upcoming_events.append({
                "event": event,
                "occurrence_date": occurrence_date,
                "days_diff": days_diff
            })
    
    upcoming_events.sort(key=lambda x: x["days_diff"])
    
    if not upcoming_events:
        print(f"未来 {days} 天内没有事件")
        return
    
    print(f"未来 {days} 天内的事件：")
    print("-" * 60)
    for item in upcoming_events:
        event = item["event"]
        display_date = get_event_display_date(event)
        if item["days_diff"] == 0:
            print(f"【今天】{event['name']} ({event['type']}) - {display_date}")
        else:
            print(f"还有 {item['days_diff']:3} 天 - {event['name']} ({event['type']}) - {display_date}")
        if event["notes"]:
            print(f"         备注：{event['notes']}")


def cmd_past(days: int) -> None:
    events = load_events()
    today = datetime.date.today()
    past_events = []
    
    for event in events:
        event_date = parse_date(event["date"])
        last_date = get_last_occurrence(event_date, event["repeat"], today)
        days_diff = calculate_days(last_date, today)
        
        if -days <= days_diff < 0:
            past_events.append({
                "event": event,
                "last_date": last_date,
                "days_diff": days_diff
            })
    
    past_events.sort(key=lambda x: x["days_diff"], reverse=True)
    
    if not past_events:
        print(f"最近 {days} 天内没有刚过去的事件")
        return
    
    print(f"最近 {days} 天内刚过去的事件：")
    print("-" * 60)
    for item in past_events:
        event = item["event"]
        display_date = get_event_display_date(event)
        days_ago = abs(item["days_diff"])
        print(f"{days_ago:3} 天前 - {event['name']} ({event['type']}) - {display_date}")
        if event["notes"]:
            print(f"         备注：{event['notes']}")


def cmd_today() -> None:
    events = load_events()
    today = datetime.date.today()
    today_events = []
    
    for event in events:
        event_date = parse_date(event["date"])
        next_date = get_next_occurrence(event_date, event["repeat"], today)
        
        if next_date == today:
            today_events.append(event)
    
    if not today_events:
        print("今天没有事件")
        return
    
    print("今天的事件：")
    print("-" * 60)
    for event in today_events:
        display_date = get_event_display_date(event)
        print(f"【今天】{event['name']} ({event['type']}) - {display_date}")
        if event["notes"]:
            print(f"         备注：{event['notes']}")


def cmd_stats() -> None:
    events = load_events()
    
    if not events:
        print("没有任何事件记录")
        return
    
    type_counts = defaultdict(int)
    repeat_counts = defaultdict(int)
    
    for event in events:
        type_counts[event["type"]] += 1
        repeat_counts[event["repeat"]] += 1
    
    print("事件统计：")
    print("-" * 60)
    print(f"总事件数：{len(events)}")
    print()
    print("按类型统计：")
    for event_type in VALID_TYPES:
        count = type_counts.get(event_type, 0)
        print(f"  {event_type}: {count} 个")
    print()
    print("按重复方式统计：")
    for repeat in VALID_REPEATS:
        count = repeat_counts.get(repeat, 0)
        print(f"  {repeat}: {count} 个")
