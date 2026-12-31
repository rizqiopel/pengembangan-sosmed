import json
import shutil
from pathlib import Path

BASE = Path(r"H:\01_Projects\00_pengembangan_sosmed\konten\batch_31_des_2_jan")
SFX_LIB = Path(r"H:\01_Projects\00_pengembangan_sosmed\konten\minggu_1\_sfx_lib")
TIMINGS_PATH = BASE / "vo_timings.json"

COMMON_HEAD = r"""<!doctype html>
<html lang="id"><head><meta charset="utf-8"><title>__TITLE__</title>
<style>
  html, body { margin: 0; height: 100%; background: #000; display: grid; place-items: center; overflow: hidden; }
  canvas { display: block; width: min(100vw, 100vh * 9 / 16); aspect-ratio: 9 / 16; }
</style></head><body><canvas id="c"></canvas>
<script>
window._motlabReadyResolve = null;
window.ready = new Promise(r => { window._motlabReadyResolve = r; });
</script>
<script type="module">
import { ease, spring, prog, lerp, clamp } from '/__motlab/motion.js';
import { camera } from '/__motlab/camera.js';

const W = 1080, H = 1920;
const params = new URLSearchParams(location.search), SCALE = parseFloat(params.get('scale') || '1');
const cv = document.querySelector('#c'), ctx = cv.getContext('2d');
cv.width = Math.round(W * SCALE); cv.height = Math.round(H * SCALE);

const outCubic = ease.outCubic;
const outBack = ease.outBack;
const inOutCubic = ease.inOutCubic;

function roundRect(g, x, y, w, h, r) {
  r = Math.min(r, Math.abs(w) / 2, Math.abs(h) / 2);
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

function drawDarkBg(g, accentRgba) {
  g.fillStyle = '#111318';
  g.fillRect(-120, -120, W + 240, H + 240);
  const rg = g.createRadialGradient(W * 0.5, 380, 40, W * 0.5, 380, 780);
  rg.addColorStop(0, accentRgba);
  rg.addColorStop(1, 'rgba(17,19,24,0)');
  g.fillStyle = rg;
  g.fillRect(-120, -120, W + 240, H + 240);
}

function drawLightBg(g, warm = false) {
  g.fillStyle = warm ? '#F5F2EA' : '#F2F5F9';
  g.fillRect(-120, -120, W + 240, H + 240);
  const lg = g.createLinearGradient(0, 0, 0, 520);
  lg.addColorStop(0, warm ? '#EDE8DA' : '#E6EEF8');
  lg.addColorStop(1, warm ? 'rgba(245,242,234,0)' : 'rgba(242,245,249,0)');
  g.fillStyle = lg;
  g.fillRect(-120, -120, W + 240, 640);
}

function drawTopHud(g, tag, isDark, sceneIdx, sceneCount, t, total, accentHex) {
  g.fillStyle = isDark ? '#111318' : '#F2F5F9';
  g.fillRect(0, 0, W, 246);

  const barX = 76, barW = W - 152, gap = 10;
  const segW = (barW - gap * (sceneCount - 1)) / sceneCount;
  for (let i = 0; i < sceneCount; i++) {
    const sx = barX + i * (segW + gap);
    roundRect(g, sx, 148, segW, 8, 4);
    g.fillStyle = isDark ? 'rgba(255,255,255,0.16)' : 'rgba(15,23,42,0.12)';
    g.fill();
    const p = i < sceneIdx ? 1 : (i === sceneIdx ? clamp(t / total) : 0);
    if (p > 0) {
      roundRect(g, sx, 148, segW * p, 8, 4);
      g.fillStyle = accentHex;
      g.fill();
    }
  }

  g.font = '800 24px "Segoe UI", system-ui, sans-serif';
  const tw = g.measureText(tag).width;
  roundRect(g, 76, 184, tw + 40, 48, 10);
  if (isDark) {
    g.fillStyle = 'rgba(239,68,68,0.22)';
    if (accentHex === '#F59E0B') g.fillStyle = 'rgba(245,158,11,0.22)';
  } else {
    g.fillStyle = accentHex === '#0284C7' ? '#E0F2FE' : (accentHex === '#D97706' ? '#FEF3C7' : '#DCFCE7');
  }
  g.fill();

  g.fillStyle = isDark ? (accentHex === '#F59E0B' ? '#FCD34D' : '#FCA5A5') : accentHex;
  g.textAlign = 'left';
  g.textBaseline = 'middle';
  g.fillText(tag, 96, 208);

  g.textAlign = 'right';
  g.fillStyle = isDark ? 'rgba(241,245,249,0.78)' : '#475569';
  g.font = '700 25px "Segoe UI", system-ui, sans-serif';
  g.fillText('@elekngganteng', W - 76, 208);
  g.textBaseline = 'alphabetic';
  g.textAlign = 'left';
}

function drawCaptionBar(g, text, isDark, accentHex) {
  const bx = 76, by = 1475, bw = 825, bh = 122;
  roundRect(g, bx, by, bw, bh, 20);
  g.fillStyle = isDark ? 'rgba(15,23,42,0.94)' : '#14171A';
  g.fill();
  g.strokeStyle = accentHex;
  g.lineWidth = 3;
  g.stroke();

  g.fillStyle = '#F8FAFC';
  g.font = '700 27px "Segoe UI", system-ui, sans-serif';
  drawWrapped(g, text, bx + 26, by + 48, bw - 52, 36, 'left');
}

function drawCursor(g, x, y, clickK = 0) {
  g.save();
  g.translate(x, y);
  if (clickK > 0 && clickK < 1) {
    const r = lerp(12, 58, outCubic(clickK));
    g.beginPath();
    g.arc(4, 4, r, 0, Math.PI * 2);
    g.strokeStyle = `rgba(16, 185, 129, ${1 - clickK})`;
    g.lineWidth = 5;
    g.stroke();
  }
  const sc = clickK > 0 && clickK < 0.35 ? 0.85 : 1.0;
  g.scale(sc, sc);
  g.beginPath();
  g.moveTo(0, 0);
  g.lineTo(0, 46);
  g.lineTo(13, 35);
  g.lineTo(23, 54);
  g.lineTo(32, 49);
  g.lineTo(22, 31);
  g.lineTo(37, 31);
  g.closePath();
  g.fillStyle = '#111827';
  g.fill();
  g.lineWidth = 4;
  g.strokeStyle = '#FFFFFF';
  g.stroke();
  g.restore();
}
"""

COMMON_TAIL = r"""
window.TOTAL = B.END;
window.renderAt = function(t) {
  ctx.setTransform(SCALE, 0, 0, SCALE, 0, 0);
  ctx.clearRect(0, 0, W, H);
  draw(ctx, clamp(t, 0, B.END));
};
if (params.has('t')) window.renderAt(parseFloat(params.get('t')));
document.fonts.ready.catch(() => {}).then(() => {
  if (window._motlabReadyResolve) window._motlabReadyResolve(true);
});
</script></body></html>
"""


def make_page(title: str, body_js: str) -> str:
    return COMMON_HEAD.replace("__TITLE__", title) + body_js + COMMON_TAIL


def setup_audio_and_project(proj: Path, pages: list, info: dict, extra_sfx: list):
    (proj / "audio").mkdir(parents=True, exist_ok=True)
    shutil.copy2(SFX_LIB / "synth whoosh short.wav", proj / "audio" / "whoosh.wav")
    shutil.copy2(SFX_LIB / "synth pop.wav", proj / "audio" / "pop.wav")
    shutil.copy2(SFX_LIB / "synth thud.wav", proj / "audio" / "thud.wav")

    audio_list = [{"file": "audio/vo.wav", "start": 0, "volume": 1.0}]
    for s in info["scenes"][1:]:
        audio_list.append({
            "file": "audio/whoosh.wav",
            "start": max(0, round(s["start"] - 0.12, 2)),
            "volume": 0.20,
        })
    for sfx_file, abs_time, vol in extra_sfx:
        audio_list.append({
            "file": f"audio/{sfx_file}",
            "start": round(abs_time, 2),
            "volume": vol,
        })

    project_json = {
        "fps": 30,
        "qp": 20,
        "scenes": [f"scenes/{fn}" for fn, _, _ in pages],
        "audio": audio_list,
    }
    (proj / "project.json").write_text(json.dumps(project_json, indent=2), encoding="utf-8")


# ==============================================================================
# REEL 1: B2-IG3 — DEMO SISTEM REKAP 2027 (PINTU GUDANG "MAU")
# ==============================================================================
def build_b2_ig3(info: dict):
    proj = BASE / "reels_b2_ig3_rekap_2027"
    scenes_dir = proj / "scenes"
    scenes_dir.mkdir(parents=True, exist_ok=True)
    sc = {s["slug"]: s for s in info["scenes"]}

    d1 = sc["01-hook"]["scene_dur"]
    s1 = f"""
const B = {{ cards: 0.25, stamp: 2.2, preview: 5.4, END: {d1} }};
window.EVENTS = [{{ name: 'thud', t: B.stamp }}, {{ name: 'pop', t: B.preview }}];
const cam = camera({{
  width: W, height: H,
  keys: [[0, {{ x: W/2, y: H/2, zoom: 1.02 }}], [B.stamp, {{ x: W/2, y: H/2, zoom: 1.06 }}]],
  shake: [{{ from: B.stamp, to: B.stamp + 0.42, amount: 18, turn: 0.8, speed: 16 }}]
}});
const sp = spring({{ stiffness: 220, damping: 15 }});

function draw(g, t) {{
  cam.apply(g, t, {{ scale: SCALE }});
  drawDarkBg(g, 'rgba(239,68,68,0.22)');

  const kh = outCubic(prog(t, 0, 0.4));
  g.save(); g.globalAlpha = kh;
  roundRect(g, 76, 276, 210, 82, 14);
  g.fillStyle = '#DC2626'; g.fill();
  g.fillStyle = '#FFFFFF'; g.font = '900 52px "Segoe UI", system-ui, sans-serif';
  g.fillText('STOP!', 102, 336);

  g.fillStyle = '#F8FAFC'; g.font = '900 54px "Segoe UI", system-ui, sans-serif';
  drawWrapped(g, 'Jangan Bikin File Rekap 2027 dari Nol Lagi!', 76, 428, W - 160, 66);
  g.restore();

  // Messy blank grid mockups symbolizing manual building from scratch
  const labels = ['Sheet_Kosong_v1', 'Rumus_Error_#REF', 'Margin_PDF_Kepotong', 'Catat_Jam_Manual'];
  labels.forEach((lbl, i) => {{
    const k = clamp(sp(Math.max(0, t - (B.cards + i * 0.16))));
    if (k <= 0.01) return;
    const col = i % 2, row = Math.floor(i / 2);
    const cw = 446, ch = 175, gx = 76 + col * 470, gy = 605 + row * 200;
    g.save();
    g.translate(gx + cw/2, gy + ch/2);
    g.scale(k, k);
    roundRect(g, -cw/2, -ch/2, cw, ch, 18);
    g.fillStyle = '#1E2430'; g.fill();
    g.strokeStyle = '#475569'; g.lineWidth = 2.5; g.stroke();
    roundRect(g, -cw/2 + 22, -ch/2 + 22, 62, 42, 8);
    g.fillStyle = '#7F1D1D'; g.fill();
    g.fillStyle = '#FECACA'; g.font = '900 20px Consolas, monospace';
    g.fillText('✕', -cw/2 + 43, -ch/2 + 50);
    g.fillStyle = '#F1F5F9'; g.font = '800 25px "Segoe UI", system-ui, sans-serif';
    g.fillText(lbl, -cw/2 + 22, -ch/2 + 106);
    g.fillStyle = '#94A3B8'; g.font = '600 20px Consolas, monospace';
    g.fillText('makan waktu berjam-jam', -cw/2 + 22, -ch/2 + 142);
    g.restore();
  }});

  if (t >= B.stamp && t < B.preview) {{
    const ks = outBack(prog(t, B.stamp, B.stamp + 0.32));
    g.save();
    g.translate(W/2 - 10, 815);
    g.rotate(-0.08);
    g.scale(lerp(1.5, 1.0, clamp(ks)), lerp(1.5, 1.0, clamp(ks)));
    roundRect(g, -390, -72, 780, 144, 22);
    g.fillStyle = 'rgba(185,28,28,0.96)'; g.fill();
    g.strokeStyle = '#FCA5A5'; g.lineWidth = 5; g.stroke();
    g.fillStyle = '#FFFFFF'; g.font = '900 44px "Segoe UI", system-ui, sans-serif';
    g.textAlign = 'center'; g.textBaseline = 'middle';
    g.fillText('✕  MANUAL = BIKIN LEMBUR!', 0, 4);
    g.restore();
  }}

  if (t >= B.preview) {{
    const kp = outBack(prog(t, B.preview, B.preview + 0.42));
    g.save(); g.globalAlpha = clamp(kp);
    const py = 1045 + (1 - kp) * 40;
    roundRect(g, 76, py, W - 160, 220, 22);
    g.fillStyle = '#064E3B'; g.fill();
    g.strokeStyle = '#34D399'; g.lineWidth = 4; g.stroke();
    g.fillStyle = '#6EE7B7'; g.font = '900 25px "Segoe UI", system-ui, sans-serif';
    g.fillText('⚡ PAKET GRATIS: SISTEM REKAP 2027', 112, py + 58);
    g.fillStyle = '#FFFFFF'; g.font = '800 34px "Segoe UI", system-ui, sans-serif';
    drawWrapped(g, 'Ubah status jadi "Selesai" → Jam, KPI & PDF jalan otomatis!', 112, py + 118, W - 230, 46);
    g.restore();
  }}

  g.setTransform(SCALE, 0, 0, SCALE, 0, 0);
  drawTopHud(g, 'DEMO SISTEM REKAP 2027', true, 0, 4, t, B.END, '#EF4444');
  drawCaptionBar(g, 'STOP bikin rekap 2027 dari nol! Lihat sistem otomatis ini jalan sendiri.', true, '#EF4444');
}}
"""

    d2 = sc["02-auto-timestamp"]["scene_dur"]
    s2 = f"""
const B = {{ win: 0.12, move: 4.2, click: 5.6, badge: 6.9, END: {d2} }};
window.EVENTS = [{{ name: 'pop', t: B.click }}, {{ name: 'pop', t: B.badge }}];
const cam = camera({{
  width: W, height: H,
  keys: [
    [0, {{ x: W/2, y: H/2, zoom: 1.0 }}],
    [4.1, {{ x: W/2, y: H/2, zoom: 1.0 }}],
    [5.4, {{ x: W/2, y: 880, zoom: 1.04 }}, 'inOutCubic'],
    [8.2, {{ x: W/2, y: 880, zoom: 1.04 }}],
    [9.4, {{ x: W/2, y: H/2, zoom: 1.0 }}, 'inOutCubic']
  ]
}});

function draw(g, t) {{
  cam.apply(g, t, {{ scale: SCALE }});
  drawLightBg(g, false);

  g.save();
  g.globalAlpha = clamp(1 - (cam.at(t).zoom - 1) / 0.06);
  g.fillStyle = '#0F172A'; g.font = '900 48px "Segoe UI", system-ui, sans-serif';
  drawWrapped(g, '1. Tab Data_Master_2027: Auto-Timestamp Aktif!', 76, 304, W - 160, 58);
  g.restore();

  const wy = 428, ww = W - 152, wh = 660;
  roundRect(g, 76, wy, ww, wh, 22);
  g.fillStyle = '#FFFFFF'; g.fill();
  g.strokeStyle = '#CBD5E1'; g.lineWidth = 3; g.stroke();

  roundRect(g, 76, wy, ww, 66, 22);
  g.fillStyle = '#0F9D58'; g.fill();
  g.fillStyle = '#FFFFFF'; g.font = '800 24px "Segoe UI", system-ui, sans-serif';
  g.fillText('⊞  Sistem_Rekap_2027.xlsx  •  onEdit() Aktif', 106, wy + 42);

  // Header row
  g.fillStyle = '#E2E8F0';
  g.fillRect(79, wy + 68, ww - 6, 56);
  g.fillStyle = '#1E293B'; g.font = '800 20px "Segoe UI", system-ui, sans-serif';
  g.fillText('C • Nama Tugas', 102, wy + 104);
  g.fillText('G • Status', 518, wy + 104);
  g.fillText('I • Waktu Selesai', 705, wy + 104);

  const isDone = t >= B.click;
  const rows = [
    ['Surat Edaran Sem. Genap', 'Selesai', '2027-01-04 10:15', true],
    ['Tutup Buku Kas Minggu 1', 'Selesai', '2027-01-07 15:42', true],
    ['Rekonsiliasi Tagihan PLN', isDone ? 'Selesai' : 'Proses', isDone ? '2027-01-24 14:20 ✨' : '(kosong)', isDone],
    ['Backup Folder Mingguan', 'Belum', '(kosong)', false],
  ];

  rows.forEach((r, i) => {{
    const ry = wy + 124 + i * 114;
    g.fillStyle = (i === 2 && isDone) ? '#ECFDF5' : (i % 2 === 1 ? '#F8FAFC' : '#FFFFFF');
    g.fillRect(79, ry, ww - 6, 114);
    g.strokeStyle = '#E2E8F0'; g.lineWidth = 2;
    g.beginPath(); g.moveTo(79, ry + 114); g.lineTo(76 + ww - 3, ry + 114); g.stroke();

    g.fillStyle = '#0F172A'; g.font = '700 23px "Segoe UI", system-ui, sans-serif';
    g.fillText(r[0], 102, ry + 66);

    // Status pill
    roundRect(g, 512, ry + 34, 158, 48, 10);
    g.fillStyle = r[1] === 'Selesai' ? '#DCFCE7' : (r[1] === 'Proses' ? '#FEF3C7' : '#F1F5F9');
    g.fill();
    g.strokeStyle = r[1] === 'Selesai' ? '#059669' : (r[1] === 'Proses' ? '#D97706' : '#94A3B8');
    g.lineWidth = 2; g.stroke();
    g.fillStyle = r[1] === 'Selesai' ? '#065F46' : (r[1] === 'Proses' ? '#92400E' : '#475569');
    g.font = '800 21px "Segoe UI", system-ui, sans-serif';
    g.fillText(r[1] + ' ▾', 534, ry + 66);

    // Timestamp col
    if (i === 2 && isDone) {{
      const k = clamp(outBack(prog(t, B.click, B.click + 0.45)));
      g.save();
      g.globalAlpha = k;
      roundRect(g, 696, ry + 32, 260, 52, 10);
      g.fillStyle = '#D1FAE5'; g.fill();
      g.strokeStyle = '#10B981'; g.lineWidth = 2.5; g.stroke();
      g.fillStyle = '#065F46'; g.font = '800 18.5px Consolas, monospace';
      g.fillText(r[2], 710, ry + 65);
      g.restore();
    }} else {{
      g.fillStyle = r[3] ? '#065F46' : '#94A3B8';
      g.font = r[3] ? '700 19px Consolas, monospace' : '600 19px "Segoe UI", sans-serif';
      g.fillText(r[2], 705, ry + 66);
    }}
  }});

  // Bottom active tab indicator
  roundRect(g, 76, wy + wh - 66, ww, 66, 16);
  g.fillStyle = '#F1F5F9'; g.fill();
  roundRect(g, 104, wy + wh - 56, 286, 46, 10);
  g.fillStyle = '#FFFFFF'; g.fill();
  g.strokeStyle = '#0F9D58'; g.lineWidth = 2.5; g.stroke();
  g.fillStyle = '#0F9D58'; g.font = '900 21px "Segoe UI", system-ui, sans-serif';
  g.fillText('📋 Data_Master_2027', 124, wy + wh - 25);

  // Apps Script callout
  if (t >= B.badge) {{
    const kb = outBack(prog(t, B.badge, B.badge + 0.42));
    g.save(); g.globalAlpha = clamp(kb);
    roundRect(g, 76, 1122, ww, 130, 20);
    g.fillStyle = '#0F172A'; g.fill();
    g.fillStyle = '#34D399'; g.font = '900 23px Consolas, monospace';
    g.fillText('⟨/⟩ Apps Script onEdit()', 108, 1175);
    g.fillStyle = '#E2E8F0'; g.font = '700 26px "Segoe UI", system-ui, sans-serif';
    g.fillText('Otomatis isi tanggal & jam begitu status jadi "Selesai"!', 108, 1221);
    g.restore();
  }}

  if (t >= B.move && t <= B.badge + 0.7) {{
    const mk = inOutCubic(prog(t, B.move, B.click - 0.08));
    drawCursor(g, lerp(860, 596, mk), lerp(1020, wy + 408, mk), prog(t, B.click, B.click + 0.5));
  }}

  g.setTransform(SCALE, 0, 0, SCALE, 0, 0);
  drawTopHud(g, 'AUTO-TIMESTAMP • APPS SCRIPT', false, 1, 4, t, B.END, '#059669');
  drawCaptionBar(g, 'Ubah Status jadi "Selesai" → Kolom Waktu Selesai otomatis terisi!', false, '#10B981');
}}
"""

    d3 = sc["03-dashboard-pdf"]["scene_dur"]
    s3 = f"""
const B = {{ dropClick: 2.4, menuOpen: 6.8, pdfClick: 8.6, toast: 8.9, END: {d3} }};
window.EVENTS = [{{ name: 'pop', t: B.dropClick }}, {{ name: 'pop', t: B.menuOpen }}, {{ name: 'pop', t: B.toast }}];

function draw(g, t) {{
  drawLightBg(g, false);
  drawTopHud(g, 'DASHBOARD & 1-KLIK PDF', false, 2, 4, t, B.END, '#059669');

  g.fillStyle = '#0F172A'; g.font = '900 46px "Segoe UI", system-ui, sans-serif';
  drawWrapped(g, '2. Dashboard Otomatis + 1-Klik Ekspor PDF ke Drive!', 76, 300, W - 160, 56);

  const wy = 432, ww = W - 152, wh = 710;
  roundRect(g, 76, wy, ww, wh, 22);
  g.fillStyle = '#FFFFFF'; g.fill();
  g.strokeStyle = '#CBD5E1'; g.lineWidth = 3; g.stroke();

  // Top menu bar with custom menu
  roundRect(g, 76, wy, ww, 62, 22);
  g.fillStyle = '#F1F5F9'; g.fill();
  g.fillStyle = '#475569'; g.font = '700 20px "Segoe UI", system-ui, sans-serif';
  g.fillText('File    Edit    Data    Extensions', 108, wy + 40);

  const menuActive = t >= B.menuOpen;
  roundRect(g, 470, wy + 10, 232, 44, 9);
  g.fillStyle = menuActive ? '#059669' : '#DCFCE7'; g.fill();
  g.strokeStyle = '#059669'; g.lineWidth = 2; g.stroke();
  g.fillStyle = menuActive ? '#FFFFFF' : '#065F46'; g.font = '900 20px "Segoe UI", system-ui, sans-serif';
  g.fillText('⚡ Rekap 2027 ▾', 494, wy + 39);

  // Month selector C4
  const isFeb = t >= B.dropClick;
  const sw = outCubic(prog(t, B.dropClick, B.dropClick + 0.55));
  g.fillStyle = '#475569'; g.font = '800 23px "Segoe UI", system-ui, sans-serif';
  g.fillText('Sel C4 • Bulan:', 108, wy + 126);
  roundRect(g, 290, wy + 90, 290, 54, 12);
  g.fillStyle = isFeb ? '#DCFCE7' : '#F8FAFC'; g.fill();
  g.strokeStyle = isFeb ? '#059669' : '#94A3B8'; g.lineWidth = 2.5; g.stroke();
  g.fillStyle = '#0F172A'; g.font = '900 24px "Segoe UI", system-ui, sans-serif';
  g.fillText(isFeb ? 'Februari 2027  ▾' : 'Januari 2027   ▾', 316, wy + 126);

  // KPI Boxes
  const kpiTot = Math.round(lerp(8, 6, sw));
  const kpiPct = Math.round(lerp(75, 67, sw));
  const kpiKas = isFeb ? 'Rp 1,74 Jt' : 'Rp 4,70 Jt';
  const kpis = [
    ['TOTAL TUGAS', kpiTot + ' item', '#ECFDF5', '#065F46'],
    ['SELESAI', kpiPct + '%', '#EFF6FF', '#1E40AF'],
    ['REALISASI', kpiKas, '#FEF3C7', '#92400E'],
  ];
  kpis.forEach((kp, i) => {{
    const kw = (ww - 96) / 3, kx = 108 + i * (kw + 16);
    roundRect(g, kx, wy + 168, kw, 118, 16);
    g.fillStyle = kp[2]; g.fill();
    g.fillStyle = kp[3]; g.font = '800 17px "Segoe UI", system-ui, sans-serif';
    g.fillText(kp[0], kx + 18, wy + 206);
    g.font = '900 32px "Segoe UI", system-ui, sans-serif';
    g.fillText(kp[1], kx + 18, wy + 258);
  }});

  // Mini Bar Chart
  g.fillStyle = '#0F172A'; g.font = '800 22px "Segoe UI", system-ui, sans-serif';
  g.fillText('Rekap per Kategori (Otomatis Berubah)', 108, wy + 332);
  const cats = [
    ['Administrasi Surat', lerp(0.82, 0.55, sw)],
    ['Rekap Keuangan', lerp(0.66, 0.78, sw)],
    ['Laporan Kegiatan', lerp(0.54, 0.40, sw)],
    ['Pengadaan & Inv.', lerp(0.45, 0.62, sw)],
  ];
  cats.forEach((c, idx) => {{
    const by = wy + 358 + idx * 72;
    g.fillStyle = '#334155'; g.font = '700 20px "Segoe UI", system-ui, sans-serif';
    g.fillText(c[0], 108, by + 22);
    roundRect(g, 336, by + 2, ww - 270, 26, 13);
    g.fillStyle = '#E2E8F0'; g.fill();
    roundRect(g, 336, by + 2, (ww - 270) * c[1], 26, 13);
    g.fillStyle = idx % 2 === 0 ? '#10B981' : '#0284C7'; g.fill();
  }});

  // Bottom tab strip
  roundRect(g, 76, wy + wh - 62, ww, 62, 16);
  g.fillStyle = '#F1F5F9'; g.fill();
  roundRect(g, 104, wy + wh - 52, 240, 42, 10);
  g.fillStyle = '#E2E8F0'; g.fill();
  g.fillStyle = '#475569'; g.font = '700 19px "Segoe UI", system-ui, sans-serif';
  g.fillText('Data_Master_2027', 124, wy + wh - 24);
  roundRect(g, 360, wy + wh - 52, 250, 42, 10);
  g.fillStyle = '#FFFFFF'; g.fill();
  g.strokeStyle = '#0F9D58'; g.lineWidth = 2.5; g.stroke();
  g.fillStyle = '#0F9D58'; g.font = '900 19px "Segoe UI", system-ui, sans-serif';
  g.fillText('📊 Tab_Ringkasan', 384, wy + wh - 24);

  // Dropdown menu popup
  if (t >= B.menuOpen) {{
    const km = outBack(prog(t, B.menuOpen, B.menuOpen + 0.35));
    g.save(); g.globalAlpha = clamp(km);
    roundRect(g, 470, wy + 64, 420, 174, 14);
    g.fillStyle = '#FFFFFF'; g.fill();
    g.strokeStyle = '#059669'; g.lineWidth = 3; g.stroke();
    const items = ['📊 Buka Tab Ringkasan', '➕ Tambah Input Hari Ini', '📄 Ekspor Ringkasan ke PDF'];
    items.forEach((it, idx) => {{
      const iy = wy + 74 + idx * 52;
      if (idx === 2) {{
        roundRect(g, 480, iy - 4, 400, 48, 9);
        g.fillStyle = t >= B.pdfClick ? '#059669' : '#ECFDF5'; g.fill();
      }}
      g.fillStyle = (idx === 2 && t >= B.pdfClick) ? '#FFFFFF' : (idx === 2 ? '#065F46' : '#334155');
      g.font = idx === 2 ? '900 20px "Segoe UI", "Segoe UI Emoji", system-ui, sans-serif' : '700 19.5px "Segoe UI", "Segoe UI Emoji", system-ui, sans-serif';
      g.fillText(it, 498, iy + 27);
    }});
    g.restore();
  }}

  // PDF Saved Toast
  if (t >= B.toast) {{
    const kt = outBack(prog(t, B.toast, B.toast + 0.42));
    g.save(); g.globalAlpha = clamp(kt);
    roundRect(g, 76, 1175, ww, 138, 20);
    g.fillStyle = '#064E3B'; g.fill();
    g.strokeStyle = '#34D399'; g.lineWidth = 3; g.stroke();
    g.fillStyle = '#6EE7B7'; g.font = '900 24px "Segoe UI", system-ui, sans-serif';
    g.fillText('✅ PDF A4 Landscape Tersimpan di Google Drive!', 108, 1228);
    g.fillStyle = '#E2E8F0'; g.font = '700 21px Consolas, monospace';
    g.fillText('Ringkasan_Rekap_2027_Februari_2027.pdf', 108, 1276);
    g.restore();
  }}

  // Cursor path: dropdown -> menu -> PDF item
  if (t < B.menuOpen) {{
    const k1 = inOutCubic(prog(t, 1.0, B.dropClick - 0.1));
    drawCursor(g, lerp(810, 440, k1), lerp(840, wy + 120, k1), prog(t, B.dropClick, B.dropClick + 0.45));
  }} else {{
    const k2 = inOutCubic(prog(t, B.menuOpen, B.pdfClick - 0.1));
    drawCursor(g, lerp(580, 710, k2), lerp(wy + 34, wy + 204, k2), prog(t, B.pdfClick, B.pdfClick + 0.45));
  }}

  drawCaptionBar(g, 'Pilih bulan di dropdown + 1 klik menu Rekap 2027 → PDF tersimpan ke Drive!', false, '#10B981');
}}
"""

    d4 = sc["04-cta"]["scene_dur"]
    s4 = f"""
const B = {{ card: 0.1, btn: 0.85, END: {d4} }};
window.EVENTS = [{{ name: 'pop', t: B.btn }}];

function draw(g, t) {{
  drawLightBg(g, true);
  drawTopHud(g, 'PAKET GRATIS • SIAP PAKAI', false, 3, 4, t, B.END, '#059669');

  const kc = outCubic(prog(t, B.card, B.card + 0.45));
  g.save(); g.globalAlpha = kc;
  g.fillStyle = '#14171A'; g.font = '900 58px "Segoe UI", system-ui, sans-serif';
  drawWrapped(g, 'Semua Sudah Saya Bundling GRATIS!', 76, 344, W - 170, 70);

  roundRect(g, 76, 515, W - 160, 385, 22);
  g.fillStyle = '#FFFFFF'; g.fill();
  g.strokeStyle = '#14171A'; g.lineWidth = 3.5; g.stroke();

  g.fillStyle = '#065F46'; g.font = '900 24px "Segoe UI", system-ui, sans-serif';
  g.fillText('🎁 ISI PAKET SISTEM REKAP 2027:', 112, 578);
  const items = [
    '✅ File Sistem_Rekap_2027.xlsx (1 Tab Master)',
    '✅ Kode Apps Script Siap Tempel (.gs)',
    '✅ Auto-Timestamp + 1-Klik Ekspor PDF',
    '✅ PDF 10 Prompt AI Harian Siap Pakai',
  ];
  g.fillStyle = '#1E293B'; g.font = '700 29px "Segoe UI", system-ui, sans-serif';
  items.forEach((it, idx) => g.fillText(it, 112, 650 + idx * 66));
  g.restore();

  if (t >= B.btn) {{
    const kb = outBack(prog(t, B.btn, B.btn + 0.42));
    const pulse = 1 + Math.sin(Math.max(0, t - B.btn - 0.5) * 4.2) * 0.025;
    g.save();
    g.translate(W/2, 1085);
    g.scale(clamp(kb) * pulse, clamp(kb) * pulse);
    roundRect(g, -350, -78, 700, 156, 26);
    g.fillStyle = '#F59E0B'; g.fill();
    g.strokeStyle = '#14171A'; g.lineWidth = 4; g.stroke();
    g.fillStyle = '#14171A'; g.font = '900 50px "Segoe UI", system-ui, sans-serif';
    g.textAlign = 'center'; g.textBaseline = 'middle';
    g.fillText('KOMEN "MAU" 👇', 0, 2);
    g.restore();

    g.fillStyle = '#475569'; g.font = '800 27px "Segoe UI", system-ui, sans-serif';
    g.textAlign = 'center';
    g.fillText('📌 Save untuk modal kerja Senin 4 Januari 2027', W/2, 1235);
    g.textAlign = 'left';
  }}

  drawCaptionBar(g, 'File Excel + Apps Script + 10 Prompt AI gratis — save & komen "MAU"!', false, '#F59E0B');
}}
"""

    pages = [
        ("01-hook.html", "B2-IG3 Scene 1 - Hook", s1),
        ("02-auto-timestamp.html", "B2-IG3 Scene 2 - Auto Timestamp", s2),
        ("03-dashboard-pdf.html", "B2-IG3 Scene 3 - Dashboard PDF", s3),
        ("04-cta.html", "B2-IG3 Scene 4 - CTA", s4),
    ]
    for fn, title, js in pages:
        (scenes_dir / fn).write_text(make_page(title, js), encoding="utf-8")

    extra_sfx = [
        ("thud.wav", sc["01-hook"]["start"] + 2.2, 0.42),
        ("pop.wav", sc["01-hook"]["start"] + 5.4, 0.28),
        ("pop.wav", sc["02-auto-timestamp"]["start"] + 5.6, 0.28),
        ("pop.wav", sc["02-auto-timestamp"]["start"] + 6.9, 0.26),
        ("pop.wav", sc["03-dashboard-pdf"]["start"] + 2.4, 0.26),
        ("pop.wav", sc["03-dashboard-pdf"]["start"] + 6.8, 0.26),
        ("pop.wav", sc["03-dashboard-pdf"]["start"] + 8.9, 0.30),
        ("pop.wav", sc["04-cta"]["start"] + 0.85, 0.30),
    ]
    setup_audio_and_project(proj, pages, info, extra_sfx)
    print(f"[OK] Built {proj.name} ({info['total']}s)")


# ==============================================================================
# REEL 2: B2-IG4 — STOP COPAS HASIL AI BARIS PER BARIS
# ==============================================================================
def build_b2_ig4(info: dict):
    proj = BASE / "reels_b2_ig4_ai_ke_tabel"
    scenes_dir = proj / "scenes"
    scenes_dir.mkdir(parents=True, exist_ok=True)
    sc = {s["slug"]: s for s in info["scenes"]}

    d1 = sc["01-hook"]["scene_dur"]
    s1 = f"""
const B = {{ rows: 0.2, stamp: 1.9, END: {d1} }};
window.EVENTS = [{{ name: 'thud', t: B.stamp }}];
const cam = camera({{
  width: W, height: H,
  keys: [[0, {{ x: W/2, y: H/2, zoom: 1.02 }}], [B.stamp, {{ x: W/2, y: H/2, zoom: 1.07 }}]],
  shake: [{{ from: B.stamp, to: B.stamp + 0.4, amount: 18, turn: 0.9, speed: 16 }}]
}});

function draw(g, t) {{
  cam.apply(g, t, {{ scale: SCALE }});
  drawDarkBg(g, 'rgba(239,68,68,0.22)');

  roundRect(g, 76, 286, 210, 84, 14);
  g.fillStyle = '#DC2626'; g.fill();
  g.fillStyle = '#FFFFFF'; g.font = '900 54px "Segoe UI", system-ui, sans-serif';
  g.fillText('STOP!', 102, 347);

  g.fillStyle = '#F8FAFC'; g.font = '900 56px "Segoe UI", system-ui, sans-serif';
  drawWrapped(g, 'Copy-Paste Hasil AI Satu Baris Satu Baris!', 76, 446, W - 160, 70);

  // Visual bars showing repetitive Ctrl+C / Ctrl+V loop
  for (let i = 0; i < 4; i++) {{
    const k = outCubic(prog(t, B.rows + i * 0.22, B.rows + i * 0.22 + 0.35));
    const ry = 690 + i * 116;
    g.save(); g.globalAlpha = k;
    roundRect(g, 76, ry, W - 160, 92, 16);
    g.fillStyle = '#1E2430'; g.fill();
    g.strokeStyle = '#475569'; g.lineWidth = 2; g.stroke();
    roundRect(g, 102, ry + 22, 160, 48, 10);
    g.fillStyle = '#334155'; g.fill();
    g.fillStyle = '#FCD34D'; g.font = '900 22px Consolas, monospace';
    g.fillText(`Ctrl+C #${{i + 1}}`, 118, ry + 54);
    g.fillStyle = '#94A3B8'; g.font = '800 28px "Segoe UI", sans-serif';
    g.fillText('→', 290, ry + 54);
    roundRect(g, 336, ry + 22, 160, 48, 10);
    g.fillStyle = '#7F1D1D'; g.fill();
    g.fillStyle = '#FECACA'; g.font = '900 22px Consolas, monospace';
    g.fillText(`Ctrl+V #${{i + 1}}`, 352, ry + 54);
    g.fillStyle = '#CBD5E1'; g.font = '700 23px "Segoe UI", sans-serif';
    g.fillText(`Baris ke-${{i + 1}} (lama!)`, 526, ry + 54);
    g.restore();
  }}

  if (t >= B.stamp) {{
    const ks = outBack(prog(t, B.stamp, B.stamp + 0.32));
    g.save();
    g.translate(W/2 - 10, 915);
    g.rotate(-0.09);
    g.scale(lerp(1.5, 1.0, clamp(ks)), lerp(1.5, 1.0, clamp(ks)));
    roundRect(g, -370, -70, 740, 140, 22);
    g.fillStyle = 'rgba(185,28,28,0.96)'; g.fill();
    g.strokeStyle = '#FCA5A5'; g.lineWidth = 5; g.stroke();
    g.fillStyle = '#FFFFFF'; g.font = '900 44px "Segoe UI", system-ui, sans-serif';
    g.textAlign = 'center'; g.textBaseline = 'middle';
    g.fillText('✕  BUANG WAKTU BANGET!', 0, 2);
    g.restore();
  }}

  g.setTransform(SCALE, 0, 0, SCALE, 0, 0);
  drawTopHud(g, 'TRIK AI → GOOGLE SHEETS', true, 0, 4, t, B.END, '#EF4444');
  drawCaptionBar(g, 'STOP copy-paste hasil AI satu baris satu baris ke Sheets!', true, '#EF4444');
}}
"""

    d2 = sc["02-before-mess"]["scene_dur"]
    s2 = f"""
const B = {{ ai: 0.15, paste: 5.5, warn: 7.4, END: {d2} }};
window.EVENTS = [{{ name: 'pop', t: B.paste }}, {{ name: 'thud', t: B.warn }}];

function draw(g, t) {{
  drawDarkBg(g, 'rgba(245,158,11,0.18)');
  drawTopHud(g, 'SEBELUM • MASALAH UMUM', true, 1, 4, t, B.END, '#F59E0B');

  g.fillStyle = '#F8FAFC'; g.font = '900 50px "Segoe UI", system-ui, sans-serif';
  drawWrapped(g, 'Ditempel ke Sheets → Semua Numpuk di Kolom A!', 76, 312, W - 160, 62);

  // AI chat output box
  const ka = outCubic(prog(t, B.ai, B.ai + 0.4));
  g.save(); g.globalAlpha = ka;
  roundRect(g, 76, 470, W - 160, 285, 20);
  g.fillStyle = '#1E293B'; g.fill();
  g.strokeStyle = '#64748B'; g.lineWidth = 2.5; g.stroke();
  g.fillStyle = '#FCD34D'; g.font = '800 22px "Segoe UI", system-ui, sans-serif';
  g.fillText('🤖 Output AI Chat Biasa (Ada Basa-Basi + Bullet):', 108, 518);
  g.fillStyle = '#E2E8F0'; g.font = '600 22px Consolas, monospace';
  g.fillText('"Tentu! Berikut daftar jadwal rapat Anda:', 108, 568);
  g.fillText('• 04 Jan - Rapat Awal Tahun - Rina', 108, 610);
  g.fillText('• 05 Jan - Rekap Kas Minggu 1 - Budi', 108, 652);
  g.fillText('Semoga membantu ya! Ada lagi?"', 108, 694);
  g.restore();

  // Messy Google Sheets result where everything is jammed in Column A
  if (t >= B.paste) {{
    const kp = outBack(prog(t, B.paste, B.paste + 0.45));
    g.save(); g.globalAlpha = clamp(kp);
    g.fillStyle = '#F87171'; g.font = '900 32px "Segoe UI", sans-serif';
    g.textAlign = 'center';
    g.fillText('↓  Hasil Pas Di-Paste  ↓', W/2, 804);
    g.textAlign = 'left';

    roundRect(g, 76, 830, W - 160, 340, 20);
    g.fillStyle = '#FFFFFF'; g.fill();
    g.strokeStyle = '#EF4444'; g.lineWidth = 4; g.stroke();

    g.fillStyle = '#FEE2E2';
    g.fillRect(80, 834, 490, 332);
    g.fillStyle = '#991B1B'; g.font = '900 21px Consolas, monospace';
    g.fillText('KOLOM A (NUMPUK!)', 106, 876);
    g.fillStyle = '#94A3B8'; g.fillText('KOLOM B', 606, 876);
    g.fillText('KOLOM C', 760, 876);

    const jammed = [
      'Tentu! Berikut daftar...',
      '• 04 Jan - Rapat - Rina',
      '• 05 Jan - Rekap - Budi',
      'Semoga membantu ya!',
    ];
    jammed.forEach((txt, i) => {{
      const ry = 900 + i * 62;
      g.strokeStyle = '#FECACA'; g.lineWidth = 2;
      g.strokeRect(92, ry, 466, 52);
      g.fillStyle = '#7F1D1D'; g.font = '700 20px Consolas, monospace';
      g.fillText(txt, 106, ry + 33);
      g.fillStyle = '#CBD5E1'; g.font = '600 18px "Segoe UI", sans-serif';
      g.fillText('(kosong)', 606, ry + 33);
      g.fillText('(kosong)', 760, ry + 33);
    }});
    g.restore();
  }}

  if (t >= B.warn) {{
    const kw = outBack(prog(t, B.warn, B.warn + 0.35));
    g.save(); g.globalAlpha = clamp(kw);
    roundRect(g, 76, 1210, W - 160, 114, 18);
    g.fillStyle = '#7F1D1D'; g.fill();
    g.fillStyle = '#FECACA'; g.font = '800 29px "Segoe UI", system-ui, sans-serif';
    g.fillText('✕ Nggak bisa langsung di-filter atau dihitung SUM!', 108, 1277);
    g.restore();
  }}

  drawCaptionBar(g, 'Poin-poin + kata pembuka AI bikin semuanya numpuk di Kolom A.', true, '#F59E0B');
}}
"""

    d3 = sc["03-after-table-gemini"]["scene_dur"]
    s3 = f"""
const B = {{ prompt: 0.15, table: 5.2, move: 7.8, click: 9.2, END: {d3} }};
window.EVENTS = [{{ name: 'pop', t: B.table }}, {{ name: 'pop', t: B.click }}];
const cam = camera({{
  width: W, height: H,
  keys: [
    [0, {{ x: W/2, y: H/2, zoom: 1.0 }}],
    [7.7, {{ x: W/2, y: H/2, zoom: 1.0 }}],
    [9.1, {{ x: W/2, y: 970, zoom: 1.04 }}, 'inOutCubic'],
    [10.8, {{ x: W/2, y: 970, zoom: 1.04 }}],
    [11.8, {{ x: W/2, y: H/2, zoom: 1.0 }}, 'inOutCubic']
  ]
}});

function draw(g, t) {{
  cam.apply(g, t, {{ scale: SCALE }});
  drawLightBg(g, false);

  g.save();
  g.globalAlpha = clamp(1 - (cam.at(t).zoom - 1) / 0.02);
  g.fillStyle = '#0F172A'; g.font = '900 48px "Segoe UI", system-ui, sans-serif';
  drawWrapped(g, 'Solusi: 1 Kalimat Prompt + Export to Sheets!', 76, 304, W - 160, 58);
  g.restore();

  // Prompt magic strip
  roundRect(g, 76, 440, W - 160, 215, 22);
  g.fillStyle = '#0F172A'; g.fill();
  g.strokeStyle = '#F59E0B'; g.lineWidth = 3.5; g.stroke();
  g.fillStyle = '#FCD34D'; g.font = '900 22px "Segoe UI", system-ui, sans-serif';
  g.fillText('✨ TAMBAHKAN DI AKHIR PROMPT:', 108, 492);
  g.fillStyle = '#A7F3D0'; g.font = '800 27px Consolas, monospace';
  drawWrapped(g, '"Buat dalam bentuk tabel tanpa teks pembuka atau penutup."', 108, 548, W - 224, 40);

  // Clean separated table
  if (t >= B.table) {{
    const kt = outBack(prog(t, B.table, B.table + 0.45));
    g.save(); g.globalAlpha = clamp(kt);
    roundRect(g, 76, 700, W - 160, 325, 22);
    g.fillStyle = '#FFFFFF'; g.fill();
    g.strokeStyle = '#059669'; g.lineWidth = 3.5; g.stroke();

    roundRect(g, 76, 700, W - 160, 58, 22);
    g.fillStyle = '#0F9D58'; g.fill();
    g.fillStyle = '#FFFFFF'; g.font = '800 22px "Segoe UI", system-ui, sans-serif';
    g.fillText('✓ LANGSUNG TERPISAH RAPI PER KOLOM!', 108, 738);

    const cols = [['A • Tanggal', 102], ['B • Kegiatan', 290], ['C • PIC', 610], ['D • Status', 760]];
    g.fillStyle = '#E2E8F0'; g.fillRect(79, 760, W - 166, 52);
    g.fillStyle = '#1E293B'; g.font = '800 20px "Segoe UI", system-ui, sans-serif';
    cols.forEach(([lbl, cx]) => g.fillText(lbl, cx, 794));

    const data = [
      ['04/01/2027', 'Rapat Awal Tahun', 'Rina', 'Belum'],
      ['05/01/2027', 'Rekap Kas Minggu 1', 'Budi', 'Proses'],
      ['06/01/2027', 'Cek Modul Ajar', 'Sari', 'Selesai'],
    ];
    data.forEach((row, r) => {{
      const ry = 814 + r * 68;
      g.fillStyle = r % 2 === 1 ? '#F8FAFC' : '#FFFFFF';
      g.fillRect(79, ry, W - 166, 68);
      g.fillStyle = '#0F172A'; g.font = '700 21px "Segoe UI", system-ui, sans-serif';
      g.fillText(row[0], 102, ry + 42);
      g.fillText(row[1], 290, ry + 42);
      g.fillText(row[2], 610, ry + 42);
      roundRect(g, 756, ry + 15, 118, 38, 8);
      g.fillStyle = '#DCFCE7'; g.fill();
      g.fillStyle = '#065F46'; g.font = '800 18px "Segoe UI", sans-serif';
      g.fillText(row[3], 774, ry + 41);
    }});
    g.restore();
  }}

  // Gemini Export to Sheets card
  const clicked = t >= B.click;
  roundRect(g, 76, 1080, W - 160, 185, 22);
  g.fillStyle = clicked ? '#ECFDF5' : '#FFFFFF'; g.fill();
  g.strokeStyle = clicked ? '#059669' : '#CBD5E1'; g.lineWidth = 3; g.stroke();
  g.fillStyle = '#1E293B'; g.font = '900 24px "Segoe UI", system-ui, sans-serif';
  g.fillText('Khusus Pengguna Gemini:', 112, 1134);

  roundRect(g, 112, 1158, 380, 74, 14);
  g.fillStyle = clicked ? '#059669' : '#E0F2FE'; g.fill();
  g.strokeStyle = clicked ? '#047857' : '#0284C7'; g.lineWidth = 2.5; g.stroke();
  g.fillStyle = clicked ? '#FFFFFF' : '#0369A1'; g.font = '900 25px "Segoe UI", system-ui, sans-serif';
  g.fillText(clicked ? '✓ Jadi File Sheets Baru!' : '⊞  Export to Sheets', 142, 1204);

  if (clicked) {{
    g.fillStyle = '#065F46'; g.font = '800 24px "Segoe UI", system-ui, sans-serif';
    g.fillText('1 detik beres!', 526, 1204);
  }}

  if (t >= B.move) {{
    const mk = inOutCubic(prog(t, B.move, B.click - 0.1));
    drawCursor(g, lerp(800, 320, mk), lerp(960, 1196, mk), prog(t, B.click, B.click + 0.45));
  }}

  g.setTransform(SCALE, 0, 0, SCALE, 0, 0);
  drawTopHud(g, 'SESUDAH • RAPI OTOMATIS', false, 2, 4, t, B.END, '#059669');
  drawCaptionBar(g, 'Format tabel tanpa basa-basi — atau klik Export to Sheets di Gemini!', false, '#10B981');
}}
"""

    d4 = sc["04-cta"]["scene_dur"]
    s4 = f"""
const B = {{ btn: 0.65, END: {d4} }};
window.EVENTS = [{{ name: 'pop', t: B.btn }}];

function draw(g, t) {{
  drawLightBg(g, true);
  drawTopHud(g, 'SIMPAN TRIK INI', false, 3, 4, t, B.END, '#059669');

  g.fillStyle = '#14171A'; g.font = '900 58px "Segoe UI", system-ui, sans-serif';
  drawWrapped(g, 'Kerjaan Minggu Depan Langsung Jauh Lebih Cepat!', 76, 354, W - 170, 70);

  roundRect(g, 76, 550, W - 160, 305, 22);
  g.fillStyle = '#FFFFFF'; g.fill();
  g.strokeStyle = '#14171A'; g.lineWidth = 3.5; g.stroke();
  g.fillStyle = '#065F46'; g.font = '900 24px "Segoe UI", system-ui, sans-serif';
  g.fillText('RINGKASAN 2 CARA KILAT:', 112, 616);
  g.fillStyle = '#1E293B'; g.font = '800 30px "Segoe UI", system-ui, sans-serif';
  g.fillText('1. "Tabel tanpa pembuka/penutup"', 112, 696);
  g.fillText('2. Gemini → "Export to Sheets"', 112, 774);

  if (t >= B.btn) {{
    const kb = outBack(prog(t, B.btn, B.btn + 0.4));
    const pulse = 1 + Math.sin(Math.max(0, t - B.btn - 0.5) * 4) * 0.025;
    g.save();
    g.translate(W/2, 1065);
    g.scale(clamp(kb) * pulse, clamp(kb) * pulse);
    roundRect(g, -350, -76, 700, 152, 26);
    g.fillStyle = '#0F9D58'; g.fill();
    g.strokeStyle = '#14171A'; g.lineWidth = 4; g.stroke();
    g.fillStyle = '#FFFFFF'; g.font = '900 44px "Segoe UI", system-ui, sans-serif';
    g.textAlign = 'center'; g.textBaseline = 'middle';
    g.fillText('📌 SAVE & SHARE TEMAN', 0, 2);
    g.restore();
  }}

  drawCaptionBar(g, 'Save biar gampang dicari Senin nanti & share ke rekan kerja!', false, '#10B981');
}}
"""

    pages = [
        ("01-hook.html", "B2-IG4 Scene 1 - Hook", s1),
        ("02-before-mess.html", "B2-IG4 Scene 2 - Before Mess", s2),
        ("03-after-table-gemini.html", "B2-IG4 Scene 3 - After Table", s3),
        ("04-cta.html", "B2-IG4 Scene 4 - CTA", s4),
    ]
    for fn, title, js in pages:
        (scenes_dir / fn).write_text(make_page(title, js), encoding="utf-8")

    extra_sfx = [
        ("thud.wav", sc["01-hook"]["start"] + 1.9, 0.42),
        ("pop.wav", sc["02-before-mess"]["start"] + 5.5, 0.28),
        ("thud.wav", sc["02-before-mess"]["start"] + 7.4, 0.30),
        ("pop.wav", sc["03-after-table-gemini"]["start"] + 5.2, 0.28),
        ("pop.wav", sc["03-after-table-gemini"]["start"] + 9.2, 0.32),
        ("pop.wav", sc["04-cta"]["start"] + 0.65, 0.28),
    ]
    setup_audio_and_project(proj, pages, info, extra_sfx)
    print(f"[OK] Built {proj.name} ({info['total']}s)")


# ==============================================================================
# REEL 3: B2-IG7 — ALUR PERSIAPAN 15 MENIT SIAP SENIN 4 JANUARI
# ==============================================================================
def build_b2_ig7(info: dict):
    proj = BASE / "reels_b2_ig7_siap_senin_15m"
    scenes_dir = proj / "scenes"
    scenes_dir.mkdir(parents=True, exist_ok=True)
    sc = {s["slug"]: s for s in info["scenes"]}

    d1 = sc["01-hook"]["scene_dur"]
    s1 = f"""
const B = {{ tabs: 0.2, stamp: 2.1, END: {d1} }};
window.EVENTS = [{{ name: 'thud', t: B.stamp }}];
const cam = camera({{
  width: W, height: H,
  keys: [[0, {{ x: W/2, y: H/2, zoom: 1.02 }}], [B.stamp, {{ x: W/2, y: H/2, zoom: 1.06 }}]],
  shake: [{{ from: B.stamp, to: B.stamp + 0.42, amount: 18, turn: 0.85, speed: 16 }}]
}});
const sp = spring({{ stiffness: 230, damping: 14 }});

function draw(g, t) {{
  cam.apply(g, t, {{ scale: SCALE }});
  drawDarkBg(g, 'rgba(239,68,68,0.22)');

  roundRect(g, 76, 276, 210, 82, 14);
  g.fillStyle = '#DC2626'; g.fill();
  g.fillStyle = '#FFFFFF'; g.font = '900 52px "Segoe UI", system-ui, sans-serif';
  g.fillText('STOP!', 102, 336);

  g.fillStyle = '#F8FAFC'; g.font = '900 54px "Segoe UI", system-ui, sans-serif';
  drawWrapped(g, 'Jangan Masuk Senin 4 Jan dengan 10 Tab Berantakan!', 76, 430, W - 160, 66);

  const tabs = [
    'PDF_Proker_2027.pdf', 'WA_Web (42 unread)', 'Excel_Revisi_v4', 'Silabus_Genap.pdf',
    'Google_Docs_Baru', 'Drive_Tanpa_Nama', 'ChatGPT_Tab_3', 'Gemini_Tab_2',
    'Rekap_Des_Lama', 'Kalender_Acak'
  ];
  tabs.forEach((lbl, i) => {{
    const k = clamp(sp(Math.max(0, t - (B.tabs + i * 0.08))));
    if (k <= 0.01) return;
    const col = i % 2, row = Math.floor(i / 2);
    const cw = 446, ch = 82, gx = 76 + col * 470, gy = 635 + row * 102;
    g.save();
    g.translate(gx + cw/2, gy + ch/2);
    g.rotate(((i % 3) - 1) * 0.03);
    g.scale(k, k);
    roundRect(g, -cw/2, -ch/2, cw, ch, 14);
    g.fillStyle = '#1E2430'; g.fill();
    g.strokeStyle = i % 2 === 0 ? '#475569' : '#64748B'; g.lineWidth = 2; g.stroke();
    g.fillStyle = '#F87171'; g.font = '900 20px "Segoe UI", sans-serif';
    g.fillText('●', -cw/2 + 20, 7);
    g.fillStyle = '#F1F5F9'; g.font = '700 23px Consolas, monospace';
    g.fillText(lbl, -cw/2 + 48, 8);
    g.restore();
  }});

  if (t >= B.stamp) {{
    const ks = outBack(prog(t, B.stamp, B.stamp + 0.34));
    g.save();
    g.translate(W/2 - 10, 895);
    g.rotate(-0.08);
    g.scale(lerp(1.5, 1.0, clamp(ks)), lerp(1.5, 1.0, clamp(ks)));
    roundRect(g, -375, -72, 750, 144, 22);
    g.fillStyle = 'rgba(185,28,28,0.96)'; g.fill();
    g.strokeStyle = '#FCA5A5'; g.lineWidth = 5; g.stroke();
    g.fillStyle = '#FFFFFF'; g.font = '900 44px "Segoe UI", system-ui, sans-serif';
    g.textAlign = 'center'; g.textBaseline = 'middle';
    g.fillText('✕  BIKIN PANIK PAGI SENIN!', 0, 2);
    g.restore();
  }}

  g.setTransform(SCALE, 0, 0, SCALE, 0, 0);
  drawTopHud(g, 'PERSIAPAN SENIN 4 JAN', true, 0, 4, t, B.END, '#EF4444');
  drawCaptionBar(g, 'STOP mulai Senin 4 Januari dengan 10 tab berantakan!', true, '#EF4444');
}}
"""

    d2 = sc["02-min-1-10"]["scene_dur"]
    s2 = f"""
const B = {{ m1: 0.2, arrow: 7.4, m2: 8.0, END: {d2} }};
window.EVENTS = [{{ name: 'pop', t: B.m1 }}, {{ name: 'pop', t: B.m2 }}];

function draw(g, t) {{
  drawLightBg(g, false);
  drawTopHud(g, 'ALUR 15 MENIT • TAHAP 1 & 2', false, 1, 4, t, B.END, '#0284C7');

  g.fillStyle = '#0F172A'; g.font = '900 48px "Segoe UI", system-ui, sans-serif';
  drawWrapped(g, 'Rapikan Dulu Dokumen & Target Januari (10 Menit)', 76, 304, W - 160, 58);

  // Timeline stepper pills (wide, centered, zero overflow)
  roundRect(g, 76, 444, 448, 56, 999);
  g.fillStyle = '#0284C7'; g.fill();
  g.fillStyle = '#FFFFFF'; g.font = '900 20.5px "Segoe UI", "Segoe UI Emoji", sans-serif';
  g.textAlign = 'center';
  g.fillText('⏱️ MENIT 1–5: NOTEBOOKLM', 76 + 224, 479);

  roundRect(g, 548, 444, 448, 56, 999);
  g.fillStyle = t >= B.m2 ? '#059669' : '#CBD5E1'; g.fill();
  g.fillStyle = t >= B.m2 ? '#FFFFFF' : '#475569'; g.font = '900 20.5px "Segoe UI", "Segoe UI Emoji", sans-serif';
  g.fillText('⏱️ MENIT 6–10: 1 TAB MASTER', 548 + 224, 479);
  g.textAlign = 'left';

  // Step 1 Card: NotebookLM
  const k1 = outBack(prog(t, B.m1, B.m1 + 0.42));
  g.save(); g.globalAlpha = clamp(k1);
  roundRect(g, 76, 526, W - 160, 320, 22);
  g.fillStyle = '#FFFFFF'; g.fill();
  g.strokeStyle = '#0284C7'; g.lineWidth = 3.5; g.stroke();
  g.fillStyle = '#0369A1'; g.font = '900 26px "Segoe UI", sans-serif';
  g.fillText('📘 1. Upload PDF Proker / Silabus ke NotebookLM', 108, 582);
  g.fillStyle = '#334155'; g.font = '700 23px "Segoe UI", sans-serif';
  g.fillText('Tanya: "Ambil daftar prioritas & deadline bulan Januari."', 108, 632);

  roundRect(g, 108, 666, W - 224, 146, 14);
  g.fillStyle = '#F0F9FF'; g.fill();
  g.fillStyle = '#0F172A'; g.font = '700 22px "Segoe UI", sans-serif';
  g.fillText('• 08 Jan — Rapat Koordinasi Semester Genap  ', 132, 718);
  roundRect(g, 740, 694, 52, 34, 8); g.fillStyle = '#0284C7'; g.fill();
  g.fillStyle = '#FFFFFF'; g.font = '900 18px sans-serif'; g.fillText('[1]', 754, 717);
  g.fillStyle = '#0F172A'; g.font = '700 22px "Segoe UI", sans-serif';
  g.fillText('• 15 Jan — Finalisasi Perangkat Ajar / Kas  ', 132, 770);
  roundRect(g, 740, 746, 52, 34, 8); g.fillStyle = '#0284C7'; g.fill();
  g.fillStyle = '#FFFFFF'; g.font = '900 18px sans-serif'; g.fillText('[2]', 754, 769);
  g.restore();

  if (t >= B.arrow) {{
    g.fillStyle = '#059669'; g.font = '900 38px sans-serif';
    g.textAlign = 'center';
    g.fillText('↓  Export to Sheets  ↓', W/2, 902);
    g.textAlign = 'left';
  }}

  // Step 2 Card: 1 Tab Master
  if (t >= B.m2) {{
    const k2 = outBack(prog(t, B.m2, B.m2 + 0.42));
    g.save(); g.globalAlpha = clamp(k2);
    roundRect(g, 76, 932, W - 160, 310, 22);
    g.fillStyle = '#FFFFFF'; g.fill();
    g.strokeStyle = '#059669'; g.lineWidth = 3.5; g.stroke();
    g.fillStyle = '#065F46'; g.font = '900 26px "Segoe UI", sans-serif';
    g.fillText('⊞ 2. Masukkan ke 1 Tab Master Google Sheets', 108, 988);
    g.fillStyle = '#E2E8F0'; g.fillRect(108, 1020, W - 224, 48);
    g.fillStyle = '#1E293B'; g.font = '800 20px "Segoe UI", sans-serif';
    g.fillText('Deadline', 128, 1052);
    g.fillText('Target Januari 2027', 300, 1052);
    g.fillText('Status', 736, 1052);

    const rows = [
      ['08/01/2027', 'Rapat Koordinasi Awal', 'Belum'],
      ['15/01/2027', 'Finalisasi Perangkat / Kas', 'Proses'],
    ];
    rows.forEach((r, i) => {{
      const ry = 1072 + i * 68;
      g.fillStyle = i === 0 ? '#FFFFFF' : '#F8FAFC';
      g.fillRect(108, ry, W - 224, 68);
      g.fillStyle = '#0F172A'; g.font = '700 21px "Segoe UI", sans-serif';
      g.fillText(r[0], 128, ry + 42);
      g.fillText(r[1], 300, ry + 42);
      roundRect(g, 728, ry + 15, 118, 38, 8);
      g.fillStyle = i === 0 ? '#F1F5F9' : '#FEF3C7'; g.fill();
      g.fillStyle = i === 0 ? '#475569' : '#92400E'; g.font = '800 18px sans-serif';
      g.fillText(r[2], 750, ry + 41);
    }});
    g.restore();
  }}

  drawCaptionBar(g, 'Menit 1–5 NotebookLM (akurat + kutipan) → Menit 6–10 masuk 1 Tab Master.', false, '#0284C7');
}}
"""

    d3 = sc["03-min-11-15"]["scene_dur"]
    s3 = f"""
const B = {{ note: 0.2, glow: 2.8, ready: 7.5, END: {d3} }};
window.EVENTS = [{{ name: 'pop', t: B.glow }}, {{ name: 'pop', t: B.ready }}];

function draw(g, t) {{
  drawLightBg(g, false);
  drawTopHud(g, 'ALUR 15 MENIT • TAHAP 3', false, 2, 4, t, B.END, '#D97706');

  g.fillStyle = '#0F172A'; g.font = '900 48px "Segoe UI", system-ui, sans-serif';
  drawWrapped(g, 'Menit 11–15: Kunci 1 Template Prompt P-T-F!', 76, 304, W - 160, 58);

  const kn = outBack(prog(t, B.note, B.note + 0.42));
  g.save(); g.globalAlpha = clamp(kn);
  roundRect(g, 76, 465, W - 160, 595, 24);
  g.fillStyle = '#FFFBEB'; g.fill();
  g.strokeStyle = '#F59E0B'; g.lineWidth = 4; g.stroke();

  roundRect(g, 76, 465, W - 160, 68, 24);
  g.fillStyle = '#F59E0B'; g.fill();
  g.fillStyle = '#111827'; g.font = '900 24px "Segoe UI", sans-serif';
  g.fillText('📝 Catatan: Prompt_Rutin_Mingguan.txt', 108, 508);

  const slots = [
    ['P • PERAN', '"Bertindak sebagai [staf admin / guru SD]..."'],
    ['T • TUGAS', '"Bantu buatkan [rekap / surat / modul] dari data..."'],
    ['F • FORMAT', '"Tampilkan sebagai tabel tanpa teks pembuka."'],
  ];
  slots.forEach((sl, idx) => {{
    const sy = 574 + idx * 146;
    const isHi = t >= B.glow + idx * 0.45;
    roundRect(g, 112, sy, W - 232, 120, 16);
    g.fillStyle = isHi ? '#FEF3C7' : '#FFFFFF'; g.fill();
    g.strokeStyle = isHi ? '#D97706' : '#E2E8F0'; g.lineWidth = isHi ? 3.5 : 2; g.stroke();
    g.fillStyle = '#B45309'; g.font = '900 22px "Segoe UI", sans-serif';
    g.fillText(sl[0], 138, sy + 44);
    g.fillStyle = '#0F172A'; g.font = '700 25px Consolas, monospace';
    drawWrapped(g, sl[1], 138, sy + 86, W - 284, 34);
  }});
  g.restore();

  if (t >= B.ready) {{
    const kr = outBack(prog(t, B.ready, B.ready + 0.4));
    g.save(); g.globalAlpha = clamp(kr);
    roundRect(g, 76, 1110, W - 160, 138, 20);
    g.fillStyle = '#064E3B'; g.fill();
    g.fillStyle = '#6EE7B7'; g.font = '900 26px "Segoe UI", sans-serif';
    g.fillText('✅ Senin Pagi Tinggal Ganti Isi dalam [Kurung]!', 112, 1168);
    g.fillStyle = '#E2E8F0'; g.font = '700 24px "Segoe UI", sans-serif';
    g.fillText('Nggak perlu mikir ulang dari nol tiap minggu.', 112, 1214);
    g.restore();
  }}

  drawCaptionBar(g, 'Simpan 1 template prompt P-T-F agar Senin tinggal ganti isi dalam kurung.', false, '#D97706');
}}
"""

    d4 = sc["04-cta"]["scene_dur"]
    s4 = f"""
const B = {{ btn: 0.75, END: {d4} }};
window.EVENTS = [{{ name: 'pop', t: B.btn }}];

function draw(g, t) {{
  drawLightBg(g, true);
  drawTopHud(g, 'SENIN 4 JAN LEBIH TENANG', false, 3, 4, t, B.END, '#059669');

  g.fillStyle = '#14171A'; g.font = '900 58px "Segoe UI", system-ui, sans-serif';
  drawWrapped(g, '15 Menit Hari Ini = Hemat Berjam-Jam Minggu Depan!', 76, 350, W - 170, 70);

  roundRect(g, 76, 560, W - 160, 320, 22);
  g.fillStyle = '#FFFFFF'; g.fill();
  g.strokeStyle = '#14171A'; g.lineWidth = 3.5; g.stroke();
  g.fillStyle = '#0369A1'; g.font = '900 24px "Segoe UI", sans-serif';
  g.fillText('CHECKLIST 15 MENIT:', 112, 620);
  g.fillStyle = '#1E293B'; g.font = '800 30px "Segoe UI", sans-serif';
  g.fillText('⏱️ 1–5  : Bedah PDF pakai NotebookLM', 112, 692);
  g.fillText('⏱️ 6–10 : Pindah ke 1 Tab Master Sheets', 112, 762);
  g.fillText('⏱️ 11–15: Kunci 1 prompt P-T-F mingguan', 112, 832);

  if (t >= B.btn) {{
    const kb = outBack(prog(t, B.btn, B.btn + 0.42));
    const pulse = 1 + Math.sin(Math.max(0, t - B.btn - 0.5) * 4) * 0.025;
    g.save();
    g.translate(W/2, 1080);
    g.scale(clamp(kb) * pulse, clamp(kb) * pulse);
    roundRect(g, -365, -76, 730, 152, 26);
    g.fillStyle = '#0F9D58'; g.fill();
    g.strokeStyle = '#14171A'; g.lineWidth = 4; g.stroke();
    g.fillStyle = '#FFFFFF'; g.font = '900 42px "Segoe UI", sans-serif';
    g.textAlign = 'center'; g.textBaseline = 'middle';
    g.fillText('📌 SAVE & BAGIKAN KE TIM', 0, 2);
    g.restore();
  }}

  drawCaptionBar(g, 'Save & kirim ke rekan kerja atau grup guru biar Senin lebih tenang!', false, '#10B981');
}}
"""

    pages = [
        ("01-hook.html", "B2-IG7 Scene 1 - Hook", s1),
        ("02-min-1-10.html", "B2-IG7 Scene 2 - Menit 1-10", s2),
        ("03-min-11-15.html", "B2-IG7 Scene 3 - Menit 11-15", s3),
        ("04-cta.html", "B2-IG7 Scene 4 - CTA", s4),
    ]
    for fn, title, js in pages:
        (scenes_dir / fn).write_text(make_page(title, js), encoding="utf-8")

    extra_sfx = [
        ("thud.wav", sc["01-hook"]["start"] + 2.1, 0.42),
        ("pop.wav", sc["02-min-1-10"]["start"] + 0.2, 0.24),
        ("pop.wav", sc["02-min-1-10"]["start"] + 8.0, 0.28),
        ("pop.wav", sc["03-min-11-15"]["start"] + 2.8, 0.24),
        ("pop.wav", sc["03-min-11-15"]["start"] + 7.5, 0.28),
        ("pop.wav", sc["04-cta"]["start"] + 0.75, 0.28),
    ]
    setup_audio_and_project(proj, pages, info, extra_sfx)
    print(f"[OK] Built {proj.name} ({info['total']}s)")


def main():
    timings = json.loads(TIMINGS_PATH.read_text(encoding="utf-8"))
    build_b2_ig3(timings["reels_b2_ig3_rekap_2027"])
    build_b2_ig4(timings["reels_b2_ig4_ai_ke_tabel"])
    build_b2_ig7(timings["reels_b2_ig7_siap_senin_15m"])


if __name__ == "__main__":
    main()
