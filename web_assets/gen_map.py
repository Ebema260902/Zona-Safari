W, H = 800, 500

parts = []
parts.append(f'<svg class="town-map-svg" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice" aria-hidden="true">')

parts.append(f'<rect width="{W}" height="{H}" fill="#8fc85c"/>')

cell = 25
rows = H // cell
cols = W // cell
cb = []
for r in range(rows):
    for c in range(cols):
        if (r + c) % 2 == 1:
            x = c * cell
            y = r * cell
            cb.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="#83bd52"/>')
parts.append('<g opacity="0.9">' + ''.join(cb) + '</g>')

lines = []
for c in range(cols + 1):
    x = c * cell
    lines.append(f'<line x1="{x}" y1="0" x2="{x}" y2="{H}"/>')
for r in range(rows + 1):
    y = r * cell
    lines.append(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}"/>')
parts.append('<g stroke="#78ad49" stroke-width="1" opacity="0.35">' + ''.join(lines) + '</g>')

parts.append('<path d="M90,190 C130,170 175,182 185,212 C196,244 155,266 113,254 C82,246 70,212 90,190 Z" fill="#6ba33b" opacity=".4"/>')
parts.append('<path d="M540,410 C582,392 632,402 642,432 C654,464 602,476 562,466 C532,458 520,432 540,410 Z" fill="#6ba33b" opacity=".4"/>')
parts.append('<path d="M290,105 C322,90 358,98 365,122 C373,146 340,158 310,150 C288,144 278,122 290,105 Z" fill="#6ba33b" opacity=".35"/>')

parts.append('<path d="M615,45 C650,24 705,30 720,64 C736,98 706,126 668,120 C630,114 592,92 598,70 C600,60 606,52 615,45 Z" fill="#5B9BD5" stroke="#2F6DA8" stroke-width="4"/>')
parts.append('<path d="M612,68 Q652,56 698,70" fill="none" stroke="#8FC1E8" stroke-width="3" stroke-linecap="round"/>')
parts.append('<path d="M618,90 Q656,80 702,92" fill="none" stroke="#8FC1E8" stroke-width="3" stroke-linecap="round"/>')
parts.append('<path d="M624,106 Q656,100 690,108" fill="none" stroke="#8FC1E8" stroke-width="2.4" stroke-linecap="round"/>')

def rock_cluster(cx, cy, scale=1.0):
    s = scale
    return (
        f'<g transform="translate({cx},{cy}) scale({s})">'
        '<ellipse cx="10" cy="9" rx="9" ry="6" fill="#000" opacity=".12"/>'
        '<path d="M-10,4 Q-12,-6 -2,-8 Q8,-12 13,-3 Q16,4 8,7 Q-4,10 -10,4 Z" fill="#9CA3AF" stroke="#4B5563" stroke-width="1.6"/>'
        '<path d="M-4,-2 Q2,-6 8,-3" fill="none" stroke="#D1D5DB" stroke-width="1.6" stroke-linecap="round"/>'
        '<path d="M-6,2 Q0,4 4,3" fill="none" stroke="#6B7280" stroke-width="1.2" stroke-linecap="round" opacity=".6"/>'
        '</g>'
    )
parts.append(rock_cluster(795, 78, 0.85))
parts.append(rock_cluster(370, 460, 0.9))
parts.append(rock_cluster(50, 250, 0.8))

def grass_tuft(cx, cy, scale=1.0):
    s = scale
    return (
        f'<g transform="translate({cx},{cy}) scale({s})" fill="none" stroke="#4a7c2e" stroke-width="2" stroke-linecap="round">'
        '<path d="M-6,6 Q-7,-4 -3,-9"/>'
        '<path d="M0,7 Q0,-6 0,-11"/>'
        '<path d="M6,6 Q7,-4 3,-9"/>'
        '</g>'
    )
tuft_positions = [(230,220),(480,250),(300,340),(600,230),(140,150),(520,150),(700,380),(260,80)]
for (tx, ty) in tuft_positions:
    parts.append(grass_tuft(tx, ty, 1.1))

parts.append('<g stroke-linecap="round" fill="none">'
    '<path d="M400,472 L400,430" stroke="#B8935A" stroke-width="32"/>'
    '<path d="M400,430 Q290,398 160,360" stroke="#B8935A" stroke-width="32"/>'
    '<path d="M400,430 Q408,288 416,160" stroke="#B8935A" stroke-width="32"/>'
    '<path d="M400,430 Q542,388 640,310" stroke="#B8935A" stroke-width="32"/>'
    '<path d="M400,472 L400,430" stroke="#E4C48A" stroke-width="24"/>'
    '<path d="M400,430 Q290,398 160,360" stroke="#E4C48A" stroke-width="24"/>'
    '<path d="M400,430 Q408,288 416,160" stroke="#E4C48A" stroke-width="24"/>'
    '<path d="M400,430 Q542,388 640,310" stroke="#E4C48A" stroke-width="24"/>'
    '</g>')

stone_dots = []
for pt in [(388,455),(412,450),(392,440),(300,405),(250,388),(200,372),(322,300),(370,220),(400,175),(460,405),(520,390),(590,340)]:
    stone_dots.append(f'<circle cx="{pt[0]}" cy="{pt[1]}" r="2.6" fill="#8a6b45" opacity=".55"/>')
parts.append('<g>' + ''.join(stone_dots) + '</g>')

parts.append('<circle cx="400" cy="430" r="10" fill="#E4C48A" stroke="#8a6b45" stroke-width="3"/>')

def pine_tree(cx, cy):
    return (
        f'<g transform="translate({cx},{cy})">'
        '<ellipse cx="0" cy="20" rx="10" ry="3" fill="#000" opacity=".15"/>'
        '<rect x="-2.5" y="12" width="5" height="9" fill="#5D4037"/>'
        '<path d="M0,-17 L11,7 L-11,7 Z" fill="#2E7D32" stroke="#1B5E20" stroke-width="1.6" stroke-linejoin="round"/>'
        '<path d="M0,-6 L9,13 L-9,13 Z" fill="#388E3C" stroke="#1B5E20" stroke-width="1.6" stroke-linejoin="round"/>'
        '</g>'
    )
tree_positions = [(52,68),(80,52),(68,96),(28,48),(56,462),(82,446),(34,472),(758,430),(732,452),(770,470)]
for (x,y) in tree_positions:
    parts.append(pine_tree(x, y))

parts.append('<g transform="translate(400,495)">'
    '<rect x="-40" y="-72" width="11" height="72" fill="#C0392B" stroke="#7F1D1D" stroke-width="2"/>'
    '<rect x="29" y="-72" width="11" height="72" fill="#C0392B" stroke="#7F1D1D" stroke-width="2"/>'
    '<rect x="-45" y="-48" width="90" height="9" fill="#C0392B" stroke="#7F1D1D" stroke-width="2"/>'
    '<rect x="-54" y="-70" width="108" height="11" rx="3" fill="#9C2B1E" stroke="#7F1D1D" stroke-width="2"/>'
    '<rect x="-60" y="-61" width="120" height="6" fill="#C0392B" stroke="#7F1D1D" stroke-width="1.5"/>'
    '</g>')

def truck(cx, cy, awning):
    return (
        f'<g class="map-truck" transform="translate({cx},{cy})">'
        '<ellipse cx="0" cy="26" rx="36" ry="6" fill="#000" opacity=".18"/>'
        '<g class="truck-smoke"><circle cx="14" cy="-30" r="5" fill="#fff" opacity=".55"/><circle cx="20" cy="-40" r="6" fill="#fff" opacity=".4"/><circle cx="12" cy="-48" r="7" fill="#fff" opacity=".28"/></g>'
        '<rect x="-32" y="-14" width="64" height="26" rx="3" fill="#E8E4DA" stroke="#111827" stroke-width="2"/>'
        '<rect x="-32" y="-24" width="20" height="18" rx="2" fill="#D8D2C4" stroke="#111827" stroke-width="2"/>'
        '<rect x="-28" y="-21" width="12" height="10" rx="1" fill="#BEE3F8" stroke="#111827" stroke-width="1.4"/>'
        f'<rect x="0" y="-21" width="30" height="7" fill="{awning}" stroke="#111827" stroke-width="1.6"/>'
        '<path d="M0,-14 l6,6 l6,-6 l6,6 l6,-6 l6,6" fill="none" stroke="#111827" stroke-width="1.4"/>'
        '<rect x="2" y="-11" width="26" height="13" rx="1" fill="#3f2717" stroke="#111827" stroke-width="1.6"/>'
        '<circle cx="-18" cy="13" r="6" fill="#1c1208" stroke="#000" stroke-width="1"/><circle cx="-18" cy="13" r="2" fill="#6B7280"/>'
        '<circle cx="18" cy="13" r="6" fill="#1c1208" stroke="#000" stroke-width="1"/><circle cx="18" cy="13" r="2" fill="#6B7280"/>'
        '</g>'
    )
parts.append(truck(160, 360, '#EF4444'))
parts.append(truck(416, 160, '#B45309'))
parts.append(truck(640, 310, '#6D28D9'))

parts.append('<g transform="translate(230,455) scale(1.3)">'
    '<ellipse cx="0" cy="17" rx="15" ry="3.5" fill="#000" opacity=".18"/>'
    '<path d="M-9,-16 L-14,-28 L-4,-19 Z" fill="#FFDE00" stroke="#1a1a1a" stroke-width="1"/>'
    '<path d="M9,-16 L14,-28 L4,-19 Z" fill="#FFDE00" stroke="#1a1a1a" stroke-width="1"/>'
    '<path d="M-11,-27 L-14,-28 L-11,-23 Z" fill="#1a1a1a"/>'
    '<path d="M11,-27 L14,-28 L11,-23 Z" fill="#1a1a1a"/>'
    '<ellipse cx="0" cy="-10" rx="13" ry="11" fill="#FFDE00" stroke="#1a1a1a" stroke-width="1.3"/>'
    '<ellipse cx="0" cy="6" rx="15" ry="12" fill="#FFDE00" stroke="#1a1a1a" stroke-width="1.3"/>'
    '<circle cx="-5" cy="-11" r="1.6" fill="#1a1a1a"/><circle cx="5" cy="-11" r="1.6" fill="#1a1a1a"/>'
    '<ellipse cx="-9" cy="-6" rx="2.6" ry="2" fill="#EE1515"/><ellipse cx="9" cy="-6" rx="2.6" ry="2" fill="#EE1515"/>'
    '<path d="M-15,4 Q-24,-2 -20,-14 Q-16,-8 -13,2 Z" fill="#FFDE00" stroke="#1a1a1a" stroke-width="1.2"/>'
    '<path d="M-6,16 L-9,22 L-4,22 Z" fill="#1a1a1a"/><path d="M6,16 L9,22 L4,22 Z" fill="#1a1a1a"/>'
    '</g>')

parts.append('</svg>')
content = '\n'.join(parts) + '\n'
with open('town_map_svg.txt', 'w', encoding='utf-8') as f:
    f.write(content)
print('bytes:', len(content))
