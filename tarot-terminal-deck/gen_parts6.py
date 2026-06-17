import json

parts = []

# block_replace whiteboard bxf with Frontend column box
parts.append({
    "action": "block_replace",
    "block_id": "bxf",
    "replacement": '<shape type="rect" topLeftX="54" topLeftY="122" width="270" height="340"><fill><fillColor color="rgb(14,16,24)"/></fill><border color="rgba(0,229,255,0.5)" width="1"/></shape>'
})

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

# Frontend column header
add_text(parts, 64, 132, 250, 30, "Frontend", "rgb(0,229,255)", 14, bold=True, textType="body")
add_line(parts, 64, 166, 314, 166, "rgba(0,229,255,0.3)")

for text, y in [("Vanilla JS (74%)", 176), ("CSS3 Glass-morphism", 220), ("Web Speech API", 264), ("Weather Integration", 308)]:
    add_rect(parts, 74, y, 230, 36, "rgba(0,229,255,0.1)", "rgba(0,229,255,0.25)")
    add_text(parts, 74, y+7, 230, 24, text, "rgb(255,255,255)", 12)

add_text(parts, 64, 396, 250, 22, "零框架依赖", "rgba(0,229,255,0.6)", 11)
add_line(parts, 328, 280, 368, 280, "rgba(232,184,75,0.7)", 2)

# Backend column
add_rect(parts, 368, 122, 270, 340, "rgb(14,16,24)", "rgba(232,184,75,0.5)")
add_text(parts, 378, 132, 250, 30, "Backend", "rgb(232,184,75)", 14, bold=True, textType="body")
add_line(parts, 378, 166, 628, 166, "rgba(232,184,75,0.3)")

for text, y in [("Netlify Functions", 176), ("Edge Function Proxy", 220), ("Serverless Deploy", 264)]:
    add_rect(parts, 388, y, 230, 36, "rgba(232,184,75,0.1)", "rgba(232,184,75,0.25)")
    add_text(parts, 388, y+7, 230, 24, text, "rgb(255,255,255)", 12)

add_text(parts, 378, 396, 250, 22, "边缘计算", "rgba(232,184,75,0.6)", 11)
add_line(parts, 642, 280, 682, 280, "rgba(232,184,75,0.7)", 2)

# AI Core column
add_rect(parts, 682, 122, 274, 340, "rgb(14,16,24)", "rgba(232,184,75,0.6)", 2)
add_text(parts, 692, 132, 254, 30, "AI Core", "rgb(232,184,75)", 14, bold=True, textType="body")
add_line(parts, 692, 166, 946, 166, "rgba(232,184,75,0.3)")

add_rect(parts, 702, 176, 234, 40, "rgba(232,184,75,0.2)", "rgba(232,184,75,0.5)")
add_text(parts, 702, 185, 234, 24, "DeepSeek LLM API", "rgb(232,184,75)", 12, bold=True)

for text, y in [("8 Interpretation Styles", 224), ("Daily Budget Y1/day", 268)]:
    add_rect(parts, 702, y, 234, 36, "rgba(232,184,75,0.1)", "rgba(232,184,75,0.25)")
    add_text(parts, 702, y+7, 234, 24, text, "rgb(255,255,255)", 12)

add_text(parts, 692, 396, 254, 22, "成本可控", "rgba(232,184,75,0.6)", 11)

with open(r'G:\multi-agents\parts6.json', 'w', encoding='utf-8') as f:
    json.dump(parts, f, ensure_ascii=False)

print(f"parts: {len(parts)}")
