import json

parts = []

def add_text(parts, x, y, w, h, text, color, size, bold=False, align="left", textType="caption"):
    bold_attr = ' bold="true"' if bold else ''
    parts.append({
        "action": "block_insert",
        "insertion": f'<shape type="text" topLeftX="{x}" topLeftY="{y}" width="{w}" height="{h}"><content textType="{textType}" textAlign="{align}" color="{color}" fontSize="{size}"{bold_attr}><p>{text}</p></content></shape>'
    })

def add_rect(parts, x, y, w, h, fill, border=None, bw=1):
    border_part = f'<border color="{border}" width="{bw}"/>' if border else ''
    parts.append({
        "action": "block_insert",
        "insertion": f'<shape type="rect" topLeftX="{x}" topLeftY="{y}" width="{w}" height="{h}"><fill><fillColor color="{fill}"/></fill>{border_part}</shape>'
    })

# Replace whiteboard bRy with vertical spine line
parts.append({
    "action": "block_replace",
    "block_id": "bRy",
    "replacement": '<line startX="78" startY="134" endX="78" endY="454"><border color="rgba(232,184,75,0.4)" width="2"/></line>'
})

milestones = [
    ("Q3 2025", "移动端 PWA 优化，支持离线使用", "Offline-first PWA · Service Worker · 响应式适配", "rgba(0,229,255,0.5)", "rgb(232,184,75)"),
    ("Q4 2025", "社群功能：牌局分享 & 讨论社区", "UGC · 卡牌分享卡片 · 用户评论互动", "rgba(232,184,75,0.4)", "rgb(232,184,75)"),
    ("Q1 2026", "多语言支持：英文 / 日文 / 韩文", "i18n 国际化 · 海外市场准入 · 本地化解读", "rgba(232,184,75,0.4)", "rgb(232,184,75)"),
    ("Q2 2026", "付费订阅：高级解读 & 专属牌组", "Premium Plan · 专属AI人格 · 限定牌组皮肤", "rgba(232,184,75,0.4)", "rgb(232,184,75)"),
    ("远期愿景", "塔罗学习课程 & 认证体系 · 占卜生态平台", "塔罗Academy · Creator Economy · B2B 灵修服务", "rgba(0,229,255,0.5)", "rgb(0,229,255)"),
]

base_y = 124
row_h = 66

for i, (quarter, title, desc, border_c, q_color) in enumerate(milestones):
    y = base_y + i * row_h
    # Node circle
    add_rect(parts, 62, y + 12, 32, 32, "rgb(18,20,28)", q_color)
    # Row background
    add_rect(parts, 102, y + 4, 840, 54, "rgb(18,20,28)", border_c)
    # Quarter label
    add_text(parts, 112, y + 14, 90, 26, quarter, q_color, 12, bold=True)
    # Title
    add_text(parts, 210, y + 14, 700, 26, title, "rgb(255,255,255)", 13)
    # Description
    add_text(parts, 112, y + 38, 800, 20, desc, "rgba(160,163,170,1)", 11)

with open(r'G:\multi-agents\parts9.json', 'w', encoding='utf-8') as f:
    json.dump(parts, f, ensure_ascii=False)

print(f"parts9: {len(parts)}")
