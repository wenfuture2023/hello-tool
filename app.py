"""hello-tool：一个演示完整开发流程的小命令行工具。"""

from __future__ import annotations

import argparse
import sys

__version__ = "0.1.0"


def greet(name: str) -> str:
    """返回一句问候。"""
    return f"你好，{name}！欢迎使用 hello-tool。"


def add(a: float, b: float) -> float:
    """两个数相加。"""
    return a + b


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="hello-tool",
        description="演示用命令行小工具",
    )
    parser.add_argument("--name", default="世界", help="要问候的名字")
    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {__version__}",
    )

    sub = parser.add_subparsers(dest="command")
    p_add = sub.add_parser("add", help="两个数相加")
    p_add.add_argument("a", type=float, help="第一个数")
    p_add.add_argument("b", type=float, help="第二个数")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)

    if args.command == "add":
        result = add(args.a, args.b)
        # 整数结果不带 .0
        print(int(result) if result == int(result) else result)
        return 0

    print(greet(args.name))
    return 0


if __name__ == "__main__":
    sys.exit(main())
