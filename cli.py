import argparse
import sys
from gradebook import (
    Gradebookerror,
    Traineerec,
    fetch,
    list_records,
    load,
    parse_file,
    save,
    calculating,
)

STATE_FILE="gradebook_state.json"


def build_parser() -> argparse.ArgumentParser:
    parser=argparse.ArgumentParser(prog="gradebook")

    sub=parser.add_subparsers(dest="command", required=True)

    sub.add_parser("load").add_argument("path")

    add_cmd=sub.add_parser("add")
    add_cmd.add_argument("name")
    add_cmd.add_argument("score", type=int)

    sub.add_parser("list").add_argument("--passing", action="store_true")
    sub.add_parser("report")
    sub.add_parser("fetch").add_argument("id", type=int)
    sub.add_parser("save").add_argument("path", nargs="?", default=STATE_FILE)
    sub.add_parser("load-state").add_argument("path", nargs="?", default=STATE_FILE)

    return parser


def main() -> int:
    args=build_parser().parse_args()
    try:
        records=load(STATE_FILE)

        if args.command=="load":
            records=parse_file(args.path)
            save(records, STATE_FILE)
            print(f"loaded {len(records)} records")
        elif args.command=="add":
            records.append(Traineerec(args.name, args.score))
            save(records, STATE_FILE)
            print(f"added {args.name}")
        elif args.command=="list":
            for rec in list_records(records, passing_only=args.passing):
                print(rec)
        elif args.command=="report":
            print(calculating(records))
        elif args.command=="fetch":
            print(fetch(args.id))
        elif args.command=="save":
            save(records, args.path)
            print(f"saved {len(records)} records")
        elif args.command=="load-state":
            records=load(args.path)
            save(records, STATE_FILE)
            print(f"restored {len(records)} records")

        return 0
    except Gradebookerror as err:
        print(f"error: {err}", file=sys.stderr)
        return 1


if __name__=="__main__":
    sys.exit(main())