import argparse
import sys

from commands import (
    cmd_add,
    cmd_upcoming,
    cmd_past,
    cmd_today,
    cmd_stats
)
from event import VALID_TYPES, VALID_REPEATS


def main():
    parser = argparse.ArgumentParser(description="生活事件倒计时工具")
    subparsers = parser.add_subparsers(dest="command", help="可用命令")

    parser_add = subparsers.add_parser("add", help="添加新事件")
    parser_add.add_argument("name", help="事件名称")
    parser_add.add_argument("--date", required=True, help="日期 (YYYY-MM-DD)")
    parser_add.add_argument("--type", required=True, choices=VALID_TYPES,
                          help=f"事件类型，可选：{', '.join(VALID_TYPES)}")
    parser_add.add_argument("--repeat", required=True, choices=VALID_REPEATS,
                          help=f"重复方式，可选：{', '.join(VALID_REPEATS)}")
    parser_add.add_argument("--notes", default="", help="备注信息")

    parser_upcoming = subparsers.add_parser("upcoming", help="显示未来的事件")
    parser_upcoming.add_argument("--days", type=int, default=30, help="显示未来多少天内的事件")

    parser_past = subparsers.add_parser("past", help="显示刚过去的事件")
    parser_past.add_argument("--days", type=int, default=7, help="显示最近多少天内的事件")

    subparsers.add_parser("today", help="显示今天的事件")

    subparsers.add_parser("stats", help="显示事件统计信息")

    args = parser.parse_args()

    if args.command is None:
        parser.print_help()
        sys.exit(1)

    if args.command == "add":
        cmd_add(args.name, args.date, args.type, args.repeat, args.notes)
    elif args.command == "upcoming":
        cmd_upcoming(args.days)
    elif args.command == "past":
        cmd_past(args.days)
    elif args.command == "today":
        cmd_today()
    elif args.command == "stats":
        cmd_stats()


if __name__ == "__main__":
    main()
