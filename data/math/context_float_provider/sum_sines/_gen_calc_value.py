#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成 math:context_float_provider/_calc_value.json

生成结果等价于：

    value = Σ(k=0..N-1)  sine_waves[3k] * sin( sine_waves[3k+1] * input + sine_waves[3k+2] )

即第 k 条正弦占 sine_waves[3k]、[3k+1]、[3k+2] 三个 float（振幅、角频率、初相），
全部并列到最外层 add 的 inputs 里。

用法：
    双击 _gen_calc_value.bat           # 弹窗里输入 N
    双击本文件（关联 python.exe 时）    # 同上
    python _gen_calc_value.py          # 同上（窗口里输入）
    python _gen_calc_value.py 4        # 跳过交互，直接按 4 条生成

注意：math:io 里的 sine_waves 至少要写满 3 * N 个 float 元素，
      否则 storage 提供器取不到值（可在 provider 里加 "fallback" 兜底）。
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

# ===== 直接回车时用这个默认值 =====
N = 1

STORAGE = "math:io"   # 输入所在的命令存储
INPUT = "input"       # sine_waves * input 里的自变量路径

OUTPUT = "_calc_value.json"


def storage_ref(path: str) -> dict:
    """{"path":..., "type":"storage", "storage":"math:io"} 叶子节点。"""
    return {"path": path, "type": "storage", "storage": STORAGE}


def sine_term(k: int) -> dict:
    """第 k 条正弦：sine_waves[3k] * sin( sine_waves[3k+1] * input + sine_waves[3k+2] )"""
    base = 3 * k
    phase = {
        "type": "add",
        "inputs": [
            {
                "type": "mul",
                "inputs": [
                    storage_ref(f"sine_waves[{base + 1}]"),
                    storage_ref(INPUT),
                ],
            },
            storage_ref(f"sine_waves[{base + 2}]"),
        ],
    }
    return {
        "type": "mul",
        "inputs": [
            storage_ref(f"sine_waves[{base}]"),
            {"type": "sin", "input": phase},
        ],
    }


def build(n: int) -> dict:
    if n < 1:
        raise SystemExit(f"N 必须 >= 1（当前 {n}）")
    return {"type": "add", "inputs": [sine_term(k) for k in range(n)]}


# ---------- 输出格式：尽量贴近手写的原文件（tab 缩进、叶子节点单行） ----------

def _scalar(value) -> str:
    return json.dumps(value, ensure_ascii=False)


def dumps(obj, level: int = 0) -> str:
    pad = "\t" * level
    if isinstance(obj, dict):
        if all(not isinstance(v, (dict, list)) for v in obj.values()):
            body = ",".join(f"{_scalar(k)}:{_scalar(v)}" for k, v in obj.items())
            return "{" + body + "}"
        body = ",\n".join(
            f'{pad}\t{_scalar(k)}:{dumps(v, level + 1)}' for k, v in obj.items()
        )
        return "{\n" + body + "\n" + pad + "}"
    if isinstance(obj, list):
        if not obj:
            return "[]"
        body = ",\n".join(f"{pad}\t{dumps(v, level + 1)}" for v in obj)
        return "[\n" + body + "\n" + pad + "]"
    return _scalar(obj)


# ---------- 交互输入 ----------

def ask_n(default: int) -> int:
    """在窗口里问 N；回车用默认值。"""
    print()
    print("=== _calc_value.json 生成器 (sum_sines) ===")
    print("每条正弦占 3 个 float：振幅 / 角频率 / 初相")
    print(f"sine_waves[3k] * sin( sine_waves[3k+1] * input + sine_waves[3k+2] )")
    print()
    while True:
        try:
            raw = input(f"请输入正弦条数 N（回车默认 {default}）：").strip()
        except EOFError:
            return default
        if not raw:
            return default
        try:
            n = int(raw)
        except ValueError:
            print("  ! 请输入一个整数")
            continue
        if n < 1:
            print("  ! N 必须 >= 1")
            continue
        if n > 64:
            try:
                ok = input(f"  ! {n} 条会需要 {3 * n} 个 float，仍要生成？(y/N) ").strip().lower()
            except EOFError:
                ok = ""
            if ok not in ("y", "yes"):
                continue
        return n


def term_lines(n: int) -> list[str]:
    lines = [
        f"  [#{k}] amp=sine_waves[{3 * k}]  freq=sine_waves[{3 * k + 1}]  phase=sine_waves[{3 * k + 2}]"
        for k in range(n)
    ]
    if n > 6:
        return [*lines[:3], f"  ... 共 {n} 条 ...", lines[-1]]
    return lines


def main() -> int:
    parser = argparse.ArgumentParser(description="生成 _calc_value.json（N 条正弦求和）")
    parser.add_argument(
        "n", nargs="?", type=int, default=None,
        help=f"正弦条数；省略则该窗口内交互输入（默认 {N}）",
    )
    args = parser.parse_args()

    interactive = args.n is None
    n = ask_n(N) if interactive else args.n

    data = build(n)
    out = Path(__file__).resolve().with_name(OUTPUT)
    out.write_text(dumps(data) + "\n", encoding="utf-8")

    print()
    print(f"已写入: {out}")
    print(f"  正弦条数: {n}")
    print(f"  需要数据: sine_waves[0..{3 * n - 1}]，共 {3 * n} 个 float")
    for line in term_lines(n):
        print(line)
    print()
    print("记得在游戏里 /reload 让数据包重新读取 provider。")

    if interactive:
        print()
        try:
            input("按回车键关闭窗口 ...")
        except (EOFError, KeyboardInterrupt):
            pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
