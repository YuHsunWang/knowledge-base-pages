# -*- coding: utf-8 -*-
"""Sync tool loop vs async tool call (long-running-agents-async-tools.md).

    python3 gen_async_tool_lifecycle.py
"""
from diagram_kit import (svg_head, svg_tail, title_block, card, arrow,
                         legend_chips, info_box, P, MUTE, INK)

W, H = 1800, 1050
s = [svg_head(W, H)]
s.append(title_block("COMPARISON · 等待時做什麼", P["sky"][1],
                     "同步 tool loop 與 async tool 呼叫",
                     "同一個 20 分鐘的測試：同步時 agent 只能乾等；非同步時先回 running，結果晚點用同一個 tool_use_id 送回"))

def lane(y, label):
    return (f'<text x="80" y="{y}" font-size="26" font-weight="bold" fill="{INK}">{label}</text>')

cw, ch = 380, 170
xs = [80, 500, 920, 1340]
# sync lane
y1 = 270
s.append(lane(y1 - 22, "同步 tool loop"))
sync = [("sky", "tool_use", ["Claude 呼叫 run_tests"]),
        ("rose", "等待 20 分鐘", ["agent 閒置", "對話不能往下走"]),
        ("sky", "tool_result", ["227 passed, 1 failed"]),
        ("sky", "繼續", ["才開始寫 release notes"])]
for x, c in zip(xs, sync):
    s.append(card(x, y1, cw, ch, *c))
for i in range(3):
    s.append(arrow(xs[i] + cw + 6, y1 + ch / 2, xs[i + 1] - 8, y1 + ch / 2))

# async lane
y2 = 560
s.append(lane(y2 - 22, "Async tools（Claude API，2026-12-09 GA）"))
asy = [("sky", "tool_use", ["Claude 呼叫 run_tests"]),
       ("amber", "running result", ['status: "running"', "程式自己記 job ID"]),
       ("teal", "先做別的事", ["寫 release notes", "沒事做時呼叫 wait"]),
       ("sky", "final result", ["同一個 tool_use_id", "Claude 分析失敗測試"])]
for x, c in zip(xs, asy):
    s.append(card(x, y2, cw, ch, *c))
for i in range(3):
    s.append(arrow(xs[i] + cw + 6, y2 + ch / 2, xs[i + 1] - 8, y2 + ch / 2))

s.append(info_box(80, 790, 1640, 168, "你的程式要負責的事",
                  ["API 不保持連線、不計時、不追蹤哪些呼叫還在跑：max_wait_seconds 只告訴 Claude，不會強制執行。",
                   "沒有 cancel API：送 status: \"failed\" 只是結束這次呼叫，背景的 job 要自己停。",
                   "Claude 回 end_turn 時仍可能有呼叫在跑，迴圈要撐到所有呼叫都結束。"]))
s.append(legend_chips([("sky", "對話訊息"), ("rose", "閒置等待"), ("amber", "暫時結果"), ("teal", "並行工作")], 80, H - 40))
s.append(svg_tail())
open("async-tool-lifecycle.svg", "w").write("".join(s))
print("wrote async-tool-lifecycle.svg")
