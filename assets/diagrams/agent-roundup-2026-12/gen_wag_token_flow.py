# -*- coding: utf-8 -*-
"""Workload Authorization Grant sequence (agent-workload-identity-authorization.md).

    python3 gen_wag_token_flow.py
"""
from html import escape
from diagram_kit import (svg_head, svg_tail, title_block, legend_chips, P,
                         INK, MUTE, CARD, BORDER, FAINT)

W, H = 1800, 1120
s = [svg_head(W, H)]
s.append(title_block("SEQUENCE · 每個 agent 自己的身分", P["indigo"][1],
                     "Workload Authorization Grant 換 token 流程",
                     "依 draft-carleton-workload-authz-grant-02 與 MCP workload identity 擴充；平台只註冊一次，agent 不需各自註冊"))

actors = [("indigo", "Agent", "MCP client"),
          ("teal", "平台（WIP）", "簽發 WAG"),
          ("amber", "授權伺服器（AS）", "驗證並發 token"),
          ("sky", "MCP Server", "資源伺服器")]
xs = [260, 700, 1140, 1580]
top, bottom = 230, 1030
for (ph, name, sub), x in zip(actors, xs):
    base, dark = P[ph]
    s.append(f'<rect x="{x-170}" y="{top}" width="340" height="96" rx="16" fill="{CARD}" stroke="{BORDER}" filter="url(#soft)"/>')
    s.append(f'<rect x="{x-170}" y="{top}" width="340" height="8" rx="4" fill="{base}"/>')
    s.append(f'<text x="{x}" y="{top+50}" font-size="26" font-weight="bold" text-anchor="middle" fill="{dark}">{escape(name)}</text>')
    s.append(f'<text x="{x}" y="{top+80}" font-size="19" text-anchor="middle" fill="{MUTE}">{escape(sub)}</text>')
    s.append(f'<line x1="{x}" y1="{top+100}" x2="{x}" y2="{bottom}" stroke="#d5d9e3" stroke-width="2" stroke-dasharray="6 6"/>')

def msg(y, a, b, label, note="", dash="", color=None):
    x1, x2 = xs[a], xs[b]
    d = 1 if x2 > x1 else -1
    col = color or P["indigo"][0]
    da = f' stroke-dasharray="{dash}"' if dash else ''
    out = [f'<line x1="{x1 + d*6}" y1="{y}" x2="{x2 - d*10}" y2="{y}" stroke="{col}" stroke-width="2.4"{da} marker-end="url(#aFaint)"/>']
    lx = min(x1, x2) + 24
    out.append(f'<text x="{lx}" y="{y-14}" font-size="21" font-weight="bold" fill="{INK}">{escape(label)}</text>')
    if note:
        out.append(f'<text x="{lx}" y="{y+30}" font-size="18" fill="{MUTE}">{escape(note)}</text>')
    return "".join(out)

def self_note(y, a, label, note):
    x = xs[a]
    out = [f'<rect x="{x+14}" y="{y-34}" width="{1760 - x - 14 if a == 3 else 400}" height="70" rx="12" fill="#fff7e6" stroke="#f4dca6"/>' if a != 3 else
           f'<rect x="{x-400}" y="{y-34}" width="386" height="70" rx="12" fill="#eef7fd" stroke="#bfe0f3"/>']
    tx = x + 30 if a != 3 else x - 386
    out.append(f'<text x="{tx}" y="{y-6}" font-size="20" font-weight="bold" fill="{INK}">{escape(label)}</text>')
    out.append(f'<text x="{tx}" y="{y+22}" font-size="18" fill="{MUTE}">{escape(note)}</text>')
    return "".join(out)

s.append(msg(390, 1, 2, "0 · 一次性：AS 管理員註冊 WIP 的 issuer 與公鑰位置", "不為每個 agent 註冊，也不發 client_id", dash="9 7", color=P["violet"][0]))
s.append(msg(490, 0, 1, "1 · 取得 WAG（JWT）", "typ=oauth-wag+jwt · iss / sub / aud / exp / jti"))
s.append(msg(590, 0, 2, "2 · POST /token", "grant_type=…:jwt-bearer · assertion=WAG · resource=MCP URI"))
s.append(msg(690, 2, 1, "3 · 依已註冊 issuer 取公鑰", "不用 JWT 裡自帶的金鑰位置"))
s.append(self_note(780, 2, "驗證：iss · 簽章 · typ · aud · exp · jti", "以 iss + sub 識別 agent，不看 nickname"))
s.append(msg(870, 2, 0, "4 · access token", "audience 限定該 MCP server · 不發 refresh token"))
s.append(msg(985, 0, 3, "5 · 帶 Bearer token 呼叫工具", "MCP server 照一般 MCP 授權驗證，無需改動"))

s.append(legend_chips([("violet", "一次性設定"), ("indigo", "每次存取")], 80, H - 34))
s.append(f'<text x="760" y="{H-34}" font-size="19" fill="{MUTE}">Claude Managed Agents 實作：WAG 效期最多 45 秒，sub 為 wimse:// URI</text>')
s.append(svg_tail())
open("wag-token-flow.svg", "w").write("".join(s))
print("wrote wag-token-flow.svg")
