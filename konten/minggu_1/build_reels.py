import json
import shutil
from pathlib import Path

BASE = Path(r"H:\01_Projects\00_pengembangan_sosmed\konten\minggu_1")
SFX_LIB = BASE / "_sfx_lib"
TIMINGS_PATH = BASE / "vo_timings.json"

COMMON_HEAD = r"""<!doctype html>
<html lang="id"><head><meta charset="utf-8"><title>__TITLE__</title>
<style>
  html, body { margin: 0; height: 100%; background: #000; display: grid; place-items: center; overflow: hidden; }
  canvas { display: block; width: min(100vw, 100vh * 9 / 16); aspect-ratio: 9 / 16; }
</style></head><body><canvas id="c"></canvas>
<script>
const W = 1080, H = 1920;
const params = new URLSearchParams(location.search), SCALE = parseFloat(params.get('scale') || '1');
const cv = document.querySelector('#c'), ctx = cv.getContext('2d');
cv.width = Math.round(W * SCALE); cv.height = Math.round(H * SCALE);

const clamp = (v, lo = 0, hi = 1) => Math.min(hi, Math.max(lo, v));
const lerp = (a, b, k) => a + (b - a) * k;
const prog = (t, from, to) => clamp((t - from) / Math.max(0.0001, to - from));
const outCubic = k => 1 - (1 - clamp(k)) ** 3;
const outBack = k => { k = clamp(k); const c1 = 1.70158, c3 = c1 + 1; return 1 + c3 * (k - 1) ** 3 + c1 * (k - 1) ** 2; };
const inOutCubic = k => (k = clamp(k), k < 0.5 ? 4 * k ** 3 : 1 - (2 - 2 * k) ** 3 / 2);

function roundRect(g, x, y, w, h, r) {
  r = Math.min(r, w / 2, h / 2);
  g.beginPath();
  g.moveTo(x + r, y);
  g.arcTo(x + w, y, x + w, y + h, r);
  g.arcTo(x + w, y + h, x, y + h, r);
  g.arcTo(x, y + h, x, y, r);
  g.arcTo(x, y, x + w, y, r);
  g.closePath();
}

function wrapLines(g, text, maxW) {
  const words = text.split(/\s+/);
  const lines = [];
  let cur = '';
  for (const w of words) {
    const test = cur ? cur + ' ' + w : w;
    if (g.measureText(test).width > maxW && cur) {
      lines.push(cur);
      cur = w;
    } else {
      cur = test;
    }
  }
  if (cur) lines.push(cur);
  return lines;
}

function drawWrapped(g, text, x, y, maxW, lineH, align = 'left') {
  g.textAlign = align;
  const lines = wrapLines(g, text, maxW);
  lines.forEach((ln, i) => g.fillText(ln, x, y + i * lineH));
  return lines.length * lineH;
}

function drawBg(g, t, accentHex, glowHex) {
  const grad = g.createLinearGradient(0, 0, 0, H);
  grad.addColorStop(0, '#0b1220');
  grad.addColorStop(0.55, '#090e1a');
  grad.addColorStop(1, '#060911');
  g.fillStyle = grad;
  g.fillRect(0, 0, W, H);

  // Breathing radial glow
  const gx = W * 0.78 + Math.sin(t * 0.8) * 35;
  const gy = H * 0.22 + Math.cos(t * 0.7) * 30;
  const rg = g.createRadialGradient(gx, gy, 30, gx, gy, 680);
  rg.addColorStop(0, glowHex);
  rg.addColorStop(1, 'rgba(0,0,0,0)');
  g.fillStyle = rg;
  g.fillRect(0, 0, W, H);

  // Subtle dot grid
  g.fillStyle = 'rgba(255,255,255,0.045)';
  for (let x = 60; x < W; x += 64) {
    for (let y = 140; y < H - 140; y += 64) {
      g.fillRect(x, y, 3, 3);
    }
  }
}

function drawHeader(g, tag, accentHex, accentBg, sceneIdx, sceneCount, t, total) {
  // Top safe zone starts at y=200
  g.font = '700 26px "Segoe UI", system-ui, sans-serif';
  const tw = g.measureText(tag).width;
  roundRect(g, 84, 198, tw + 52, 54, 27);
  g.fillStyle = accentBg;
  g.fill();
  g.fillStyle = accentHex;
  g.textAlign = 'left';
  g.textBaseline = 'middle';
  g.fillText(tag, 110, 225);

  // Right handle (safe from IG right buttons at bottom, top-right is clear)
  g.textAlign = 'right';
  g.fillStyle = 'rgba(203,213,225,0.75)';
  g.font = '600 26px "Segoe UI", system-ui, sans-serif';
  g.fillText('@elekngganteng', W - 84, 225);

  // Segmented progress bar at y=160
  const barX = 84, barW = W - 168, gap = 12;
  const segW = (barW - gap * (sceneCount - 1)) / sceneCount;
  for (let i = 0; i < sceneCount; i++) {
    const sx = barX + i * (segW + gap);
    roundRect(g, sx, 152, segW, 8, 4);
    g.fillStyle = 'rgba(255,255,255,0.14)';
    g.fill();
    let fillP = 0;
    if (i < sceneIdx) fillP = 1;
    else if (i === sceneIdx) fillP = clamp(t / total);
    if (fillP > 0) {
      roundRect(g, sx, 152, segW * fillP, 8, 4);
      g.fillStyle = accentHex;
      g.fill();
    }
  }
  g.textAlign = 'left';
  g.textBaseline = 'alphabetic';
}

function drawSubtitle(g, text, t, total, accentHex) {
  // Subtle lower-third caption inside safe zone (y=1470..1580)
  const a = outCubic(prog(t, 0.08, 0.35)) * (1 - prog(t, total - 0.25, total));
  g.save();
  g.globalAlpha = clamp(a);
  g.font = '600 32px "Segoe UI", system-ui, sans-serif';
  const maxW = W - 240;
  const lines = wrapLines(g, text, maxW);
  const boxH = lines.length * 44 + 34;
  const boxY = 1480;
  roundRect(g, 84, boxY, W - 210, boxH, 20);
  g.fillStyle = 'rgba(15, 23, 42, 0.82)';
  g.fill();
  g.strokeStyle = 'rgba(255,255,255,0.12)';
  g.lineWidth = 2;
  g.stroke();

  g.fillStyle = '#f8fafc';
  g.textAlign = 'left';
  lines.forEach((ln, i) => g.fillText(ln, 112, boxY + 46 + i * 44));
  g.restore();
}
"""

COMMON_FOOT = r"""
function render(t) {
  ctx.setTransform(SCALE, 0, 0, SCALE, 0, 0);
  draw(ctx, t);
}

window.TOTAL = B.END;
window.renderAt = render;
window.ready = Promise.resolve().then(() => {
  if (params.has('t') || window.top !== window) render(parseFloat(params.get('t') || '0'));
  else requestAnimationFrame(function loop(ms) { render((ms / 1000) % B.END); requestAnimationFrame(loop); });
  return true;
});
</script></body></html>
"""


def make_page(title: str, body_js: str) -> str:
    return COMMON_HEAD.replace("__TITLE__", title) + "\n" + body_js + "\n" + COMMON_FOOT


def build_ig2(info):
    proj = BASE / "reels_ig2_prompt_ptf"
    scenes_dir = proj / "scenes"
    sc = {s["slug"]: s for s in info["scenes"]}
    accent = "#38bdf8"
    accent_bg = "rgba(56,189,248,0.16)"
    glow = "rgba(56,189,248,0.22)"

    # 01-hook
    d1 = sc["01-hook"]["scene_dur"]
    s1 = f"""
const B = {{ titleIn: 0.12, subIn: 0.55, bubbleIn: 1.05, warnIn: 2.3, END: {d1} }};
window.EVENTS = [{{ name: 'pop', t: B.bubbleIn }}, {{ name: 'thud', t: B.warnIn }}];
function draw(g, t) {{
  drawBg(g, t, '{accent}', '{glow}');
  drawHeader(g, 'AI PRAKTIS • RUMUS PROMPT', '{accent}', '{accent_bg}', 0, 5, t, B.END);

  const k1 = outCubic(prog(t, B.titleIn, B.titleIn + 0.55));
  g.save(); g.globalAlpha = k1;
  g.fillStyle = '#f8fafc';
  g.font = '800 76px "Segoe UI", system-ui, sans-serif';
  drawWrapped(g, 'Jawaban AI Masih Kaku & Kelihatan Copas?', 84, 390 + (1 - k1) * 36, W - 210, 92);
  g.restore();

  const k2 = outCubic(prog(t, B.subIn, B.subIn + 0.45));
  g.save(); g.globalAlpha = k2;
  g.fillStyle = '{accent}';
  g.font = '700 44px "Segoe UI", system-ui, sans-serif';
  g.fillText('Ternyata ini salahnya 👇', 84, 710 + (1 - k2) * 24);
  g.restore();

  // Animated chat card
  const kb = outBack(prog(t, B.bubbleIn, B.bubbleIn + 0.5));
  g.save();
  g.globalAlpha = clamp(kb);
  const cy = 800 + (1 - kb) * 60;
  roundRect(g, 84, cy, W - 210, 320, 28);
  g.fillStyle = 'rgba(255,255,255,0.06)'; g.fill();
  g.strokeStyle = 'rgba(255,255,255,0.14)'; g.lineWidth = 2; g.stroke();

  g.fillStyle = '#94a3b8';
  g.font = '700 24px "Segoe UI", system-ui, sans-serif';
  g.fillText('CHAT AI', 120, cy + 56);

  const typed = 'Buatkan surat undangan rapat...';
  const chars = Math.floor(typed.length * prog(t, B.bubbleIn + 0.2, B.bubbleIn + 1.3));
  g.fillStyle = '#f8fafc';
  g.font = '600 38px "Segoe UI", system-ui, sans-serif';
  g.fillText(typed.slice(0, chars) + (Math.floor(t * 4) % 2 === 0 ? '|' : ''), 120, cy + 130);

  const kw = outBack(prog(t, B.warnIn, B.warnIn + 0.4));
  if (kw > 0.01) {{
    g.globalAlpha = clamp(kw);
    roundRect(g, 120, cy + 185, 560, 82, 18);
    g.fillStyle = 'rgba(244,63,94,0.18)'; g.fill();
    g.strokeStyle = '#fb7185'; g.lineWidth = 2; g.stroke();
    g.fillStyle = '#fda4af';
    g.font = '700 32px "Segoe UI", system-ui, sans-serif';
    g.fillText('❌ Terlalu umum → hasil datar!', 148, cy + 237);
  }}
  g.restore();

  drawSubtitle(g, 'Jawaban AI kamu masih kaku & ketahuan copas? Ini salahnya.', t, B.END, '{accent}');
}}
"""

    # 02-before
    d2 = sc["02-before"]["scene_dur"]
    s2 = f"""
const B = {{ head: 0.1, card1: 0.45, card2: 2.4, END: {d2} }};
window.EVENTS = [{{ name: 'pop', t: B.card1 }}, {{ name: 'thud', t: B.card2 }}];
function draw(g, t) {{
  drawBg(g, t, '#fb7185', 'rgba(244,63,94,0.18)');
  drawHeader(g, 'CONTOH SALAH (BEFORE)', '#fb7185', 'rgba(244,63,94,0.16)', 1, 5, t, B.END);

  const kh = outCubic(prog(t, B.head, B.head + 0.45));
  g.save(); g.globalAlpha = kh;
  g.fillStyle = '#f8fafc';
  g.font = '800 64px "Segoe UI", system-ui, sans-serif';
  drawWrapped(g, 'Cuma Ngetik 1 Kalimat Tanpa Konteks', 84, 370 + (1 - kh) * 30, W - 210, 78);
  g.restore();

  // Prompt card
  const k1 = outBack(prog(t, B.card1, B.card1 + 0.5));
  g.save(); g.globalAlpha = clamp(k1);
  const y1 = 590 + (1 - k1) * 40;
  roundRect(g, 84, y1, W - 210, 220, 26);
  g.fillStyle = 'rgba(255,255,255,0.06)'; g.fill();
  g.strokeStyle = 'rgba(251,113,133,0.45)'; g.lineWidth = 2; g.stroke();
  g.fillStyle = '#fda4af'; g.font = '700 26px "Segoe UI", system-ui, sans-serif';
  g.fillText('PROMPT BIASA:', 120, y1 + 58);
  g.fillStyle = '#f8fafc'; g.font = '600 42px "Segoe UI", system-ui, sans-serif';
  g.fillText('“Buatkan surat undangan rapat.”', 120, y1 + 140);
  g.restore();

  // Output card
  const k2 = outBack(prog(t, B.card2, B.card2 + 0.5));
  g.save(); g.globalAlpha = clamp(k2);
  const y2 = 860 + (1 - k2) * 50;
  roundRect(g, 84, y2, W - 210, 460, 26);
  g.fillStyle = 'rgba(244,63,94,0.10)'; g.fill();
  g.strokeStyle = 'rgba(251,113,133,0.5)'; g.lineWidth = 2; g.stroke();
  g.fillStyle = '#fb7185'; g.font = '800 32px "Segoe UI", system-ui, sans-serif';
  g.fillText('❌ HASILNYA:', 120, y2 + 64);
  const items = ['• Bahasa kaku & bertele-tele', '• Tidak tahu rapat untuk siapa', '• Format berantakan, harus edit ulang'];
  g.fillStyle = '#e2e8f0'; g.font = '600 36px "Segoe UI", system-ui, sans-serif';
  items.forEach((it, i) => {{
    const ki = outCubic(prog(t, B.card2 + 0.35 + i * 0.45, B.card2 + 0.8 + i * 0.45));
    g.globalAlpha = clamp(k2) * ki;
    g.fillText(it, 120, y2 + 150 + i * 90);
  }});
  g.restore();

  drawSubtitle(g, 'Cuma 1 kalimat tanpa konteks → hasil datar & generik.', t, B.END, '#fb7185');
}}
"""

    # 03-ptf
    d3 = sc["03-ptf"]["scene_dur"]
    s3 = f"""
const B = {{ head: 0.1, p: 1.8, tCard: 4.5, fCard: 8.0, END: {d3} }};
window.EVENTS = [{{ name: 'pop', t: B.p }}, {{ name: 'pop', t: B.tCard }}, {{ name: 'pop', t: B.fCard }}];
function draw(g, t) {{
  drawBg(g, t, '{accent}', '{glow}');
  drawHeader(g, 'SOLUSI • RUMUS P-T-F', '{accent}', '{accent_bg}', 2, 5, t, B.END);

  const kh = outCubic(prog(t, B.head, B.head + 0.45));
  g.save(); g.globalAlpha = kh;
  g.fillStyle = '#f8fafc';
  g.font = '800 66px "Segoe UI", system-ui, sans-serif';
  g.fillText('Pakai Rumus P - T - F', 84, 370 + (1 - kh) * 28);
  g.fillStyle = '#94a3b8';
  g.font = '600 34px "Segoe UI", system-ui, sans-serif';
  g.fillText('Tambahkan 3 hal ini setiap kali nulis prompt:', 84, 430);
  g.restore();

  const cards = [
    {{ key: 'P', title: 'Peran (Role)', desc: 'AI bertindak sebagai siapa? Misal: staf administrasi yang rapi.', at: B.p, col: '#38bdf8' }},
    {{ key: 'T', title: 'Target & Konteks', desc: 'Untuk siapa, kapan, bahas apa, dan gaya bahasanya bagaimana?', at: B.tCard, col: '#a78bfa' }},
    {{ key: 'F', title: 'Format Output', desc: 'Mau tabel, poin singkat, atau maksimal 1 halaman?', at: B.fCard, col: '#34d399' }},
  ];

  cards.forEach((c, idx) => {{
    const k = outBack(prog(t, c.at, c.at + 0.55));
    if (k <= 0.01) return;
    g.save(); g.globalAlpha = clamp(k);
    const y = 500 + idx * 305 + (1 - k) * 45;
    roundRect(g, 84, y, W - 210, 265, 28);
    g.fillStyle = 'rgba(255,255,255,0.06)'; g.fill();
    g.strokeStyle = c.col; g.lineWidth = 3; g.stroke();

    // Big letter badge
    roundRect(g, 114, y + 36, 92, 92, 22);
    g.fillStyle = c.col; g.fill();
    g.fillStyle = '#090e1a'; g.font = '900 54px "Segoe UI", system-ui, sans-serif';
    g.textAlign = 'center'; g.textBaseline = 'middle';
    g.fillText(c.key, 160, y + 84);

    g.textAlign = 'left'; g.textBaseline = 'alphabetic';
    g.fillStyle = '#f8fafc'; g.font = '800 40px "Segoe UI", system-ui, sans-serif';
    g.fillText(c.title, 232, y + 78);

    g.fillStyle = '#cbd5e1'; g.font = '500 32px "Segoe UI", system-ui, sans-serif';
    drawWrapped(g, c.desc, 232, y + 132, W - 380, 44);
    g.restore();
  }});

  drawSubtitle(g, 'P (Peran) • T (Target & Konteks) • F (Format Output)', t, B.END, '{accent}');
}}
"""

    # 04-after
    d4 = sc["04-after"]["scene_dur"]
    s4 = f"""
const B = {{ head: 0.1, card: 0.45, checks: 1.8, END: {d4} }};
window.EVENTS = [{{ name: 'pop', t: B.card }}, {{ name: 'tick', t: B.checks }}];
function draw(g, t) {{
  drawBg(g, t, '#34d399', 'rgba(16,185,129,0.20)');
  drawHeader(g, 'HASILNYA (AFTER)', '#34d399', 'rgba(16,185,129,0.16)', 3, 5, t, B.END);

  const kh = outCubic(prog(t, B.head, B.head + 0.45));
  g.save(); g.globalAlpha = kh;
  g.fillStyle = '#f8fafc'; g.font = '800 62px "Segoe UI", system-ui, sans-serif';
  drawWrapped(g, 'Begitu Rumus P-T-F Masuk...', 84, 365 + (1 - kh) * 28, W - 210, 74);
  g.restore();

  const kc = outBack(prog(t, B.card, B.card + 0.55));
  g.save(); g.globalAlpha = clamp(kc);
  const cy = 530 + (1 - kc) * 45;
  roundRect(g, 84, cy, W - 210, 820, 30);
  g.fillStyle = 'rgba(16,185,129,0.10)'; g.fill();
  g.strokeStyle = '#34d399'; g.lineWidth = 3; g.stroke();

  g.fillStyle = '#6ee7b7'; g.font = '700 26px "Segoe UI", system-ui, sans-serif';
  g.fillText('PROMPT LENGKAP:', 120, cy + 58);

  g.fillStyle = '#f8fafc'; g.font = '500 32px "Segoe UI", system-ui, sans-serif';
  drawWrapped(g, '“Bertindaklah sebagai staf administrasi rapi. Buatkan surat undangan rapat wali murid Sabtu 08.00, bahas persiapan ujian, sopan & singkat. Maksimal 1 halaman + tabel jadwal.”', 120, cy + 115, W - 280, 46);

  // Mini preview table
  roundRect(g, 120, cy + 375, W - 282, 165, 18);
  g.fillStyle = 'rgba(15,23,42,0.75)'; g.fill();
  g.fillStyle = '#34d399'; g.font = '700 26px "Segoe UI", system-ui, sans-serif';
  g.fillText('08.00 – 08.15   |   Pembukaan & Sambutan', 148, cy + 430);
  g.fillStyle = '#e2e8f0';
  g.fillText('08.15 – 09.00   |   Paparan Jadwal Ujian', 148, cy + 478);
  g.fillText('09.00 – 09.30   |   Tanya Jawab & Penutup', 148, cy + 522);

  const badges = ['✅ Rapi & sopan', '✅ Ada tabel jadwal', '✅ Tinggal pakai'];
  badges.forEach((b, i) => {{
    const kb = outBack(prog(t, B.checks + i * 0.45, B.checks + 0.45 + i * 0.45));
    if (kb <= 0.01) return;
    g.globalAlpha = clamp(kc) * clamp(kb);
    const by = cy + 590 + i * 68;
    g.fillStyle = '#a7f3d0'; g.font = '700 36px "Segoe UI", system-ui, sans-serif';
    g.fillText(b, 124, by);
  }});
  g.restore();

  drawSubtitle(g, 'Hasilnya langsung rapi, sopan, & tinggal pakai.', t, B.END, '#34d399');
}}
"""

    # 05-cta
    d5 = sc["05-cta"]["scene_dur"]
    s5 = f"""
const B = {{ head: 0.12, pill: 0.9, END: {d5} }};
window.EVENTS = [{{ name: 'pop', t: B.pill }}];
function draw(g, t) {{
  drawBg(g, t, '{accent}', '{glow}');
  drawHeader(g, 'SIMPAN BIAR NGGAK LUPA', '{accent}', '{accent_bg}', 4, 5, t, B.END);

  const kh = outCubic(prog(t, B.head, B.head + 0.5));
  g.save(); g.globalAlpha = kh;
  g.fillStyle = '#f8fafc'; g.font = '800 72px "Segoe UI", system-ui, sans-serif';
  drawWrapped(g, 'Simpan Video Ini Biar Tinggal Contek Rumusnya!', 84, 520 + (1 - kh) * 35, W - 210, 88);
  g.restore();

  const kp = outBack(prog(t, B.pill, B.pill + 0.55));
  const pulse = 1 + Math.sin(t * 5) * 0.025;
  g.save();
  g.globalAlpha = clamp(kp);
  g.translate(W / 2 - 20, 1020);
  g.scale(pulse, pulse);
  roundRect(g, -350, -68, 700, 136, 68);
  const grad = g.createLinearGradient(-350, 0, 350, 0);
  grad.addColorStop(0, '#0284c7'); grad.addColorStop(1, '#2563eb');
  g.fillStyle = grad; g.fill();
  g.fillStyle = '#ffffff'; g.font = '800 40px "Segoe UI", system-ui, sans-serif';
  g.textAlign = 'center'; g.textBaseline = 'middle';
  g.fillText('Follow @elekngganteng 🚀', 0, 2);
  g.restore();

  drawSubtitle(g, 'Follow buat tips AI praktis tiap minggu!', t, B.END, '{accent}');
}}
"""

    pages = [
        ("01-hook.html", "IG2 Hook", s1),
        ("02-before.html", "IG2 Before", s2),
        ("03-ptf.html", "IG2 PTF", s3),
        ("04-after.html", "IG2 After", s4),
        ("05-cta.html", "IG2 CTA", s5),
    ]
    for fn, title, js in pages:
        (scenes_dir / fn).write_text(make_page(title, js), encoding="utf-8")

    # Copy synth pop & whoosh into project audio
    shutil.copy2(SFX_LIB / "synth pop.wav", proj / "audio" / "pop.wav")
    shutil.copy2(SFX_LIB / "synth whoosh short.wav", proj / "audio" / "whoosh.wav")

    audio_list = [{"file": "audio/vo.wav", "start": 0, "volume": 1.0}]
    for s in info["scenes"][1:]:
        audio_list.append({"file": "audio/whoosh.wav", "start": max(0, round(s["start"] - 0.15, 2)), "volume": 0.18})

    project_json = {
        "fps": 30,
        "qp": 20,
        "scenes": [f"scenes/{fn}" for fn, _, _ in pages],
        "audio": audio_list,
    }
    (proj / "project.json").write_text(json.dumps(project_json, indent=2), encoding="utf-8")


def build_ig4(info):
    proj = BASE / "reels_ig4_data_aman"
    scenes_dir = proj / "scenes"
    sc = {s["slug"]: s for s in info["scenes"]}
    accent = "#fb7185"
    accent_bg = "rgba(244,63,94,0.18)"
    glow = "rgba(244,63,94,0.22)"

    # 01-hook
    d1 = sc["01-hook"]["scene_dur"]
    s1 = f"""
const B = {{ shield: 0.08, title: 0.35, END: {d1} }};
window.EVENTS = [{{ name: 'thud', t: B.shield }}];
function draw(g, t) {{
  drawBg(g, t, '{accent}', '{glow}');
  drawHeader(g, 'KEAMANAN DATA AI', '{accent}', '{accent_bg}', 0, 4, t, B.END);

  const ks = outBack(prog(t, B.shield, B.shield + 0.5));
  const pulse = 1 + Math.sin(t * 6) * 0.03;
  g.save();
  g.translate(W / 2 - 20, 520);
  g.scale(ks * pulse, ks * pulse);
  roundRect(g, -110, -110, 220, 220, 52);
  g.fillStyle = 'rgba(244,63,94,0.22)'; g.fill();
  g.strokeStyle = '#fb7185'; g.lineWidth = 6; g.stroke();
  g.fillStyle = '#fb7185'; g.font = '900 120px "Segoe UI", system-ui, sans-serif';
  g.textAlign = 'center'; g.textBaseline = 'middle';
  g.fillText('!', 0, 6);
  g.restore();

  const kt = outCubic(prog(t, B.title, B.title + 0.5));
  g.save(); g.globalAlpha = kt;
  g.fillStyle = '#fb7185'; g.font = '900 72px "Segoe UI", system-ui, sans-serif';
  g.fillText('STOP!', 84, 770 + (1 - kt) * 30);
  g.fillStyle = '#f8fafc'; g.font = '800 68px "Segoe UI", system-ui, sans-serif';
  drawWrapped(g, 'Jangan Pernah Ketik 3 Data Ini ke ChatGPT atau Gemini.', 84, 875 + (1 - kt) * 30, W - 210, 84);
  g.restore();

  drawSubtitle(g, 'Stop! Jangan pernah ketik 3 data ini ke ChatGPT atau Gemini.', t, B.END, '{accent}');
}}
"""

    # 02-three-data
    d2 = sc["02-three-data"]["scene_dur"]
    s2 = f"""
const B = {{ c1: 0.2, c2: 4.8, c3: 8.6, END: {d2} }};
window.EVENTS = [{{ name: 'pop', t: B.c1 }}, {{ name: 'pop', t: B.c2 }}, {{ name: 'pop', t: B.c3 }}];
function draw(g, t) {{
  drawBg(g, t, '{accent}', '{glow}');
  drawHeader(g, '3 DATA TERLARANG', '{accent}', '{accent_bg}', 1, 4, t, B.END);

  g.fillStyle = '#f8fafc'; g.font = '800 60px "Segoe UI", system-ui, sans-serif';
  g.fillText('Wajib Disamarkan Dulu:', 84, 365);

  const cards = [
    {{ n: '01', title: 'Identitas Pribadi Asli', desc: 'NIK, nomor KK, alamat rumah lengkap, dan nomor HP pribadi.', at: B.c1 }},
    {{ n: '02', title: 'Password & Data Keuangan', desc: 'Password akun, API key, mutasi rekening, dan nomor kartu.', at: B.c2 }},
    {{ n: '03', title: 'Dokumen Rahasia Lembaga', desc: 'Data internal kantor/sekolah atau klien tanpa izin resmi.', at: B.c3 }},
  ];

  cards.forEach((c, idx) => {{
    const k = outBack(prog(t, c.at, c.at + 0.55));
    if (k <= 0.01) return;
    g.save(); g.globalAlpha = clamp(k);
    const y = 440 + idx * 320 + (1 - k) * 45;
    roundRect(g, 84, y, W - 210, 280, 28);
    g.fillStyle = 'rgba(244,63,94,0.10)'; g.fill();
    g.strokeStyle = '#fb7185'; g.lineWidth = 3; g.stroke();

    roundRect(g, 114, y + 36, 92, 92, 22);
    g.fillStyle = '#f43f5e'; g.fill();
    g.fillStyle = '#fff'; g.font = '900 44px "Segoe UI", system-ui, sans-serif';
    g.textAlign = 'center'; g.textBaseline = 'middle';
    g.fillText(c.n, 160, y + 84);

    g.textAlign = 'left'; g.textBaseline = 'alphabetic';
    g.fillStyle = '#f8fafc'; g.font = '800 38px "Segoe UI", system-ui, sans-serif';
    g.fillText(c.title, 232, y + 80);

    g.fillStyle = '#cbd5e1'; g.font = '500 32px "Segoe UI", system-ui, sans-serif';
    drawWrapped(g, c.desc, 232, y + 136, W - 380, 44);
    g.restore();
  }});

  drawSubtitle(g, '1. Identitas Asli • 2. Password & Keuangan • 3. Dokumen Rahasia', t, B.END, '{accent}');
}}
"""

    # 03-solution
    d3 = sc["03-solution"]["scene_dur"]
    s3 = f"""
const B = {{ head: 0.1, bad: 0.5, good: 2.2, tip: 5.5, END: {d3} }};
window.EVENTS = [{{ name: 'pop', t: B.good }}, {{ name: 'tick', t: B.tip }}];
function draw(g, t) {{
  drawBg(g, t, '#34d399', 'rgba(16,185,129,0.20)');
  drawHeader(g, 'SOLUSI AMAN', '#34d399', 'rgba(16,185,129,0.16)', 2, 4, t, B.END);

  g.fillStyle = '#f8fafc'; g.font = '800 62px "Segoe UI", system-ui, sans-serif';
  drawWrapped(g, 'Cara Pakai AI Tetap Cepat & Aman', 84, 360, W - 210, 76);

  // Bad box
  const kb = outCubic(prog(t, B.bad, B.bad + 0.45));
  g.save(); g.globalAlpha = kb;
  roundRect(g, 84, 540, W - 210, 210, 26);
  g.fillStyle = 'rgba(244,63,94,0.12)'; g.fill();
  g.strokeStyle = 'rgba(251,113,133,0.5)'; g.lineWidth = 2; g.stroke();
  g.fillStyle = '#fb7185'; g.font = '800 30px "Segoe UI", system-ui, sans-serif';
  g.fillText('❌ JANGAN:', 118, 598);
  g.fillStyle = '#e2e8f0'; g.font = '500 34px "Segoe UI", system-ui, sans-serif';
  drawWrapped(g, 'Upload file Excel berisi NIK & nomor HP asli ke kolom chat AI.', 118, 654, W - 280, 44);
  g.restore();

  // Good box
  const kg = outBack(prog(t, B.good, B.good + 0.55));
  g.save(); g.globalAlpha = clamp(kg);
  const gy = 790 + (1 - kg) * 45;
  roundRect(g, 84, gy, W - 210, 280, 26);
  g.fillStyle = 'rgba(16,185,129,0.14)'; g.fill();
  g.strokeStyle = '#34d399'; g.lineWidth = 3; g.stroke();
  g.fillStyle = '#34d399'; g.font = '800 30px "Segoe UI", system-ui, sans-serif';
  g.fillText('✅ LAKUKAN INI:', 118, gy + 58);
  g.fillStyle = '#f8fafc'; g.font = '600 34px "Segoe UI", system-ui, sans-serif';
  drawWrapped(g, '1. Samarkan dulu pakai nama dummy (Siswa A, Klien 1).', 118, gy + 118, W - 280, 46);
  drawWrapped(g, '2. Minta AI buatkan rumus/template-nya, lalu isi data asli secara offline.', 118, gy + 206, W - 280, 46);
  g.restore();

  const kt = outBack(prog(t, B.tip, B.tip + 0.5));
  if (kt > 0.01) {{
    g.save(); g.globalAlpha = clamp(kt);
    roundRect(g, 84, 1120, W - 210, 140, 24);
    g.fillStyle = 'rgba(56,189,248,0.14)'; g.fill();
    g.strokeStyle = '#38bdf8'; g.lineWidth = 2; g.stroke();
    g.fillStyle = '#bae6fd'; g.font = '700 32px "Segoe UI", system-ui, sans-serif';
    drawWrapped(g, '💡 Prinsipnya: kasih AI strukturnya, bukan rahasianya.', 118, 1180, W - 280, 44);
    g.restore();
  }}

  drawSubtitle(g, 'Samarkan pakai data dummy, atau minta AI bikin rumus/template-nya saja.', t, B.END, '#34d399');
}}
"""

    # 04-cta
    d4 = sc["04-cta"]["scene_dur"]
    s4 = f"""
const B = {{ head: 0.12, pill: 0.85, END: {d4} }};
window.EVENTS = [{{ name: 'pop', t: B.pill }}];
function draw(g, t) {{
  drawBg(g, t, '#34d399', 'rgba(16,185,129,0.20)');
  drawHeader(g, 'BAGIKAN KE TIM KAMU', '#34d399', 'rgba(16,185,129,0.16)', 3, 4, t, B.END);

  const kh = outCubic(prog(t, B.head, B.head + 0.5));
  g.save(); g.globalAlpha = kh;
  g.fillStyle = '#f8fafc'; g.font = '800 70px "Segoe UI", system-ui, sans-serif';
  drawWrapped(g, 'Share ke Teman Kerja atau Grup Kantor Biar Makin Aman Pakai AI!', 84, 490 + (1 - kh) * 35, W - 210, 86);
  g.restore();

  const kp = outBack(prog(t, B.pill, B.pill + 0.55));
  const pulse = 1 + Math.sin(t * 5) * 0.025;
  g.save();
  g.globalAlpha = clamp(kp);
  g.translate(W / 2 - 20, 1060);
  g.scale(pulse, pulse);
  roundRect(g, -390, -68, 780, 136, 68);
  const grad = g.createLinearGradient(-390, 0, 390, 0);
  grad.addColorStop(0, '#059669'); grad.addColorStop(1, '#0284c7');
  g.fillStyle = grad; g.fill();
  g.fillStyle = '#ffffff'; g.font = '800 36px "Segoe UI", system-ui, sans-serif';
  g.textAlign = 'center'; g.textBaseline = 'middle';
  g.fillText('Share & Follow @elekngganteng 🛡️', 0, 2);
  g.restore();

  drawSubtitle(g, 'Share ke teman kerja atau grup kantor ya!', t, B.END, '#34d399');
}}
"""

    pages = [
        ("01-hook.html", "IG4 Hook", s1),
        ("02-three-data.html", "IG4 Three Data", s2),
        ("03-solution.html", "IG4 Solution", s3),
        ("04-cta.html", "IG4 CTA", s4),
    ]
    for fn, title, js in pages:
        (scenes_dir / fn).write_text(make_page(title, js), encoding="utf-8")

    shutil.copy2(SFX_LIB / "synth whoosh short.wav", proj / "audio" / "whoosh.wav")
    audio_list = [{"file": "audio/vo.wav", "start": 0, "volume": 1.0}]
    for s in info["scenes"][1:]:
        audio_list.append({"file": "audio/whoosh.wav", "start": max(0, round(s["start"] - 0.15, 2)), "volume": 0.18})

    project_json = {
        "fps": 30,
        "qp": 20,
        "scenes": [f"scenes/{fn}" for fn, _, _ in pages],
        "audio": audio_list,
    }
    (proj / "project.json").write_text(json.dumps(project_json, indent=2), encoding="utf-8")


def build_ig5(info):
    proj = BASE / "reels_ig5_paket_gratis"
    scenes_dir = proj / "scenes"
    sc = {s["slug"]: s for s in info["scenes"]}
    accent = "#10b981"
    accent_bg = "rgba(16,185,129,0.18)"
    glow = "rgba(16,185,129,0.22)"

    # 01-hook
    d1 = sc["01-hook"]["scene_dur"]
    s1 = f"""
const B = {{ head: 0.1, box: 0.9, END: {d1} }};
window.EVENTS = [{{ name: 'pop', t: B.box }}];
function draw(g, t) {{
  drawBg(g, t, '{accent}', '{glow}');
  drawHeader(g, 'PAKET GRATIS • ADMIN & GURU', '{accent}', '{accent_bg}', 0, 4, t, B.END);

  const kh = outCubic(prog(t, B.head, B.head + 0.5));
  g.save(); g.globalAlpha = kh;
  g.fillStyle = '#f8fafc'; g.font = '800 74px "Segoe UI", system-ui, sans-serif';
  drawWrapped(g, 'Biar Minggu Depan Nggak Lembur Lagi...', 84, 410 + (1 - kh) * 35, W - 210, 90);
  g.restore();

  const kb = outBack(prog(t, B.box, B.box + 0.55));
  g.save(); g.globalAlpha = clamp(kb);
  const by = 780 + (1 - kb) * 50;
  roundRect(g, 84, by, W - 210, 320, 32);
  g.fillStyle = 'rgba(16,185,129,0.14)'; g.fill();
  g.strokeStyle = '#10b981'; g.lineWidth = 3; g.stroke();
  g.fillStyle = '#34d399'; g.font = '800 32px "Segoe UI", system-ui, sans-serif';
  g.fillText('🎁 1 PAKET GRATIS BUAT KAMU:', 124, by + 76);
  g.fillStyle = '#f8fafc'; g.font = '700 40px "Segoe UI", system-ui, sans-serif';
  g.fillText('• Template Google Sheets Rapi', 124, by + 165);
  g.fillText('• 10 Prompt AI Siap Copy-Paste', 124, by + 235);
  g.restore();

  drawSubtitle(g, 'Biar nggak lembur lagi minggu depan, saya bikinin 1 paket gratis.', t, B.END, '{accent}');
}}
"""

    # 02-sheets-preview
    d2 = sc["02-sheets-preview"]["scene_dur"]
    s2 = f"""
const B = {{ head: 0.1, table: 0.45, stamp: 3.0, END: {d2} }};
window.EVENTS = [{{ name: 'pop', t: B.table }}, {{ name: 'tick', t: B.stamp }}];
function draw(g, t) {{
  drawBg(g, t, '{accent}', '{glow}');
  drawHeader(g, 'ISI #1 • GOOGLE SHEETS', '{accent}', '{accent_bg}', 1, 4, t, B.END);

  g.fillStyle = '#f8fafc'; g.font = '800 60px "Segoe UI", system-ui, sans-serif';
  drawWrapped(g, 'Template Rekap Tugas Harian + Auto-Timestamp', 84, 355, W - 210, 74);

  const kt = outBack(prog(t, B.table, B.table + 0.55));
  g.save(); g.globalAlpha = clamp(kt);
  const ty = 550 + (1 - kt) * 45;
  roundRect(g, 84, ty, W - 210, 560, 26);
  g.fillStyle = '#0f172a'; g.fill();
  g.strokeStyle = '#10b981'; g.lineWidth = 3; g.stroke();

  // Sheet header bar
  roundRect(g, 84, ty, W - 210, 76, 26);
  g.fillStyle = '#059669'; g.fill();
  g.fillStyle = '#ffffff'; g.font = '700 28px "Segoe UI", system-ui, sans-serif';
  g.fillText('📊 Tugas_Harian   |   Ringkasan Otomatis', 118, ty + 48);

  const rows = [
    ['Rekap laporan bulanan', 'Selesai', '09:14 ✓'],
    ['Kirim surat undangan', 'Proses', '—'],
    ['Update data siswa/klien', 'Selesai', '10:32 ✓'],
  ];
  rows.forEach((r, i) => {{
    const ry = ty + 145 + i * 115;
    roundRect(g, 114, ry - 44, W - 270, 88, 16);
    g.fillStyle = 'rgba(255,255,255,0.05)'; g.fill();
    g.fillStyle = '#f8fafc'; g.font = '600 30px "Segoe UI", system-ui, sans-serif';
    g.fillText(r[0], 138, ry + 10);

    const isDone = r[1] === 'Selesai';
    roundRect(g, 560, ry - 26, 145, 52, 26);
    g.fillStyle = isDone ? 'rgba(16,185,129,0.22)' : 'rgba(245,158,11,0.22)'; g.fill();
    g.fillStyle = isDone ? '#34d399' : '#fbbf24';
    g.font = '700 24px "Segoe UI", system-ui, sans-serif';
    g.textAlign = 'center';
    g.fillText(r[1], 632, ry + 8);
    g.textAlign = 'left';

    if (isDone) {{
      const ks = outCubic(prog(t, B.stamp + i * 0.2, B.stamp + 0.5 + i * 0.2));
      g.globalAlpha = clamp(kt) * ks;
      g.fillStyle = '#6ee7b7'; g.font = '700 24px "Segoe UI", system-ui, sans-serif';
      g.fillText(r[2], 730, ry + 8);
      g.globalAlpha = clamp(kt);
    }}
  }});

  // Summary strip
  roundRect(g, 114, ty + 465, W - 270, 68, 16);
  g.fillStyle = 'rgba(16,185,129,0.16)'; g.fill();
  g.fillStyle = '#a7f3d0'; g.font = '700 28px "Segoe UI", system-ui, sans-serif';
  g.fillText('⚡ Progres Otomatis: 67% Selesai  •  Bonus Apps Script', 142, ty + 509);
  g.restore();

  drawSubtitle(g, 'Sudah ada ringkasan otomatis + bonus skrip Apps Script auto-timestamp.', t, B.END, '{accent}');
}}
"""

    # 03-prompts-preview
    d3 = sc["03-prompts-preview"]["scene_dur"]
    s3 = f"""
const B = {{ c1: 0.4, c2: 2.8, c3: 5.2, badge: 7.4, END: {d3} }};
window.EVENTS = [{{ name: 'pop', t: B.c1 }}, {{ name: 'pop', t: B.c2 }}, {{ name: 'pop', t: B.c3 }}];
function draw(g, t) {{
  drawBg(g, t, '#38bdf8', 'rgba(56,189,248,0.20)');
  drawHeader(g, 'ISI #2 • 10 PROMPT AI', '#38bdf8', 'rgba(56,189,248,0.16)', 2, 4, t, B.END);

  g.fillStyle = '#f8fafc'; g.font = '800 60px "Segoe UI", system-ui, sans-serif';
  drawWrapped(g, '10 Prompt AI Siap Pakai Buat Admin, Guru & UMKM', 84, 355, W - 210, 74);

  const cards = [
    {{ icon: '01', title: 'Surat Resmi & Undangan 30 Detik', sub: 'Bahasa baku, rapi, lengkap tabel jadwal', at: B.c1 }},
    {{ icon: '02', title: 'Ringkas Notulen & Action Items', sub: 'Otomatis jadi tabel tugas & penanggung jawab', at: B.c2 }},
    {{ icon: '03', title: 'Bikin Rumus & Apps Script Otomatis', sub: 'Tanpa perlu jago coding — tinggal copy', at: B.c3 }},
  ];

  cards.forEach((c, idx) => {{
    const k = outBack(prog(t, c.at, c.at + 0.5));
    if (k <= 0.01) return;
    g.save(); g.globalAlpha = clamp(k);
    const y = 540 + idx * 230 + (1 - k) * 40;
    roundRect(g, 84, y, W - 210, 195, 24);
    g.fillStyle = 'rgba(255,255,255,0.06)'; g.fill();
    g.strokeStyle = 'rgba(56,189,248,0.45)'; g.lineWidth = 2; g.stroke();
    roundRect(g, 114, y + 52, 84, 84, 20);
    g.fillStyle = '#0284c7'; g.fill();
    g.fillStyle = '#ffffff'; g.font = '800 36px "Segoe UI", system-ui, sans-serif';
    g.textAlign = 'center'; g.textBaseline = 'middle';
    g.fillText(c.icon, 156, y + 95);
    g.textAlign = 'left'; g.textBaseline = 'alphabetic';
    g.fillStyle = '#f8fafc'; g.font = '800 34px "Segoe UI", system-ui, sans-serif';
    g.fillText(c.title, 224, y + 84);
    g.fillStyle = '#cbd5e1'; g.font = '500 28px "Segoe UI", system-ui, sans-serif';
    g.fillText(c.sub, 224, y + 136);
    g.restore();
  }});

  const kb = outBack(prog(t, B.badge, B.badge + 0.5));
  if (kb > 0.01) {{
    g.save(); g.globalAlpha = clamp(kb);
    roundRect(g, 84, 1255, W - 210, 115, 22);
    g.fillStyle = 'rgba(56,189,248,0.16)'; g.fill();
    g.strokeStyle = '#38bdf8'; g.lineWidth = 2; g.stroke();
    g.fillStyle = '#e0f2fe'; g.font = '700 32px "Segoe UI", system-ui, sans-serif';
    g.fillText('✨ Tinggal copy & ganti bagian dalam [kurung]!', 118, 1323);
    g.restore();
  }}

  drawSubtitle(g, '10 Prompt siap pakai — tinggal copy & ganti bagian dalam kurung.', t, B.END, '#38bdf8');
}}
"""

    # 04-cta
    d4 = sc["04-cta"]["scene_dur"]
    s4 = f"""
const B = {{ head: 0.1, mau: 0.85, END: {d4} }};
window.EVENTS = [{{ name: 'pop', t: B.mau }}];
function draw(g, t) {{
  drawBg(g, t, '{accent}', '{glow}');
  drawHeader(g, 'GRATIS • AMBIL SEKARANG', '{accent}', '{accent_bg}', 3, 4, t, B.END);

  const kh = outCubic(prog(t, B.head, B.head + 0.5));
  g.save(); g.globalAlpha = kh;
  g.fillStyle = '#f8fafc'; g.font = '800 72px "Segoe UI", system-ui, sans-serif';
  drawWrapped(g, 'Mau Paket Gratisnya?', 84, 460 + (1 - kh) * 30, W - 210, 86);
  g.fillStyle = '#cbd5e1'; g.font = '600 40px "Segoe UI", system-ui, sans-serif';
  g.fillText('1. Follow @elekngganteng', 84, 610);
  g.fillText('2. Komen kata kunci di bawah 👇', 84, 675);
  g.restore();

  const km = outBack(prog(t, B.mau, B.mau + 0.55));
  const pulse = 1 + Math.sin(t * 5.5) * 0.035;
  g.save();
  g.globalAlpha = clamp(km);
  g.translate(W / 2 - 20, 960);
  g.scale(pulse, pulse);
  roundRect(g, -290, -95, 580, 190, 95);
  const grad = g.createLinearGradient(-290, 0, 290, 0);
  grad.addColorStop(0, '#059669'); grad.addColorStop(1, '#10b981');
  g.fillStyle = grad; g.fill();
  g.fillStyle = '#ffffff'; g.font = '900 72px "Segoe UI", system-ui, sans-serif';
  g.textAlign = 'center'; g.textBaseline = 'middle';
  g.fillText('KOMEN “MAU”', 0, 4);
  g.restore();

  g.fillStyle = '#6ee7b7'; g.font = '700 34px "Segoe UI", system-ui, sans-serif';
  g.textAlign = 'center';
  g.fillText('Link akses langsung saya kirim ke DM! 📩', W / 2 - 20, 1140);
  g.textAlign = 'left';

  drawSubtitle(g, 'Follow + komen MAU di bawah, link langsung masuk DM!', t, B.END, '{accent}');
}}
"""

    pages = [
        ("01-hook.html", "IG5 Hook", s1),
        ("02-sheets-preview.html", "IG5 Sheets", s2),
        ("03-prompts-preview.html", "IG5 Prompts", s3),
        ("04-cta.html", "IG5 CTA", s4),
    ]
    for fn, title, js in pages:
        (scenes_dir / fn).write_text(make_page(title, js), encoding="utf-8")

    shutil.copy2(SFX_LIB / "synth whoosh short.wav", proj / "audio" / "whoosh.wav")
    audio_list = [{"file": "audio/vo.wav", "start": 0, "volume": 1.0}]
    for s in info["scenes"][1:]:
        audio_list.append({"file": "audio/whoosh.wav", "start": max(0, round(s["start"] - 0.15, 2)), "volume": 0.18})

    project_json = {
        "fps": 30,
        "qp": 20,
        "scenes": [f"scenes/{fn}" for fn, _, _ in pages],
        "audio": audio_list,
    }
    (proj / "project.json").write_text(json.dumps(project_json, indent=2), encoding="utf-8")


if __name__ == "__main__":
    timings = json.loads(TIMINGS_PATH.read_text(encoding="utf-8"))
    build_ig2(timings["reels_ig2_prompt_ptf"])
    build_ig4(timings["reels_ig4_data_aman"])
    build_ig5(timings["reels_ig5_paket_gratis"])
    print("BUILT_ALL_3_MOTLAB_REELS")
