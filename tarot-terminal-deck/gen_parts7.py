import json

parts = []

def add_text(parts, x, y, w, h, text, color, size, bold=False, align="center", textType="caption"):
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

def add_line(parts, x1, y1, x2, y2, color, w=1):
    parts.append({
        "action": "block_insert",
        "insertion": f'<line startX="{x1}" startY="{y1}" endX="{x2}" endY="{y2}"><border color="{color}" width="{w}"/></line>'
    })

# Replace whiteboard bxu with timeline spine line
parts.append({
    "action": "block_replace",
    "block_id": "bxu",
    "replacement": '<line startX="68" startY="198" endX="898" endY="198"><border color="rgba(232,184,75,0.5)" width="1.5"/></line>'
})

# 6 nodes
nodes = [
    (68,  "①", "提出困惑", "文字或语音提问", "rgb(232,184,75)", "rgb(18,20,28)"),
    (236, "②", "仪式洗牌", "动态洗牌进入状态", "rgb(232,184,75)", "rgb(18,20,28)"),
    (404, "③", "直觉抽牌", "翻牌揭示关键信息", "rgb(0,229,255)", "rgb(18,20,28)"),
    (572, "④", "AI神谕解读", "DeepSeek深度诠释", "rgb(10,10,15)", "rgb(232,184,75)"),
    (740, "⑤", "记录心情", "情绪标记入档存档", "rgb(232,184,75)", "rgb(18,20,28)"),
    (898, "⑥", "历史回溯", "数据洞见模式发现", "rgb(0,229,255)", "rgb(18,20,28)"),
]

for cx, num, label, desc, text_c, fill_c in nodes:
    # Circle (use rect as approximation)
    add_rect(parts, cx-16, 182, 32, 32, fill_c, text_c if fill_c == "rgb(18,20,28)" else None)
    # Number
    add_text(parts, cx-16, 184, 32, 28, num, text_c, 13, bold=True)
    # Label
    add_text(parts, cx-56, 226, 112, 26, label, text_c if fill_c != "rgb(232,184,75)" else "rgb(232,184,75)", 13, bold=True)
    # Description (2 parts)
    words = desc.split("，") if "，" in desc else [desc[:6], desc[6:]] if len(desc) > 6 else [desc, ""]
    add_text(parts, cx-56, 254, 112, 24, words[0], "rgb(255,255,255)", 11)
    if words[1]:
        add_text(parts, cx-56, 272, 112, 22, words[1], "rgb(255,255,255)", 11)

# Bottom summary box
add_rect(parts, 68, 320, 830, 60, "rgb(18,20,28)", "rgba(232,184,75,0.3)")
add_text(parts, 68, 334, 830, 28, "◈  每一次抽牌，都是与自己内心的一次神圣对话  ◈", "rgb(232,184,75)", 14, bold=True)
add_text(parts, 68, 358, 830, 22, "The ritual transforms anxiety into a mindful, intentional choice.", "rgba(160,163,170,1)", 11)

with open(r'G:\multi-agents\parts7.json', 'w', encoding='utf-8') as f:
    json.dump(parts, f, ensure_ascii=False)

print(f"parts7: {len(parts)}")
