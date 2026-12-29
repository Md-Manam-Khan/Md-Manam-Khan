from pathlib import Path

COLORS = {
    "Codeforces": "#3b82f6",
    "CodeChef": "#f59e0b",
    "LeetCode": "#facc15",
    "Beecrowd": "#a855f7",
    "Contests": "#ef4444",
    "HackerRank": "#22c55e",
    "CSES": "#06b6d4",
}
CODE = {".cpp", ".c", ".java", ".py"}

counts = {}
for site in COLORS:
    files = Path("archive", site).rglob("*")
    counts[site] = sum(f.suffix.lower() in CODE for f in files)

total = sum(counts.values())
biggest = max(counts.values()) or 1

svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="495" height="270" '
       'font-family="Segoe UI, sans-serif" font-size="13">',
       '<rect width="495" height="270" rx="5" fill="#1a1b27" stroke="#e4e2e2"/>',
       f'<text x="25" y="35" font-size="18" fill="#70a5fd">Solutions Archived: {total}</text>']

y = 65
for site, n in sorted(counts.items(), key=lambda item: item[1], reverse=True):
    width = n / biggest * 300
    color = COLORS[site]
    svg.append(f'<text x="25" y="{y + 10}" fill="{color}">{site}</text>')
    svg.append(f'<rect x="120" y="{y}" width="{width}" height="12" rx="3" fill="{color}"/>')
    svg.append(f'<text x="{128 + width}" y="{y + 11}" fill="{color}">{n}</text>')
    y += 28

svg.append('</svg>')
Path("assets").mkdir(exist_ok=True)
Path("assets/solved-stats.svg").write_text("\n".join(svg))
