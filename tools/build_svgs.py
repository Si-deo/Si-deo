import json
import math
import os
import re
import subprocess
import tempfile
from collections import deque
from xml.sax.saxutils import escape

OUT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
ASSETS = os.path.join(OUT, "assets")
os.makedirs(ASSETS, exist_ok=True)
os.makedirs(os.path.join(OUT, ".github", "workflows"), exist_ok=True)

FONT = "'Fira Code','JetBrains Mono',Consolas,Menlo,'Courier New',monospace"
BG, BG2 = "#0d0b16", "#15122a"
PUR, LIL, CYA = "#8A2BE2", "#b47cff", "#19e3e6"
DIM, INK, GRN, PINK, AMB, SKY = "#7b7399", "#e8e4f5", "#4ade80", "#ff2bd6", "#f59e0b", "#38bdf8"
NB = "\u00a0"


def write_text(path, txt):
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(txt)


def nb(s):
    return escape(s).replace(" ", NB)


def text_run(x, y, s, fill, cw):
    if not s:
        return ""
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{fill}" textLength="{len(s) * cw:.1f}" lengthAdjust="spacing">{nb(s)}</text>'


def prompt_spans(x, y, user, host, cmd, cw):
    parts = [
        (user, LIL),
        ("@", DIM),
        (host, CYA),
        (":~$ ", DIM),
        (cmd, INK),
    ]
    out = []
    cx = x
    for txt, col in parts:
        if txt:
            out.append(text_run(cx, y, txt, col, cw))
            cx += len(txt) * cw
    return "".join(out), cx


# ------------------------------------------------------------------ HEADER
def header():
    W, H = 1000, 226
    ax = 200
    pts = []
    for x in range(0, W + 1, 2):
        env = 0.5 + 0.5 * math.sin(x / 140 + 1.0)
        y = ax - 15 * env * math.sin(x / 11.5) - 2.5 * env * math.sin(x / 3.1)
        pts.append(f"{x},{y:.1f}")
    d = "M" + " L".join(pts)

    banner = [
        r" ____   ___ __   __    _       ____  _____   ___  ",
        r"/ ___| |_ _|\ \ / /   / \     |  _ \| ____| / _ \ ",
        r"\___ \  | |  \ V /   / _ \    | | | |  _|  | | | |",
        r" ___) | | |   | |   / ___ \   | |_| | |___ | |_| |",
        r"|____/ |___|  |_|  /_/   \_\  |____/|_____| \___/ ",
    ]
    b_cw = 11.2
    b_w = len(banner[0]) * b_cw
    b_x = (W - b_w) / 2.0

    def banner_lines(fill):
        return "".join(
            f'<text x="{b_x:.1f}" y="{33.0 + i * 18.0:.1f}" fill="{fill}" textLength="{b_w:.1f}" lengthAdjust="spacing">{nb(line)}</text>'
            for i, line in enumerate(banner)
        )

    sub = "BSc.CSIT · AI · SOFTWARE & CYBERSECURITY"
    sub_cw = 9.0
    sub_w = len(sub) * sub_cw
    sub_x = (W - sub_w) / 2.0

    bar = '[?] Google Me: "Siya Deo"  |  siyadeo.vercel.app'
    bar_cw = 7.4
    bar_w = len(bar) * bar_cw
    box_w = bar_w + 36.0
    box_x = (W - box_w) / 2.0
    bar_x = box_x + 18.0
    cur_x = bar_x + bar_w + 5.0

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Siya Deo — BSc.CSIT, AI, Software and Cybersecurity. Google Me: Siya Deo.">
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0d0b16"/><stop offset="1" stop-color="#141029"/></linearGradient>
  <linearGradient id="gn" x1="0" x2="1"><stop offset="0" stop-color="{LIL}"/><stop offset="1" stop-color="{CYA}"/></linearGradient>
  <linearGradient id="bd" x1="0" x2="1"><stop offset="0" stop-color="{PUR}"/><stop offset="1" stop-color="{CYA}"/></linearGradient>
  <linearGradient id="sc" x1="0" x2="1"><stop offset="0" stop-color="{CYA}" stop-opacity="0"/><stop offset="1" stop-color="{CYA}" stop-opacity=".13"/></linearGradient>
  <pattern id="g" width="50" height="40" patternUnits="userSpaceOnUse"><path d="M50 0H0V40" fill="none" stroke="#2a2346" stroke-width="1"/></pattern>
  <filter id="gl" x="-5%" y="-60%" width="110%" height="220%"><feGaussianBlur stdDeviation="3"/></filter>
  <clipPath id="frame"><rect width="{W}" height="{H}" rx="14"/></clipPath>
  <style>@keyframes blink{{0%,49%{{opacity:1}}50%,100%{{opacity:0}}}} .cur{{animation:blink 1s steps(1) infinite}}</style>
</defs>
<g clip-path="url(#frame)" font-family="{FONT}">
  <rect width="{W}" height="{H}" fill="url(#bg)"/>
  <rect width="{W}" height="{H}" fill="url(#g)" opacity=".5"/>

  <!-- Glitch ASCII Banner -->
  <g opacity="0"><g font-size="18" font-weight="700">{banner_lines(CYA)}</g><animate attributeName="opacity" values="0;0;.75;0;.75;0;0" keyTimes="0;.88;.89;.91;.92;.94;1" dur="7s" repeatCount="indefinite"/><animateTransform attributeName="transform" type="translate" values="0 0;0 0;-5 0;3 -1;-3 1;0 0;0 0" keyTimes="0;.88;.89;.91;.92;.94;1" dur="7s" repeatCount="indefinite"/></g>
  <g opacity="0"><g font-size="18" font-weight="700">{banner_lines(PINK)}</g><animate attributeName="opacity" values="0;0;.7;0;.7;0;0" keyTimes="0;.88;.89;.91;.92;.94;1" dur="7s" repeatCount="indefinite"/><animateTransform attributeName="transform" type="translate" values="0 0;0 0;5 0;-3 1;3 -1;0 0;0 0" keyTimes="0;.88;.89;.91;.92;.94;1" dur="7s" repeatCount="indefinite"/></g>
  <g font-size="18" font-weight="700">{banner_lines("url(#gn)")}</g>

  <!-- Role Subtitle -->
  <text x="{sub_x:.1f}" y="133" font-size="14" font-weight="700" fill="{INK}" textLength="{sub_w:.1f}" lengthAdjust="spacing">{nb(sub)}</text>

  <!-- Google Me bar -->
  <rect x="{box_x:.1f}" y="146" width="{box_w:.1f}" height="27" rx="4" fill="#090714" stroke="url(#bd)" stroke-width="1.1" stroke-dasharray="6 2"/>
  <text x="{bar_x:.1f}" y="164" font-size="12" fill="{CYA}" textLength="{bar_w:.1f}" lengthAdjust="spacing">{nb(bar)}</text>
  <rect class="cur" x="{cur_x:.1f}" y="153" width="6.5" height="13" fill="{CYA}"/>

  <!-- Oscilloscope signal trace -->
  <path d="{d}" fill="none" stroke="{CYA}" stroke-opacity=".22" stroke-width="1.5"/>
  <path d="{d}" pathLength="1" fill="none" stroke="{CYA}" stroke-width="4" stroke-linecap="round" stroke-dasharray="0.16 0.84" filter="url(#gl)" opacity=".85">
    <animate attributeName="stroke-dashoffset" from="0" to="-1" dur="5s" repeatCount="indefinite"/>
  </path>
  <path d="{d}" pathLength="1" fill="none" stroke="#c9fbff" stroke-width="1.6" stroke-linecap="round" stroke-dasharray="0.16 0.84">
    <animate attributeName="stroke-dashoffset" from="0" to="-1" dur="5s" repeatCount="indefinite"/>
  </path>

  <!-- Scan sweep -->
  <rect x="-70" y="0" width="70" height="{H}" fill="url(#sc)">
    <animateTransform attributeName="transform" type="translate" from="0 0" to="{W + 70} 0" dur="7s" repeatCount="indefinite"/>
  </rect>
</g>
<rect x=".75" y=".75" width="{W - 1.5}" height="{H - 1.5}" rx="14" fill="none" stroke="url(#bd)" stroke-width="1.5"/>
</svg>'''


# ------------------------------------------------------------------ DIVIDER
def wave_open(y, amp, period, width):
    h = period / 2
    n = int(width / h) + 3
    d = f"M0 {y} Q {h / 2:g} {y - 2 * amp:g} {h:g} {y}"
    for k in range(2, n + 1):
        d += f" T {k * h:g} {y}"
    return d, n * h


def divider():
    W, H = 1000, 26
    d1, _ = wave_open(13, 5, 100, W + 250)
    d2, _ = wave_open(13, 3.5, 160, W + 360)
    tag = "[--0x51YA--]"
    tw = len(tag) * 6.2
    bw = tw + 16.0
    bx = (W - bw) / 2.0
    tx = bx + 8.0
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="presentation" aria-hidden="true">
<defs>
  <linearGradient id="s" x1="0" x2="1"><stop offset="0" stop-color="{PUR}"/><stop offset="0.5" stop-color="{LIL}"/><stop offset="1" stop-color="{CYA}"/></linearGradient>
  <linearGradient id="f" x1="0" x2="1"><stop offset="0" stop-color="#000"/><stop offset=".14" stop-color="#fff"/><stop offset=".86" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient>
  <mask id="m"><rect width="{W}" height="{H}" fill="url(#f)"/></mask>
</defs>
<g mask="url(#m)" fill="none" stroke-linecap="round">
  <line x1="0" y1="13" x2="{W}" y2="13" stroke="#2a2346" stroke-width="1" stroke-dasharray="4 6"/>
  <path d="{d2}" stroke="{PUR}" stroke-width="1.3" opacity=".6">
    <animateTransform attributeName="transform" type="translate" from="0 0" to="-160 0" dur="7s" repeatCount="indefinite"/>
  </path>
  <path d="{d1}" stroke="url(#s)" stroke-width="1.6">
    <animateTransform attributeName="transform" type="translate" from="0 0" to="-100 0" dur="3.5s" repeatCount="indefinite"/>
  </path>
</g>
<rect x="{bx:.1f}" y="4" width="{bw:.1f}" height="18" rx="4" fill="{BG}" stroke="{PUR}" stroke-width="0.9" stroke-opacity="0.7"/>
<text x="{tx:.1f}" y="16.5" font-family="{FONT}" font-size="10.2" fill="{CYA}" textLength="{tw:.1f}" lengthAdjust="spacing">{tag}
  <animate attributeName="opacity" values="1;0.45;1" dur="2.5s" repeatCount="indefinite"/>
</text>
</svg>'''


# --------------------------------------------------------------- ASCII FACE
def sample_image_grid(image_path, cols=66, rows=37):
    with tempfile.NamedTemporaryFile(suffix=".json", delete=False) as tf:
        tmp_json = tf.name
    ps = f'''
Add-Type -AssemblyName System.Drawing
$bmp = New-Object System.Drawing.Bitmap('{image_path.replace("'", "''")}')
$cols = {cols}; $rows = {rows}
$cw = 6.0; $lh = 11.4
$dispW = 64 * $cw
$scale = $dispW / $bmp.Width
$offsetX = (($cols * $cw) - $dispW) / 2.0
$offsetY = -8.0
$sb = New-Object System.Text.StringBuilder
[void]$sb.Append('[')
for ($r = 0; $r -lt $rows; $r++) {{
  if ($r -gt 0) {{ [void]$sb.Append(',') }}
  [void]$sb.Append('[')
  for ($c = 0; $c -lt $cols; $c++) {{
    if ($c -gt 0) {{ [void]$sb.Append(',') }}
    $xStart = [int][Math]::Floor((($c * $cw) - $offsetX) / $scale)
    $xEnd   = [int][Math]::Ceiling(((($c + 1) * $cw) - $offsetX) / $scale)
    $yStart = [int][Math]::Floor((($r * $lh) - $offsetY) / $scale)
    $yEnd   = [int][Math]::Ceiling(((($r + 1) * $lh) - $offsetY) / $scale)
    $sr = 0; $sg = 0; $sb2 = 0; $fgCnt = 0; $totCnt = 0
    for ($yy = $yStart; $yy -lt $yEnd; $yy += 2) {{
      for ($xx = $xStart; $xx -lt $xEnd; $xx += 2) {{
        $totCnt++
        if ($xx -ge 0 -and $xx -lt $bmp.Width -and $yy -ge 0 -and $yy -lt $bmp.Height) {{
          $p = $bmp.GetPixel($xx, $yy)
          $mx = [Math]::Max($p.R, [Math]::Max($p.G, $p.B))
          $mn = [Math]::Min($p.R, [Math]::Min($p.G, $p.B))
          $isBg = ($p.R -gt 222 -and $p.G -gt 222 -and $p.B -gt 222 -and ($mx - $mn) -lt 28)
          if (-not $isBg) {{
            $sr += $p.R; $sg += $p.G; $sb2 += $p.B; $fgCnt++
          }}
        }}
      }}
    }}
    if ($totCnt -eq 0 -or $fgCnt -eq 0) {{
      [void]$sb.Append('[0,0,0,0]')
    }} else {{
      $cov = [Math]::Round($fgCnt / $totCnt, 3)
      $rr = [int]($sr / $fgCnt); $gg = [int]($sg / $fgCnt); $bb = [int]($sb2 / $fgCnt)
      [void]$sb.Append("[$rr,$gg,$bb,$cov]")
    }}
  }}
  [void]$sb.Append(']')
}}
[void]$sb.Append(']')
$bmp.Dispose()
[System.IO.File]::WriteAllText('{tmp_json.replace("'", "''")}', $sb.ToString())
'''
    try:
        subprocess.run(["powershell", "-NoProfile", "-Command", ps], check=True)
        with open(tmp_json, encoding="utf-8") as f:
            return json.load(f)
    finally:
        if os.path.exists(tmp_json):
            os.remove(tmp_json)


def quant24(v):
    q = int(round(max(0, min(255, v)) / 24.0) * 24)
    return min(255, q)


def build_portrait_lines(image_path):
    grid = sample_image_grid(image_path, cols=66, rows=37)
    rows, cols = len(grid), len(grid[0])

    # Remove tiny isolated foreground speckles connected to background
    fg = [[grid[r][c][3] >= 0.36 for c in range(cols)] for r in range(rows)]
    # Keep largest connected component
    vis = [[False] * cols for _ in range(rows)]
    best_comp = []
    for r in range(rows):
        for c in range(cols):
            if fg[r][c] and not vis[r][c]:
                comp = []
                q = deque([(r, c)])
                vis[r][c] = True
                while q:
                    cr, cc = q.popleft()
                    comp.append((cr, cc))
                    for dr in (-1, 0, 1):
                        for dc in (-1, 0, 1):
                            nr, nc = cr + dr, cc + dc
                            if 0 <= nr < rows and 0 <= nc < cols and fg[nr][nc] and not vis[nr][nc]:
                                vis[nr][nc] = True
                                q.append((nr, nc))
                if len(comp) > len(best_comp):
                    best_comp = comp
    keep = set(best_comp)

    ramp = " ,:;+=*#%@MW"
    svg_lines = []
    for r in range(rows):
        y = 59.4 + r * 11.4
        runs = []
        cur_col = None
        cur_x = 0.0
        cur_txt = []

        for c in range(cols):
            if (r, c) not in keep:
                if cur_txt:
                    runs.append((cur_x, cur_col, "".join(cur_txt)))
                    cur_txt = []
                    cur_col = None
                continue

            R, G, B, cov = grid[r][c]
            edge = min(1.0, (cov - 0.25) / 0.75)

            # Luminance with subtle contrast stretch so eyes/features pop
            lum_raw = (0.299 * R + 0.587 * G + 0.114 * B) / 255.0
            lum = max(0.0, min(1.0, (lum_raw - 0.04) / 0.92))
            lum = (lum ** 0.92) * edge

            # Subtle cyber-indigo lift on very dark regions (hair/blazer)
            if lum_raw < 0.28:
                sr = R * 0.72 + 28
                sg = G * 0.70 + 24
                sb = B * 0.85 + 54
            else:
                sr = R * edge + 18 * (1 - edge)
                sg = G * edge + 16 * (1 - edge)
                sb = B * edge + 36 * (1 - edge)

            # Slight brightness boost on bright shirt/collar highlights
            if lum_raw > 0.68 and (max(R, G, B) - min(R, G, B)) < 35:
                sr = min(255, sr * 1.08)
                sg = min(255, sg * 1.08)
                sb = min(255, sb * 1.12)

            idx = min(len(ramp) - 1, max(1, int(lum * (len(ramp) - 1) + 0.5)))
            ch = ramp[idx]
            col_hex = f"#{quant24(sr):02x}{quant24(sg):02x}{quant24(sb):02x}"
            if col_hex == "#000000":
                col_hex = "#181830"

            x = 24.0 + c * 6.0
            if col_hex == cur_col:
                cur_txt.append(ch)
            else:
                if cur_txt:
                    runs.append((cur_x, cur_col, "".join(cur_txt)))
                cur_col = col_hex
                cur_x = x
                cur_txt = [ch]

        if cur_txt:
            runs.append((cur_x, cur_col, "".join(cur_txt)))

        if runs:
            tspans = "".join(
                f'<tspan x="{rx:.1f}" fill="{rc}" textLength="{len(rt) * 6.0:.1f}" lengthAdjust="spacing">{escape(rt)}</tspan>'
                for rx, rc, rt in runs
            )
            svg_lines.append(f'  <text y="{y:.1f}">{tspans}</text>')
    return "\n".join(svg_lines)


def ascii_face(image_path):
    W, H = 900, 516
    portrait = build_portrait_lines(image_path)

    hx = 466.0
    hcw = 7.0
    hdr = [
        ("+--[ ", CYA),
        ("siya@nepal", LIL),
        (" // ", DIM),
        ("PROFILE_DOSSIER", INK),
        (" ]--+", CYA),
    ]
    hdr_parts = []
    cx = hx
    for txt, col in hdr:
        hdr_parts.append(text_run(cx, 36.0, txt, col, hcw))
        cx += len(txt) * hcw
    hdr_svg = "".join(hdr_parts)

    cw = 6.9
    vx = hx + 14 * cw  # 562.6
    rows = [
        (62,  "| Name      : ", "Siya Deo", INK),
        (82,  "| Origin    : ", "Kathmandu, Nepal", INK),
        (102, "| Degree    : ", "BSc.CSIT · Comp. Science & IT", CYA),
        (122, "| Campus    : ", "Ambition Guru College (RJU)", INK),
        (142, "| Academics : ", "XII: 3.6 GPA (Prasadi) | X: 3.5", GRN),
        (160, "+--------------------------------------------------+", None, "#3a3160"),
        (176, "| Focus     : ", "AI · Python · Web · Cybersecurity", LIL),
        (196, "| Code      : ", "Python · C · Java · HTML5/CSS3/JS", INK),
        (216, "| CS / Data : ", "DSA · OOP · SQL · SQLite · File IO", INK),
        (236, "| AI & Sec  : ", "AI w/ Python · ML · Cybersec · Prompt", INK),
        (256, "| Tools     : ", "VS Code · MS Office · G-Workspace · Canva", INK),
        (274, "+--------------------------------------------------+", None, "#3a3160"),
        (290, "| Projects  : ", "Portfolio · Student Mgmt · Quiz App", CYA),
        (310, "| Honors    : ", "1st Flower Day · Cyber & AI Certs", AMB),
        (330, "| Spoken    : ", "English · Nepali · Maithili · Hindi", INK),
        (350, "| Portal    : ", "siyadeo.vercel.app", LIL),
    ]
    dossier_parts = []
    for y, k, v, vc in rows:
        if v is None:
            dossier_parts.append(text_run(hx, y, k, vc, cw))
        else:
            dossier_parts.append(text_run(hx, y, k, LIL, cw))
            dossier_parts.append(text_run(vx, y, v, vc, cw))

    p_svg, p_end = prompt_spans(hx, 400.0, "siya", "nepal", "", cw)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="ASCII portrait and profile dossier of Siya Deo">
<defs>
  <linearGradient id="bd" x1="0" x2="1"><stop offset="0" stop-color="{PUR}"/><stop offset="1" stop-color="{CYA}"/></linearGradient>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0d0b16"/><stop offset="1" stop-color="#141029"/></linearGradient>
  <linearGradient id="scan" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="{CYA}" stop-opacity="0"/>
    <stop offset="50%" stop-color="{CYA}" stop-opacity="0.16"/>
    <stop offset="100%" stop-color="{CYA}" stop-opacity="0"/>
  </linearGradient>
  <clipPath id="win"><rect width="{W}" height="{H}" rx="14"/></clipPath>
  <clipPath id="facebox"><rect x="16" y="14" width="414" height="488" rx="8"/></clipPath>
  <style>@keyframes blink{{0%,49%{{opacity:1}}50%,100%{{opacity:0}}}} .cur{{animation:blink 1s steps(1) infinite}}</style>
</defs>
<g clip-path="url(#win)" font-family="{FONT}">
  <rect width="{W}" height="{H}" fill="url(#bg)"/>

  <!-- Portrait ASCII HUD Frame -->
  <rect x="16" y="14" width="414" height="488" rx="8" fill="#090714" stroke="{PUR}" stroke-width="1" stroke-opacity="0.4"/>
  <text x="26" y="31" font-size="10" fill="{CYA}" opacity="0.8">+--[ CAM_01 // FACIAL_ID ]---------------------+</text>

  <g clip-path="url(#facebox)">
    <g font-size="9.8">
{portrait}
    </g>
    <rect x="16" y="14" width="414" height="34" fill="url(#scan)">
      <animateTransform attributeName="transform" type="translate" from="0 -40" to="0 495" dur="5.5s" repeatCount="indefinite"/>
    </rect>
  </g>

  <text x="26" y="492" font-size="10" fill="{GRN}" opacity="0.85">+--[ VERIFIED // 27.71N 85.32E ]----------------+</text>

  <!-- Center Divider -->
  <line x1="448" y1="16" x2="448" y2="500" stroke="url(#bd)" stroke-width="1" stroke-dasharray="4 4" opacity="0.45"/>

  <!-- Right Panel Dossier -->
  <g font-size="11.5" font-weight="700">{hdr_svg}</g>
  <g font-size="11.4">{"".join(dossier_parts)}</g>
  <g font-size="11.4">{p_svg}</g>
  <rect class="cur" x="{p_end + 2.0:.1f}" y="389.0" width="7.5" height="14" fill="{CYA}"/>
</g>
<rect x=".75" y=".75" width="{W - 1.5}" height="{H - 1.5}" rx="14" fill="none" stroke="url(#bd)" stroke-width="1.5"/>
</svg>'''


# ---------------------------------------------------------------- TERMINAL
def json_segs(line):
    segs = []
    for m in re.finditer(r'"[^"]*"|[^"]+', line):
        tok = m.group(0)
        if tok.startswith('"'):
            col = CYA if line[m.end():m.end() + 1] == ":" else "#d9c2ff"
        else:
            col = DIM
        segs.append((tok, col))
    return segs


def terminal():
    cw, fs, lh = 8.4, 14, 23
    W, x0, top = 900, 30, 40
    yf = top + 38

    def prompt(cmd):
        return [("siya", LIL), ("@", DIM), ("nepal", CYA), (":~$ ", DIM), (cmd, INK)]

    JSON = [
        "{",
        '  "studying":  "BSc.CSIT @ Ambition Guru College (RJU)",',
        '  "based_in":  "Kathmandu, Nepal",',
        '  "building":  ["Python utilities", "responsive web UIs", "CLI tools"],',
        '  "exploring": ["Artificial Intelligence", "Cybersecurity", "DSA"],',
        '  "off_duty":  ["reading books", "creative design", "competitions"],',
        '  "languages": ["English", "Nepali", "Maithili", "Hindi"],',
        '  "open_to":   ["internships", "learning", "collabs"]',
        "}",
    ]
    dirs = ["personal-portfolio", "student-mgmt-sys", "calculator-quiz-app"]
    ok = lambda msg: [("[", DIM), ("  OK  ", GRN), ("] ", DIM), (msg, INK)]

    L = [
        (prompt("whoami"), "cmd"),
        ([("Siya Deo: BSc.CSIT student, builder, perpetual learner", INK)], "out"),
        ([], "blank"),
        (prompt("cat about.json"), "cmd"),
    ]
    L += [(json_segs(j), "out") for j in JSON]
    L += [
        ([], "blank"),
        (prompt("ls ~/projects"), "cmd"),
        ([(d + "/  ", CYA) for d in dirs], "out"),
        ([], "blank"),
        (prompt("./start_transmission.sh"), "cmd"),
        (ok("uplink established"), "out"),
        (ok("portal online: siyadeo.vercel.app/#contact"), "out"),
        (prompt(""), "cursor"),
    ]

    t, tl = 0.8, []
    for segs, kind in L:
        n = sum(len(s) for s, _ in segs) + (1 if kind == "cursor" else 0)
        if kind == "blank":
            t += 0.15
            tl.append(None)
            continue
        ct = 0.05 if kind in ("cmd", "cursor") else 0.007
        tl.append((t, ct, n))
        t += n * ct + (0.55 if kind == "cmd" else 0.12)
    T = t + 6

    H = yf + (len(L) - 1) * lh + 34
    defs, body = [], []
    for i, ((segs, kind), info) in enumerate(zip(L, tl)):
        if info is None:
            continue
        start, ct, n = info
        y = yf + i * lh
        kts = ["0"] + [f"{(start + k * ct) / T:.6f}" for k in range(n)]
        vals = ["0"] + [f"{(k + 1) * cw:.1f}" for k in range(n)]
        defs.append(
            f'<clipPath id="c{i}"><rect x="{x0}" y="{y - fs}" width="0" height="{lh}">'
            f'<animate attributeName="width" dur="{T:.2f}s" repeatCount="indefinite" calcMode="discrete" '
            f'keyTimes="{";".join(kts)}" values="{";".join(vals)}"/></rect></clipPath>'
        )
        x = x0
        parts = []
        for s, col in segs:
            if not s:
                continue
            tl_attr = f' textLength="{len(s) * cw:.1f}" lengthAdjust="spacing"' if len(s) > 1 else ""
            parts.append(f'<text x="{x:.1f}" y="{y}" fill="{col}"{tl_attr}>{nb(s)}</text>')
            x += len(s) * cw
        if kind == "cursor":
            parts.append(f'<rect class="cur" x="{x:.1f}" y="{y - fs + 2}" width="8" height="17" fill="{CYA}"/>')
        body.append(f'<g clip-path="url(#c{i})">{"".join(parts)}</g>')

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Terminal session: whoami, cat about.json, ls projects, start_transmission">
<defs>
  <linearGradient id="bd" x1="0" x2="1"><stop offset="0" stop-color="{PUR}"/><stop offset="1" stop-color="{CYA}"/></linearGradient>
  <clipPath id="win"><rect width="{W}" height="{H}" rx="12"/></clipPath>
  {"".join(defs)}
  <style>@keyframes blink{{0%,49%{{opacity:1}}50%,100%{{opacity:0}}}} .cur{{animation:blink 1s steps(1) infinite}}</style>
</defs>
<g clip-path="url(#win)" font-family="{FONT}" font-size="{fs}">
  <rect width="{W}" height="{H}" fill="{BG}"/>
  <rect width="{W}" height="{top}" fill="{BG2}"/>
  <circle cx="24" cy="20" r="6" fill="#ff5f57" opacity=".85"/><circle cx="44" cy="20" r="6" fill="#febc2e" opacity=".85"/><circle cx="64" cy="20" r="6" fill="#28c840" opacity=".85"/>
  <text x="{W / 2}" y="25" text-anchor="middle" font-size="12" fill="{DIM}">siya@nepal: ~</text>
  {"".join(body)}
</g>
<rect x=".75" y=".75" width="{W - 1.5}" height="{H - 1.5}" rx="12" fill="none" stroke="url(#bd)" stroke-width="1.5"/>
</svg>'''


# ------------------------------------------------------------------- STACK
def stack():
    W, H = 900, 440
    wd = 21
    top_pins = "".join("╷" if (3 <= i <= wd - 4 and i % 2 == 1) else " " for i in range(wd))
    top_b = "".join("┴" if (3 <= i <= wd - 4 and i % 2 == 1) else "─" for i in range(wd))
    bot_b = "".join("┬" if (3 <= i <= wd - 4 and i % 2 == 1) else "─" for i in range(wd))
    bot_pins = "".join("╵" if (3 <= i <= wd - 4 and i % 2 == 1) else " " for i in range(wd))
    row = lambda s: "──┤" + s.center(wd) + "├──"
    chip = [
        ("   " + top_pins + "   ", CYA),
        ("  ┌" + top_b + "┐  ", LIL),
        (row(""), PUR),
        (row("S I Y A   D E O"), INK),
        (row("░▒▓█ 0x51YA █▓▒░"), CYA),
        (row("BSc.CSIT · RJU"), LIL),
        (row("AI · WEB · CYBER"), GRN),
        (row(""), PUR),
        ("  └" + bot_b + "┘  ", LIL),
        ("   " + bot_pins + "   ", CYA),
    ]
    chip_svg = "".join(
        text_run(40.0, 112.0 + i * 19.5, txt, col, 8.2) for i, (txt, col) in enumerate(chip)
    )

    skills = [
        ("[LANGUAGES]", " :: Python, C, Java (basics)", LIL, 85),
        ("[WEB & FRONTEND]", " :: HTML5, CSS3, JavaScript, Responsive", CYA, 88),
        ("[CS & DATABASE]", " :: DSA, OOP, SQL, SQLite, File Handling", PINK, 82),
        ("[AI & PROMPTING]", " :: AI with Python, ML Basics, AI Tools", GRN, 80),
        ("[CYBERSECURITY]", " :: Cybersec Fundamentals, Safe Practices", AMB, 78),
        ("[WORKFLOW & TOOLS]", " :: VS Code, MS Office, G-Workspace, Canva", SKY, 86),
    ]
    clips, bars = [], []
    for idx, (label, items, col, pct) in enumerate(skills):
        y_lbl = 98.0 + idx * 54.0
        y_bar = 117.0 + idx * 54.0
        n_hash = round(34 * pct / 100)
        bar_w = n_hash * 7.2 + 2.0
        clips.append(
            f'<clipPath id="bc{idx}"><rect x="331.2" y="{y_bar - 15:.0f}" width="0" height="20">'
            f'<animate attributeName="width" from="0" to="{bar_w:.1f}" dur="1.1s" begin="{idx * 0.16:.2f}s" fill="freeze"/></rect></clipPath>'
        )
        bars.append(
            f'<g font-size="11">{text_run(324.0, y_lbl, label, col, 6.6)}{text_run(324.0 + len(label) * 6.6, y_lbl, items, "#c4bddb", 6.6)}</g>'
            f'<g font-size="12" font-weight="700">{text_run(324.0, y_bar, "[", DIM, 7.2)}{text_run(331.2, y_bar, "." * 34, "#2f284f", 7.2)}{text_run(576.0, y_bar, f"] {pct}%", col, 7.2)}</g>'
            f'<g font-size="12" font-weight="700" clip-path="url(#bc{idx})">{text_run(331.2, y_bar, "#" * n_hash, col, 7.2)}</g>'
        )

    p_hdr, _ = prompt_spans(324.0, 70.0, "siya", "nepal", "cat stack.asc", 6.8)
    prof_lines = [
        ("+$ ~/csit_profile", CYA),
        ("├── DEGREE  BSc.CSIT (RJU)", INK),
        ("├── CAMPUS  Ambition Guru", INK),
        ("├── CODE    Python / C / Web", INK),
        ("└── PORTAL  siyadeo.vercel.app", INK),
    ]
    prof_svg = "".join(text_run(38.0, 320.0 + i * 17.5, txt, col, 6.7) for i, (txt, col) in enumerate(prof_lines))

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Siya Deo ASCII tech stack">
<defs>
  <linearGradient id="bd" x1="0" x2="1"><stop offset="0" stop-color="{PUR}"/><stop offset="1" stop-color="{CYA}"/></linearGradient>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0d0b16"/><stop offset="1" stop-color="#141029"/></linearGradient>
  <clipPath id="win"><rect width="{W}" height="{H}" rx="14"/></clipPath>
  {"".join(clips)}
</defs>
<g clip-path="url(#win)" font-family="{FONT}">
  <rect width="{W}" height="{H}" fill="url(#bg)"/>
  <rect width="{W}" height="38" fill="{BG2}"/>
  <circle cx="22" cy="19" r="5.5" fill="#ff5f57" opacity=".88"/><circle cx="42" cy="19" r="5.5" fill="#febc2e" opacity=".88"/><circle cx="62" cy="19" r="5.5" fill="#28c840" opacity=".88"/>
  <text x="{W / 2}" y="23" text-anchor="middle" font-size="11.5" fill="{DIM}">siya@nepal: ~/stack.asc --sys</text>

  <rect x="18" y="54" width="276" height="368" rx="8" fill="#090714" stroke="{PUR}" stroke-width="1" stroke-opacity="0.45"/>
  <text x="30" y="74" font-size="10.5" fill="{CYA}" opacity="0.8">+--[ CSIT_CORE.ASC ]-------+</text>
  <g font-size="11.5" font-weight="700">{chip_svg}</g>
  <g font-size="11">{prof_svg}</g>
  <text x="30" y="410" font-size="10.5" fill="{GRN}" opacity="0.85">+--[ STATUS: ONLINE ]------+</text>

  <line x1="308" y1="54" x2="308" y2="422" stroke="url(#bd)" stroke-width="1" stroke-dasharray="4 4" opacity="0.5"/>

  <g font-size="11.5">{p_hdr}</g>
  <text x="324.0" y="82" font-size="10.5" fill="{DIM}">--------------------------------------------------------------------------</text>
  {"".join(bars)}
</g>
<rect x=".75" y=".75" width="{W - 1.5}" height="{H - 1.5}" rx="14" fill="none" stroke="url(#bd)" stroke-width="1.5"/>
</svg>'''


# ---------------------------------------------------------------- PROJECTS
def projects():
    W, H = 900, 260
    p_hdr, _ = prompt_spans(26.0, 66.0, "siya", "nepal", "tree ~/projects/featured", 6.8)
    cards = [
        (LIL, "+-[ 01 // Portfolio ]", "| Personal Portfolio Site", "|-- Mobile-first responsive UI", "|-- Interactive cyber terminal", "+-> [HTML5][CSS3][JS]"),
        (CYA, "+-[ 02 // Student Mgmt ]", "| Student Record System", "|-- Add/search/update/delete", "|-- File Handling & validation", "+-> [Python][SQLite][CRUD]"),
        (GRN, "+-[ 03 // Calc & Quiz ]", "| Calculator & Quiz App", "|-- Modular Python functions", "|-- Loops & CLI problem solving", "+-> [Python][CLI][Logic]"),
    ]
    c_svg = []
    for i, (col, title, sub, b1, b2, tags) in enumerate(cards):
        x = 26 + i * 290
        c_svg.append(f'''  <g>
    <rect x="{x}" y="82" width="268" height="136" rx="6" fill="#0f0c20" stroke="{col}" stroke-width="1" stroke-opacity="0.55" stroke-dasharray="6 2"/>
    <text x="{x + 256}" y="104" text-anchor="end" font-size="9.5" font-weight="700" fill="{GRN}">[*]
      <animate attributeName="opacity" values="1;0.25;1" dur="2s" begin="{i * 0.35:.2f}s" repeatCount="indefinite"/>
    </text>
    <g font-size="11" font-weight="700">{text_run(x + 12, 104, title, col, 6.6)}</g>
    <g font-size="10.5">{text_run(x + 12, 124, sub, INK, 6.4)}{text_run(x + 12, 146, b1, "#c4bddb", 6.4)}{text_run(x + 12, 164, b2, "#c4bddb", 6.4)}</g>
    <g font-size="10" font-weight="700">{text_run(x + 12, 190, tags, col, 6.3)}</g>
  </g>''')

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Siya Deo featured projects in ASCII format">
<defs>
  <linearGradient id="bd" x1="0" x2="1"><stop offset="0" stop-color="{PUR}"/><stop offset="1" stop-color="{CYA}"/></linearGradient>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0d0b16"/><stop offset="1" stop-color="#141029"/></linearGradient>
  <clipPath id="win"><rect width="{W}" height="{H}" rx="14"/></clipPath>
</defs>
<g clip-path="url(#win)" font-family="{FONT}">
  <rect width="{W}" height="{H}" fill="url(#bg)"/>
  <rect width="{W}" height="38" fill="{BG2}"/>
  <circle cx="22" cy="19" r="5.5" fill="#ff5f57" opacity=".88"/><circle cx="42" cy="19" r="5.5" fill="#febc2e" opacity=".88"/><circle cx="62" cy="19" r="5.5" fill="#28c840" opacity=".88"/>
  <text x="{W / 2}" y="23" text-anchor="middle" font-size="11.5" fill="{DIM}">siya@nepal: ~/projects/featured.asc</text>
  <g font-size="11.5">{p_hdr}</g>
  <text x="874" y="66" text-anchor="end" font-size="10" fill="{DIM}">[ 3 / 3 FEATURED ]</text>
{"".join(c_svg)}
  <text x="450" y="242" text-anchor="middle" font-size="9.5" fill="{DIM}" letter-spacing="1">+-- PORTAL: siyadeo.vercel.app --+</text>
</g>
<rect x=".75" y=".75" width="{W - 1.5}" height="{H - 1.5}" rx="14" fill="none" stroke="url(#bd)" stroke-width="1.5"/>
</svg>'''


# ------------------------------------------------------------ ACHIEVEMENTS
def achievements():
    W, H = 900, 356
    p_hdr, _ = prompt_spans(26.0, 66.0, "siya", "nepal", "./achievements.sh --log", 6.8)
    items = [
        (LIL, "[*] BSc.CSIT ENROLLED", "| Ambition Guru College", "|-- Rajarshi Janak Univ.", "|-- Kathmandu, Nepal", "+-- [2026] ACTIVE"),
        (CYA, "[+] CYBERSECURITY CERT", "| Cyber Security Training", "|-- Prashikshan & Career", "|-- Jun - Jul 2025", "+-- [CERT] UNLOCKED"),
        (PINK, "[+] AI WITH PYTHON CERT", "| AI with Python Training", "|-- Prashikshan & Career", "|-- Jun - Jul 2025", "+-- [CERT] UNLOCKED"),
        (GRN, "[#] FLOWER DAY 1ST PLACE", "| Prasadi Academy Event", "|-- First Place Winner", "|-- Lalitpur, 2081 B.S.", "+-- [1ST] UNLOCKED"),
        (AMB, "[^] GRADE XII (NEB) 3.6", "| Science (Biology) · 2025", "|-- Prasadi Academy", "|-- Lalitpur, Nepal", "+-- [3.6 GPA] UNLOCKED"),
        (SKY, "[=] GRADE X (SEE) 3.5", "| Secondary Education", "|-- Little Flower School", "|-- Batch of 2023", "+-- [3.5 GPA] UNLOCKED"),
    ]
    c_svg = []
    for i, (col, title, sub, b1, b2, badge) in enumerate(items):
        x = 26 + (i % 3) * 290
        y = 82 + (i // 3) * 132
        c_svg.append(f'''  <g>
    <rect x="{x}" y="{y}" width="268" height="118" rx="6" fill="#0f0c20" stroke="{col}" stroke-width="1" stroke-opacity="0.55" stroke-dasharray="6 2"/>
    <g font-size="11" font-weight="700">{text_run(x + 12, y + 22, title, col, 6.6)}</g>
    <g font-size="10.5">{text_run(x + 12, y + 40, sub, INK, 6.4)}{text_run(x + 12, y + 61, b1, "#c4bddb", 6.4)}{text_run(x + 12, y + 78, b2, "#c4bddb", 6.4)}</g>
    <g font-size="9.8" font-weight="700">{text_run(x + 12, y + 100, badge, GRN, 6.3)}</g>
  </g>''')

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Siya Deo achievements and education in ASCII format">
<defs>
  <linearGradient id="bd" x1="0" x2="1"><stop offset="0" stop-color="{PUR}"/><stop offset="1" stop-color="{CYA}"/></linearGradient>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0d0b16"/><stop offset="1" stop-color="#141029"/></linearGradient>
  <clipPath id="win"><rect width="{W}" height="{H}" rx="14"/></clipPath>
</defs>
<g clip-path="url(#win)" font-family="{FONT}">
  <rect width="{W}" height="{H}" fill="url(#bg)"/>
  <rect width="{W}" height="38" fill="{BG2}"/>
  <circle cx="22" cy="19" r="5.5" fill="#ff5f57" opacity=".88"/><circle cx="42" cy="19" r="5.5" fill="#febc2e" opacity=".88"/><circle cx="62" cy="19" r="5.5" fill="#28c840" opacity=".88"/>
  <text x="{W / 2}" y="23" text-anchor="middle" font-size="11.5" fill="{DIM}">siya@nepal: ~/achievements.log</text>
  <g font-size="11.5">{p_hdr}</g>
  <text x="874" y="66" text-anchor="end" font-size="10" fill="{GRN}">[ 6 / 6 UNLOCKED ]</text>
{"".join(c_svg)}
</g>
<rect x=".75" y=".75" width="{W - 1.5}" height="{H - 1.5}" rx="14" fill="none" stroke="url(#bd)" stroke-width="1.5"/>
</svg>'''


# ------------------------------------------------------------------ SECRET
def secret():
    W, H = 900, 195
    p_hdr, _ = prompt_spans(34.0, 38.0, "siya", "nepal", "cat secret.txt", 6.8)
    line = "We'll get along just fine."
    lw = len(line) * 7.8
    lx = (W - lw) / 2.0
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Secret note in ASCII format">
<defs>
  <linearGradient id="bd" x1="0" x2="1"><stop offset="0" stop-color="{PUR}"/><stop offset="1" stop-color="{CYA}"/></linearGradient>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0d0b16"/><stop offset="1" stop-color="#141029"/></linearGradient>
  <linearGradient id="scan" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="{PUR}" stop-opacity="0"/>
    <stop offset="50%" stop-color="{PUR}" stop-opacity="0.12"/>
    <stop offset="100%" stop-color="{PUR}" stop-opacity="0"/>
  </linearGradient>
  <filter id="gl"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
  <clipPath id="win"><rect width="{W}" height="{H}" rx="14"/></clipPath>
  <style>@keyframes blink{{0%,49%{{opacity:1}}50%,100%{{opacity:0}}}} .cur{{animation:blink 1s steps(1) infinite}}</style>
</defs>
<g clip-path="url(#win)" font-family="{FONT}">
  <rect width="{W}" height="{H}" fill="url(#bg)"/>
  <rect x="0" y="0" width="{W}" height="42" fill="url(#scan)">
    <animateTransform attributeName="transform" type="translate" from="0 -42" to="0 237" dur="4.5s" repeatCount="indefinite"/>
  </rect>
  <text x="18" y="24" font-size="11" fill="{PUR}" opacity="0.75">+</text>
  <text x="882" y="24" text-anchor="end" font-size="11" fill="{PUR}" opacity="0.75">+</text>
  <text x="18" y="182" font-size="11" fill="{PUR}" opacity="0.75">+</text>
  <text x="882" y="182" text-anchor="end" font-size="11" fill="{PUR}" opacity="0.75">+</text>
  <g font-size="11.5">{p_hdr}</g>
  <text x="34" y="52" font-size="10.5" fill="{DIM}">{"-" * 114}</text>
  <text x="450" y="88" text-anchor="middle" font-size="15.5" font-weight="700" fill="{LIL}" filter="url(#gl)">If you scrolled this far --</text>
  <text x="450" y="114" text-anchor="middle" font-size="15.5" font-weight="700" fill="{CYA}" filter="url(#gl)">you read READMEs for fun.</text>
  <text x="{lx:.1f}" y="142" font-size="13" fill="{INK}" textLength="{lw:.1f}" lengthAdjust="spacing">{nb(line)}</text>
  <rect class="cur" x="{lx + lw + 6:.1f}" y="129" width="8" height="15" fill="{CYA}"/>
  <text x="450" y="176" text-anchor="middle" font-size="9.5" fill="{DIM}" letter-spacing="1.5">[ EOF // sys_core 0x51YA // link active ]</text>
</g>
<rect x=".75" y=".75" width="{W - 1.5}" height="{H - 1.5}" rx="14" fill="none" stroke="url(#bd)" stroke-width="1.5"/>
</svg>'''


# ------------------------------------------------------------------ FOOTER
def footer():
    W, H = 1000, 150
    layers = [(104, 10, 250, 11, "-250 0", 0.34), (112, 8, 180, 8, "-180 0", 0.26), (120, 6, 320, 14, "-320 0", 0.2)]
    ws = ""
    for y, amp, per, dur, to, op in layers:
        d, _ = wave_open(y, amp, per, W + per)
        d += f" L{W + 2 * per} {H} L0 {H} Z"
        ws += (
            f'<path d="{d}" fill="url(#wg)" opacity="{op}">'
            f'<animateTransform attributeName="transform" type="translate" from="0 0" to="{to}" dur="{dur}s" repeatCount="indefinite"/></path>\n  '
        )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Built with passion and curiosity in Nepal">
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0d0b16"/><stop offset="1" stop-color="#171030"/></linearGradient>
  <linearGradient id="wg" x1="0" x2="1"><stop offset="0" stop-color="{PUR}"/><stop offset="1" stop-color="{CYA}"/></linearGradient>
  <linearGradient id="bd" x1="0" x2="1"><stop offset="0" stop-color="{PUR}"/><stop offset="1" stop-color="{CYA}"/></linearGradient>
  <clipPath id="fr"><rect width="{W}" height="{H}" rx="14"/></clipPath>
</defs>
<g clip-path="url(#fr)" font-family="{FONT}" text-anchor="middle">
  <rect width="{W}" height="{H}" fill="url(#bg)"/>
  {ws}
  <text x="500" y="42" font-size="11.5" fill="{CYA}" letter-spacing="2">+--[ // END OF TRANSMISSION ]--+</text>
  <text x="500" y="74" font-size="17" fill="{INK}">| Built with passion and curiosity in Nepal |</text>
  <text x="500" y="98" font-size="11" fill="{DIM}">+-- (c) 2026 Siya Deo  ::  siyadeo.vercel.app --+</text>
</g>
<rect x=".75" y=".75" width="{W - 1.5}" height="{H - 1.5}" rx="14" fill="none" stroke="url(#bd)" stroke-width="1.5"/>
</svg>'''


def main():
    img_path = os.path.join(OUT, "i.jpg")
    write_text(os.path.join(ASSETS, "header.svg"), header())
    write_text(os.path.join(ASSETS, "divider.svg"), divider())
    write_text(os.path.join(ASSETS, "ascii-face.svg"), ascii_face(img_path))
    write_text(os.path.join(ASSETS, "terminal.svg"), terminal())
    write_text(os.path.join(ASSETS, "stack.svg"), stack())
    write_text(os.path.join(ASSETS, "projects.svg"), projects())
    write_text(os.path.join(ASSETS, "achievements.svg"), achievements())
    write_text(os.path.join(ASSETS, "secret.svg"), secret())
    write_text(os.path.join(ASSETS, "footer.svg"), footer())
    print("Generated all SVG assets for Siya Deo in", ASSETS)


if __name__ == "__main__":
    main()
