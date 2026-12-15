# -*- coding: utf-8 -*-
"""Skill pre-install audit flow (agent-skill-supply-chain-security.md).

    python3 gen_skill_audit_flow.py && python3 render_png.py skill-audit-flow.svg
"""
from diagram_kit import (svg_head, svg_tail, title_block, card, arrow,
                         loop_arrow, legend_chips, info_box, P)

W, H = 1800, 1050
s = [svg_head(W, H)]
s.append(title_block("WORKFLOW · 安裝前審查", P["indigo"][1],
                     "第三方 Agent Skill 安裝前審查流程",
                     "前面步驟成本低、淘汰率高；任何一步不通過就不裝，更新時回到讀碼重審"))

cw, ch = 470, 188
top_y, bot_y = 250, 560
txs = [80, 665, 1250]
bxs = [1250, 665, 80]
top = [
    ("indigo", "1 · 查來源",       ["找原作者 repo，確認不是 fork", "名稱帶 improved／星星暴增 → 跳過"]),
    ("indigo", "2 · 列出全部檔案",  ["含 dotfile 與 node_modules", "出現 .exe／.dll／.so → 不裝"]),
    ("indigo", "3 · 讀每支執行腳本", ["下載後執行、讀憑證路徑", "對外 POST、混淆字串"]),
]
bot = [
    ("amber", "4 · 掃描器快篩",   ["Do Not Install → 放棄", "Safe ≠ 放行，繼續往下"]),
    ("amber", "5 · 隔離環境實跑",  ["無真實憑證的容器／VM", "放誘餌憑證，看它碰不碰"]),
    ("teal",  "6 · 釘版本安裝",    ["commit hash 或 vendored 副本", "不直接追 main"]),
]
for x, c in zip(txs, top):
    s.append(card(x, top_y, cw, ch, *c))
for x, c in zip(bxs, bot):
    s.append(card(x, bot_y, cw, ch, *c))
midt, midb = top_y + ch / 2, bot_y + ch / 2
for i in range(2):
    s.append(arrow(txs[i] + cw + 6, midt, txs[i + 1] - 8, midt))
s.append(arrow(txs[2] + cw / 2, top_y + ch + 6, txs[2] + cw / 2, bot_y - 8))
s.append(arrow(bxs[0] - 6, midb, bxs[1] + cw + 8, midb))
s.append(arrow(bxs[1] - 6, midb, bxs[2] + cw + 8, midb))
s.append(loop_arrow(bxs[2] + cw / 2, bot_y - 6, txs[2] + cw / 2 - 120, top_y + ch + 8,
                    label=""))
s.append('<text x="640" y="470" font-size="20" font-weight="bold" fill="%s">版本更新 → 看 diff 重審</text>' % P["violet"][1])

s.append(info_box(80, 800, 1640, 140, "讀法",
                  ["藍色是人工審查，成本最低、最該先做；橘色是工具輔助，只能補充人工判斷，不能取代。",
                   "TrojanPony 冒牌 skill 在 2026-11-26 仍有三份掃描報告全部 PASS：惡意部分是有合法簽章的 exe 加 DLL，步驟 2 就能攔下。"]))
s.append(legend_chips([("indigo", "人工審查"), ("amber", "工具輔助"), ("teal", "部署")], 80, H - 50))
s.append(svg_tail())
open("skill-audit-flow.svg", "w").write("".join(s))
print("wrote skill-audit-flow.svg")
