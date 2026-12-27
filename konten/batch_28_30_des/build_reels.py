import json
import shutil
from pathlib import Path

BASE = Path(r"H:\01_Projects\00_pengembangan_sosmed\konten\batch_28_30_des")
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
  const rg = g.createRadialGradient(W * 0.5, 360, 40, W * 0.5, 360, 760);
  rg.addColorStop(0, accentRgba);
  rg.addColorStop(1, 'rgba(17,19,24,0)');
  g.fillStyle = rg;
  g.fillRect(-120, -120, W + 240, H + 240);
}

function drawLightBg(g, warm = false) {
  g.fillStyle = warm ? '#F5F2EA' : '#F2F5F9';
  g.fillRect(-120, -120, W + 240, H + 240);
  // Subtle warm top wash
  const lg = g.createLinearGradient(0, 0, 0, 520);
  lg.addColorStop(0, warm ? '#EDE8DA' : '#E6EEF8');
  lg.addColorStop(1, warm ? 'rgba(245,242,234,0)' : 'rgba(242,245,249,0)');
  g.fillStyle = lg;
  g.fillRect(-120, -120, W + 240, 640);
}

function drawTopHud(g, tag, isDark, sceneIdx, sceneCount, t, total, accentHex) {
  // Opaque top safe-zone backdrop so zoomed world layers tuck cleanly beneath the sticky HUD
  g.fillStyle = isDark ? 'rgba(17,19,24,0.94)' : 'rgba(242,245,249,0.95)';
  g.fillRect(0, 0, W, 246);

  // Segmented progress bar in safe top area y=150
  const barX = 76, barW = W - 152, gap = 10;
  const segW = (barW - gap * (sceneCount - 1)) / sceneCount;
  for (let i = 0; i < sceneCount; i++) {
    const sx = barX + i * (segW + gap);
    roundRect(g, sx, 148, segW, 8, 4);
    g.fillStyle = isDark ? 'rgba(255,255,255,0.16)' : 'rgba(15,23,42,0.12)';
    g.fill();
    let p = i < sceneIdx ? 1 : (i === sceneIdx ? clamp(t / total) : 0);
    if (p > 0) {
      roundRect(g, sx, 148, segW * p, 8, 4);
      g.fillStyle = accentHex;
      g.fill();
    }
  }

  g.font = '800 24px "Segoe UI", system-ui, sans-serif';
  const tw = g.measureText(tag).width;
  roundRect(g, 76, 184, tw + 40, 48, 10);
  g.fillStyle = isDark ? 'rgba(239,68,68,0.2)' : '#DCFCE7';
  if (!isDark && accentHex === '#0284C7') g.fillStyle = '#E0F2FE';
  if (!isDark && accentHex === '#D97706') g.fillStyle = '#FEF3C7';
  g.fill();

  g.fillStyle = isDark ? '#FCA5A5' : accentHex;
  g.textAlign = 'left';
  g.textBaseline = 'middle';
  g.fillText(tag, 96, 208);

  g.textAlign = 'right';
  g.fillStyle = isDark ? 'rgba(241,245,249,0.75)' : '#475569';
  g.font = '700 25px "Segoe UI", system-ui, sans-serif';
  g.fillText('@elekngganteng', W - 76, 208);
  g.textBaseline = 'alphabetic';
  g.textAlign = 'left';
}

function drawCaptionBar(g, text, isDark, accentHex) {
  // Left-aligned safe zone y=1485..1595, width=820 so right-side Reels icons never collide
  const bx = 76, by = 1475, bw = 825, bh = 122;
  roundRect(g, bx, by, bw, bh, 20);
  g.fillStyle = isDark ? 'rgba(15,23,42,0.92)' : '#14171A';
  g.fill();
  g.strokeStyle = accentHex;
  g.lineWidth = 3;
  g.stroke();

  g.fillStyle = '#F8FAFC';
  g.font = '700 28px "Segoe UI", system-ui, sans-serif';
  drawWrapped(g, text, bx + 26, by + 48, bw - 52, 37, 'left');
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
  const sc = clickK > 0 && clickK < 0.35 ? 0.86 : 1.0;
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


def build_b1_ig3(info: dict):
    proj = BASE / "reels_b1_ig3_satu_tab_2027"
    scenes_dir = proj / "scenes"
    scenes_dir.mkdir(parents=True, exist_ok=True)
    sc = {s["slug"]: s for s in info["scenes"]}

    # SCENE 1: DARK WARNING HOOK — 12 MONTHLY FILES + RED STAMP + CAMERA SHAKE
    d1 = sc["01-hook"]["scene_dur"]
    s1 = f"""
const B = {{ tiles: 0.25, stamp: 2.3, END: {d1} }};
window.EVENTS = [{{ name: 'thud', t: B.stamp }}];
const cam = camera({{
  width: W, height: H,
  keys: [[0, {{ x: W/2, y: H/2, zoom: 1.03 }}], [B.stamp, {{ x: W/2, y: H/2, zoom: 1.06 }}]],
  shake: [{{ from: B.stamp, to: B.stamp + 0.45, amount: 18, turn: 0.8, speed: 16 }}]
}});
const sp = spring({{ stiffness: 220, damping: 14 }});

function draw(g, t) {{
  cam.apply(g, t, {{ scale: SCALE }});
  drawDarkBg(g, 'rgba(239,68,68,0.22)');

  // STOP Stamp Headline
  const kh = outCubic(prog(t, 0, 0.4));
  g.save(); g.globalAlpha = kh;
  roundRect(g, 76, 270, 210, 84, 14);
  g.fillStyle = '#DC2626'; g.fill();
  g.fillStyle = '#FFFFFF'; g.font = '900 54px "Segoe UI", system-ui, sans-serif';
  g.fillText('STOP!', 102, 331);

  g.fillStyle = '#F8FAFC'; g.font = '900 56px "Segoe UI", system-ui, sans-serif';
  drawWrapped(g, 'Jangan Bikin 12 File Rekap Terpisah di 2027!', 76, 424, W - 160, 68);
  g.restore();

  // 3x4 Grid of 12 Monthly .xlsx Files
  const months = ['Jan', 'Feb', 'Mar', 'Apr', 'Mei', 'Jun', 'Jul', 'Agu', 'Sep', 'Okt', 'Nov', 'Des'];
  months.forEach((m, i) => {{
    const delay = B.tiles + i * 0.09;
    const k = clamp(sp(Math.max(0, t - delay)));
    if (k <= 0.01) return;
    const col = i % 3, row = Math.floor(i / 3);
    const cw = 286, ch = 152, gx = 76 + col * 308, gy = 615 + row * 176;
    g.save();
    g.translate(gx + cw/2, gy + ch/2);
    g.scale(k, k);
    roundRect(g, -cw/2, -ch/2, cw, ch, 18);
    g.fillStyle = '#1E2430'; g.fill();
    g.strokeStyle = '#334155'; g.lineWidth = 2.5; g.stroke();

    roundRect(g, -cw/2 + 18, -ch/2 + 20, 56, 42, 8);
    g.fillStyle = '#166534'; g.fill();
    g.fillStyle = '#86EFAC'; g.font = '900 20px Consolas, monospace';
    g.fillText('XLS', -cw/2 + 27, -ch/2 + 48);

    g.fillStyle = '#F1F5F9'; g.font = '800 24px "Segoe UI", system-ui, sans-serif';
    g.fillText(`Rekap_${{m}}27`, -cw/2 + 18, -ch/2 + 102);
    g.fillStyle = '#94A3B8'; g.font = '600 19px Consolas, monospace';
    g.fillText('.xlsx', -cw/2 + 18, -ch/2 + 130);
    g.restore();
  }});

  // Giant Red X Warning Stamp slamming on top
  if (t >= B.stamp) {{
    const ks = outBack(prog(t, B.stamp, B.stamp + 0.35));
    g.save();
    g.translate(W/2 - 10, 965);
    g.rotate(-0.11);
    g.scale(lerp(1.6, 1.0, clamp(ks)), lerp(1.6, 1.0, clamp(ks)));
    g.globalAlpha = clamp(prog(t, B.stamp, B.stamp + 0.15));
    roundRect(g, -410, -78, 820, 156, 22);
    g.fillStyle = 'rgba(185, 28, 28, 0.95)'; g.fill();
    g.strokeStyle = '#FCA5A5'; g.lineWidth = 5; g.stroke();
    g.fillStyle = '#FFFFFF'; g.font = '900 46px "Segoe UI", system-ui, sans-serif';
    g.textAlign = 'center'; g.textBaseline = 'middle';
    g.fillText('✕  POLA LAMA BIKIN LEMBUR!', 0, 4);
    g.restore();
  }}

  g.setTransform(SCALE, 0, 0, SCALE, 0, 0);
  drawTopHud(g, 'PERINGATAN KERJA 2027', true, 0, 4, t, B.END, '#EF4444');
  drawCaptionBar(g, 'Stop! Masuk 2027 nanti, jangan lagi bikin 12 file rekap terpisah tiap bulan.', true, '#EF4444');
}}
"""

    # SCENE 2: DARK PROBLEM — CHAOTIC FOLDER + BOSS CHAT REQUESTING ANNUAL TOTAL
    d2 = sc["02-chaos"]["scene_dur"]
    s2 = f"""
const B = {{ win: 0.1, chat: 1.5, alert: 3.1, END: {d2} }};
window.EVENTS = [{{ name: 'pop', t: B.chat }}, {{ name: 'pop', t: B.alert }}];

function draw(g, t) {{
  drawDarkBg(g, 'rgba(245,158,11,0.18)');
  drawTopHud(g, 'KENAPA BIKIN PUSING?', true, 1, 4, t, B.END, '#F59E0B');

  g.fillStyle = '#F8FAFC'; g.font = '900 54px "Segoe UI", system-ui, sans-serif';
  drawWrapped(g, 'Giliran Diminta Rekap Setahun, Harus Copy-Paste 12 Kali!', 76, 315, W - 165, 66);

  // Explorer window showing messy files
  const kw = outCubic(prog(t, B.win, B.win + 0.45));
  g.save(); g.globalAlpha = kw;
  const wy = 490 + (1 - kw) * 30;
  roundRect(g, 76, wy, W - 172, 430, 22);
  g.fillStyle = '#1B202B'; g.fill();
  g.strokeStyle = '#334155'; g.lineWidth = 2.5; g.stroke();

  roundRect(g, 76, wy, W - 172, 60, 22);
  g.fillStyle = '#262D3D'; g.fill();
  g.fillStyle = '#CBD5E1'; g.font = '700 23px "Segoe UI", system-ui, sans-serif';
  g.fillText('📁 Folder_Laporan_2026 (Berantakan)', 106, wy + 39);

  const messy = [
    ['Rekap_Januari_FINAL.xlsx', 'Format kolom A-F'],
    ['Rekap_Februari_Rev3.xlsx', 'Format kolom berubah A-H'],
    ['Laporan_Maret_Fix_Banget.xlsx', 'Ada 2 file kembar'],
    ['Rekap_April_sampai_Des.xlsx', 'Harus buka satu-satu...'],
  ];
  messy.forEach((f, idx) => {{
    const ry = wy + 86 + idx * 80;
    roundRect(g, 104, ry, W - 228, 66, 12);
    g.fillStyle = '#12161F'; g.fill();
    g.fillStyle = '#F8FAFC'; g.font = '700 24px Consolas, monospace';
    g.fillText('📄 ' + f[0], 124, ry + 41);
    g.fillStyle = '#F87171'; g.font = '700 21px "Segoe UI", system-ui, sans-serif';
    g.textAlign = 'right';
    g.fillText(f[1], W - 144, ry + 41);
    g.textAlign = 'left';
  }});
  g.restore();

  // Boss / Kepala Sekolah WhatsApp Bubble
  if (t >= B.chat) {{
    const kc = outBack(prog(t, B.chat, B.chat + 0.45));
    g.save(); g.globalAlpha = clamp(kc);
    const cy = 965 + (1 - kc) * 35;
    roundRect(g, 76, cy, W - 172, 200, 24);
    g.fillStyle = '#FEF3C7'; g.fill();
    g.strokeStyle = '#F59E0B'; g.lineWidth = 3; g.stroke();
    g.fillStyle = '#92400E'; g.font = '900 23px "Segoe UI", system-ui, sans-serif';
    g.fillText('💬 Chat Atasan / Kepala Lembaga • 15:45 WIB', 108, cy + 46);
    g.fillStyle = '#111827'; g.font = '800 31px "Segoe UI", system-ui, sans-serif';
    drawWrapped(g, '"Tolong kirim total rekap Januari sampai Desember sebelum jam 5 sore ini ya!"', 108, cy + 98, W - 236, 42);
    g.restore();
  }}

  if (t >= B.alert) {{
    const ka = outBack(prog(t, B.alert, B.alert + 0.4));
    g.save(); g.globalAlpha = clamp(ka);
    roundRect(g, 76, 1205, W - 172, 118, 20);
    g.fillStyle = '#7F1D1D'; g.fill();
    g.fillStyle = '#FECACA'; g.font = '800 30px "Segoe UI", system-ui, sans-serif';
    g.fillText('⚠️ Akhirnya lembur cuma buat gabungin tabel manual!', 108, 1275);
    g.restore();
  }}

  drawCaptionBar(g, 'Folder berantakan & harus copy-paste manual satu per satu saat diminta total setahun.', true, '#F59E0B');
}}
"""

    # SCENE 3: BRIGHT CLEAN WORKSPACE — LIVE SHEETS 1 MASTER TAB + CURSOR DROPDOWN CLICK + CAMERA PUSH-IN!
    d3 = sc["03-master-tab"]["scene_dur"]
    s3 = f"""
const B = {{ ui: 0.15, moveStart: 2.3, click: 3.8, gemini: 6.3, END: {d3} }};
window.EVENTS = [{{ name: 'pop', t: B.click }}, {{ name: 'pop', t: B.gemini }}];

const cam = camera({{
  width: W, height: H,
  keys: [
    [0, {{ x: W/2, y: H/2, zoom: 1.0 }}],
    [2.2, {{ x: W/2, y: H/2, zoom: 1.0 }}],
    [3.6, {{ x: 490, y: 760, zoom: 1.10 }}, 'inOutCubic'],
    [5.4, {{ x: 490, y: 760, zoom: 1.10 }}],
    [6.2, {{ x: W/2, y: H/2, zoom: 1.0 }}, 'inOutCubic']
  ]
}});

function draw(g, t) {{
  cam.apply(g, t, {{ scale: SCALE }});
  drawLightBg(g, false);

  g.save();
  g.globalAlpha = clamp(1 - (cam.at(t).zoom - 1) / 0.06);
  g.fillStyle = '#0F172A'; g.font = '900 50px "Segoe UI", system-ui, sans-serif';
  drawWrapped(g, 'Solusi 2027: Cukup 1 File dengan Tab Master + Ringkasan!', 76, 300, W - 168, 60);
  g.restore();

  // Clean Google Sheets Window
  const wy = 420, ww = W - 172, wh = 740;
  roundRect(g, 76, wy, ww, wh, 22);
  g.fillStyle = '#FFFFFF'; g.fill();
  g.strokeStyle = '#CBD5E1'; g.lineWidth = 3; g.stroke();

  // Window Title Bar
  roundRect(g, 76, wy, ww, 64, 22);
  g.fillStyle = '#0F9D58'; g.fill();
  g.fillStyle = '#FFFFFF'; g.font = '800 25px "Segoe UI", system-ui, sans-serif';
  g.fillText('⊞  Sistem_Rekap_2027 (1 File Saja Setahun)', 106, wy + 41);

  // Month Selector Row inside Dashboard
  const isFeb = t >= B.click;
  const switchK = outCubic(prog(t, B.click, B.click + 0.55));

  g.fillStyle = '#475569'; g.font = '800 24px "Segoe UI", system-ui, sans-serif';
  g.fillText('Pilih Bulan Laporan:', 108, wy + 122);

  // Dropdown Control
  roundRect(g, 370, wy + 84, 330, 58, 12);
  g.fillStyle = isFeb ? '#DCFCE7' : '#F1F5F9'; g.fill();
  g.strokeStyle = isFeb ? '#059669' : '#94A3B8'; g.lineWidth = 2.5; g.stroke();
  g.fillStyle = '#0F172A'; g.font = '900 25px "Segoe UI", system-ui, sans-serif';
  g.fillText(isFeb ? '📅 Februari 2027  ▾' : '📅 Januari 2027   ▾', 392, wy + 122);

  // Formula Strip
  roundRect(g, 108, wy + 162, ww - 64, 52, 10);
  g.fillStyle = '#F8FAFC'; g.fill();
  g.strokeStyle = '#E2E8F0'; g.lineWidth = 1.5; g.stroke();
  g.fillStyle = '#0369A1'; g.font = '700 21px Consolas, monospace';
  g.fillText('fx =FILTER(Data_Master_2027!A:E; Bulan = D2)', 126, wy + 196);

  // KPI Summary Cards that animate smoothly on click!
  const totalTx = Math.round(lerp(128, 164, switchK));
  const selesaiPct = Math.round(lerp(84, 96, switchK));
  const bars = [
    ['Administrasi Surat', lerp(0.62, 0.88, switchK), isFeb ? '74 dok' : '52 dok'],
    ['Rekap Keuangan', lerp(0.48, 0.79, switchK), isFeb ? '58 dok' : '41 dok'],
    ['Laporan Kegiatan', lerp(0.38, 0.65, switchK), isFeb ? '32 dok' : '35 dok'],
  ];

  // 2 KPI Boxes
  roundRect(g, 108, wy + 236, (ww - 84)/2, 126, 16);
  g.fillStyle = '#ECFDF5'; g.fill();
  g.fillStyle = '#065F46'; g.font = '700 21px "Segoe UI", system-ui, sans-serif';
  g.fillText('TOTAL DATA BULAN INI', 132, wy + 274);
  g.font = '900 46px "Segoe UI", system-ui, sans-serif';
  g.fillText(totalTx + ' Baris', 132, wy + 334);

  roundRect(g, 128 + (ww - 84)/2, wy + 236, (ww - 84)/2, 126, 16);
  g.fillStyle = '#EFF6FF'; g.fill();
  g.fillStyle = '#1E40AF'; g.font = '700 21px "Segoe UI", system-ui, sans-serif';
  g.fillText('STATUS TUNTAS', 152 + (ww - 84)/2, wy + 274);
  g.font = '900 46px "Segoe UI", system-ui, sans-serif';
  g.fillText(selesaiPct + '% Beres', 152 + (ww - 84)/2, wy + 334);

  // Animated Horizontal Bars
  bars.forEach((b, idx) => {{
    const by = wy + 392 + idx * 82;
    g.fillStyle = '#1E293B'; g.font = '700 22px "Segoe UI", system-ui, sans-serif';
    g.fillText(b[0], 108, by + 22);
    g.textAlign = 'right';
    g.fillStyle = '#059669'; g.font = '800 22px "Segoe UI", system-ui, sans-serif';
    g.fillText(b[2], 76 + ww - 32, by + 22);
    g.textAlign = 'left';

    roundRect(g, 108, by + 34, ww - 64, 24, 12);
    g.fillStyle = '#E2E8F0'; g.fill();
    roundRect(g, 108, by + 34, (ww - 64) * b[1], 24, 12);
    g.fillStyle = '#10B981'; g.fill();
  }});

  // Bottom Sheet Tabs inside Google Sheets Window!
  roundRect(g, 76, wy + wh - 66, ww, 66, 16);
  g.fillStyle = '#F1F5F9'; g.fill();
  roundRect(g, 104, wy + wh - 56, 260, 46, 10);
  g.fillStyle = '#E2E8F0'; g.fill();
  g.fillStyle = '#475569'; g.font = '700 21px "Segoe UI", system-ui, sans-serif';
  g.fillText('📋 Data_Master_2027', 122, wy + wh - 25);

  roundRect(g, 380, wy + wh - 56, 310, 46, 10);
  g.fillStyle = '#FFFFFF'; g.fill();
  g.strokeStyle = '#0F9D58'; g.lineWidth = 2.5; g.stroke();
  g.fillStyle = '#0F9D58'; g.font = '900 21px "Segoe UI", system-ui, sans-serif';
  g.fillText('📊 Tab_Ringkasan (Aktif)', 398, wy + wh - 25);

  // Gemini helper callout
  if (t >= B.gemini) {{
    const kg = outBack(prog(t, B.gemini, B.gemini + 0.45));
    g.save(); g.globalAlpha = clamp(kg);
    roundRect(g, 76, 1190, ww, 112, 18);
    g.fillStyle = '#FEF3C7'; g.fill();
    g.strokeStyle = '#D97706'; g.lineWidth = 2.5; g.stroke();
    g.fillStyle = '#92400E'; g.font = '800 26px "Segoe UI", system-ui, sans-serif';
    g.fillText('✨ Nggak hafal rumus FILTER/QUERY? Minta Gemini buatkan!', 102, 1255);
    g.restore();
  }}

  // Animated Cursor gliding to dropdown & clicking
  if (t >= B.moveStart && t <= B.gemini + 0.5) {{
    const moveK = inOutCubic(prog(t, B.moveStart, B.click - 0.08));
    const cx = lerp(790, 560, moveK);
    const cy = lerp(940, wy + 118, moveK);
    const ck = prog(t, B.click, B.click + 0.5);
    drawCursor(g, cx, cy, ck);
  }}

  g.setTransform(SCALE, 0, 0, SCALE, 0, 0);
  drawTopHud(g, 'POLA BARU • 1 FILE MASTER', false, 2, 4, t, B.END, '#059669');
  drawCaptionBar(g, '1 Tab Master untuk semua input + 1 Tab Ringkasan otomatis pakai rumus dari Gemini.', false, '#10B981');
}}
"""

    # SCENE 4: BRIGHT WARM PAPER CTA — SAVE & KOMEN "MAU"
    d4 = sc["04-cta"]["scene_dur"]
    s4 = f"""
const B = {{ card: 0.1, btn: 0.75, END: {d4} }};
window.EVENTS = [{{ name: 'pop', t: B.btn }}];

function draw(g, t) {{
  drawLightBg(g, true);
  drawTopHud(g, 'PERSIAPAN KERJA RAPI 2027', false, 3, 4, t, B.END, '#059669');

  const kc = outCubic(prog(t, B.card, B.card + 0.45));
  g.save(); g.globalAlpha = kc;
  g.fillStyle = '#14171A'; g.font = '900 62px "Segoe UI", system-ui, sans-serif';
  drawWrapped(g, 'Siap Kerja Rapi Tanpa Lembur di 2027?', 76, 350, W - 180, 74);

  roundRect(g, 76, 540, W - 184, 340, 22);
  g.fillStyle = '#FFFFFF'; g.fill();
  g.strokeStyle = '#14171A'; g.lineWidth = 3; g.stroke();

  g.fillStyle = '#065F46'; g.font = '900 24px "Segoe UI", system-ui, sans-serif';
  g.fillText('🎁 PAKET GRATIS SIAP PAKAI:', 112, 602);
  g.fillStyle = '#1E293B'; g.font = '700 30px "Segoe UI", system-ui, sans-serif';
  g.fillText('✅ Template Google Sheets Rekap + Ringkasan', 112, 672);
  g.fillText('✅ Bonus Skrip Auto-Timestamp Tanpa Coding', 112, 738);
  g.fillText('✅ 10 Prompt AI Harian (Guru, Admin & UMKM)', 112, 804);
  g.restore();

  if (t >= B.btn) {{
    const kb = outBack(prog(t, B.btn, B.btn + 0.5));
    const pulse = 1 + Math.sin(t * 5.2) * 0.03;
    g.save();
    g.globalAlpha = clamp(kb);
    g.translate(76 + (W - 184)/2, 1060);
    g.scale(pulse, pulse);
    roundRect(g, -330, -86, 660, 172, 26);
    g.fillStyle = '#14171A'; g.fill();
    roundRect(g, -330, -86, 660, 172, 26);
    g.strokeStyle = '#10B981'; g.lineWidth = 5; g.stroke();
    g.fillStyle = '#34D399'; g.font = '900 62px "Segoe UI", system-ui, sans-serif';
    g.textAlign = 'center'; g.textBaseline = 'middle';
    g.fillText('KOMEN "MAU"', 0, 4);
    g.restore();

    g.fillStyle = '#374151'; g.font = '800 30px "Segoe UI", system-ui, sans-serif';
    g.textAlign = 'center';
    g.fillText('📌 Save video ini + Follow @elekngganteng', 76 + (W - 184)/2, 1225);
    g.textAlign = 'left';
  }}

  drawCaptionBar(g, 'Save sebelum bikin file kerja tahun baru. Mau templatenya gratis? Komen MAU!', false, '#10B981');
}}
"""

    pages = [
        ("01-hook.html", "B1-IG3 Hook", s1),
        ("02-chaos.html", "B1-IG3 Chaos", s2),
        ("03-master-tab.html", "B1-IG3 Master Tab", s3),
        ("04-cta.html", "B1-IG3 CTA", s4),
    ]
    for fn, title, js in pages:
        (scenes_dir / fn).write_text(make_page(title, js), encoding="utf-8")

    extra_sfx = [
        ("thud.wav", sc["01-hook"]["start"] + 2.3, 0.32),
        ("pop.wav", sc["02-chaos"]["start"] + 1.5, 0.22),
        ("pop.wav", sc["03-master-tab"]["start"] + 4.1, 0.28),
        ("pop.wav", sc["04-cta"]["start"] + 0.75, 0.24),
    ]
    setup_audio_and_project(proj, pages, info, extra_sfx)


def build_b1_ig4(info: dict):
    proj = BASE / "reels_b1_ig4_notebooklm_pdf"
    scenes_dir = proj / "scenes"
    scenes_dir.mkdir(parents=True, exist_ok=True)
    sc = {s["slug"]: s for s in info["scenes"]}

    # SCENE 1: DARK WARNING HOOK — THICK 84-PAGE PDF INTO GENERIC CHAT -> HALLUCINATION WARNING
    d1 = sc["01-hook"]["scene_dur"]
    s1 = f"""
const B = {{ pdf: 0.25, warn: 1.95, END: {d1} }};
window.EVENTS = [{{ name: 'thud', t: B.warn }}];
const cam = camera({{
  width: W, height: H,
  keys: [[0, {{ x: W/2, y: H/2, zoom: 1.03 }}], [B.warn, {{ x: W/2, y: H/2, zoom: 1.06 }}]],
  shake: [{{ from: B.warn, to: B.warn + 0.45, amount: 16, turn: 0.7, speed: 15 }}]
}});

function draw(g, t) {{
  cam.apply(g, t, {{ scale: SCALE }});
  drawDarkBg(g, 'rgba(239,68,68,0.24)');

  roundRect(g, 76, 270, 210, 84, 14);
  g.fillStyle = '#DC2626'; g.fill();
  g.fillStyle = '#FFFFFF'; g.font = '900 54px "Segoe UI", system-ui, sans-serif';
  g.fillText('STOP!', 102, 331);

  g.fillStyle = '#F8FAFC'; g.font = '900 55px "Segoe UI", system-ui, sans-serif';
  drawWrapped(g, 'Jangan Asal Lempar PDF Tebal ke Chat AI Biasa!', 76, 424, W - 165, 67);

  // Thick PDF Document Card dropping into Generic AI Box
  const kp = outBack(prog(t, B.pdf, B.pdf + 0.5));
  g.save(); g.globalAlpha = clamp(kp);
  const py = 625 + (1 - kp) * 50;
  roundRect(g, 76, py, W - 172, 250, 24);
  g.fillStyle = '#1E2430'; g.fill();
  g.strokeStyle = '#475569'; g.lineWidth = 2.5; g.stroke();

  roundRect(g, 112, py + 42, 128, 164, 16);
  g.fillStyle = '#DC2626'; g.fill();
  g.fillStyle = '#FFFFFF'; g.font = '900 38px Consolas, monospace';
  g.fillText('PDF', 139, py + 118);
  g.font = '700 22px "Segoe UI", system-ui, sans-serif';
  g.fillText('84 Hal', 141, py + 158);

  g.fillStyle = '#F8FAFC'; g.font = '800 32px "Segoe UI", system-ui, sans-serif';
  g.fillText('Juknis_&_Modul_2027.pdf', 274, py + 95);
  g.fillStyle = '#94A3B8'; g.font = '600 25px "Segoe UI", system-ui, sans-serif';
  drawWrapped(g, 'Dilempar mentah ke AI chat umum: "Tolong ringkas isi aturannya..."', 274, py + 145, 580, 35);
  g.restore();

  // Hallucination Warning Box
  if (t >= B.warn) {{
    const kw = outBack(prog(t, B.warn, B.warn + 0.4));
    g.save(); g.globalAlpha = clamp(kw);
    roundRect(g, 76, 935, W - 172, 270, 24);
    g.fillStyle = '#7F1D1D'; g.fill();
    g.strokeStyle = '#F87171'; g.lineWidth = 4; g.stroke();

    g.fillStyle = '#FEF08A'; g.font = '900 34px "Segoe UI", system-ui, sans-serif';
    g.fillText('⚠️ BAHAYA: AI SUKA NGARANG BEBAS!', 110, 1008);
    g.fillStyle = '#FFFFFF'; g.font = '600 28px "Segoe UI", system-ui, sans-serif';
    drawWrapped(g, 'Jawaban kelihatan meyakinkan, padahal pasalnya nggak ada sama sekali di PDF aslimu.', 110, 1068, W - 240, 40);
    g.restore();
  }}

  g.setTransform(SCALE, 0, 0, SCALE, 0, 0);
  drawTopHud(g, 'TIPS AKURASI DOKUMEN', true, 0, 4, t, B.END, '#EF4444');
  drawCaptionBar(g, 'Jangan asal lempar PDF penting kantor atau modul tebal ke AI chat biasa!', true, '#EF4444');
}}
"""

    # SCENE 2: DARK PROBLEM — MIXING PDF + RANDOM INTERNET GUESSES
    d2 = sc["02-problem"]["scene_dur"]
    s2 = f"""
const B = {{ b1: 0.2, b2: 1.4, b3: 2.9, END: {d2} }};
window.EVENTS = [{{ name: 'pop', t: B.b2 }}, {{ name: 'pop', t: B.b3 }}];

function draw(g, t) {{
  drawDarkBg(g, 'rgba(245,158,11,0.2)');
  drawTopHud(g, 'KENAPA BISA NGARANG?', true, 1, 4, t, B.END, '#F59E0B');

  g.fillStyle = '#F8FAFC'; g.font = '900 53px "Segoe UI", system-ui, sans-serif';
  drawWrapped(g, 'AI Chat Umum Sering Mencampur 2 Sumber Ini:', 76, 315, W - 165, 65);

  // Two ingredient cards mixing into danger
  const k1 = outCubic(prog(t, B.b1, B.b1 + 0.45));
  g.save(); g.globalAlpha = k1;
  roundRect(g, 76, 485, 425, 250, 22);
  g.fillStyle = '#1E293B'; g.fill();
  g.strokeStyle = '#38BDF8'; g.lineWidth = 3; g.stroke();
  g.fillStyle = '#7DD3FC'; g.font = '900 24px "Segoe UI", system-ui, sans-serif';
  g.fillText('📄 ISI PDF ASLIMU', 106, 540);
  g.fillStyle = '#F8FAFC'; g.font = '700 27px "Segoe UI", system-ui, sans-serif';
  drawWrapped(g, 'Aturan resmi kantor, juknis, atau bab buku ajar.', 106, 595, 365, 38);
  g.restore();

  if (t >= B.b2) {{
    const k2 = outBack(prog(t, B.b2, B.b2 + 0.45));
    g.save(); g.globalAlpha = clamp(k2);
    roundRect(g, 535, 485, 425, 250, 22);
    g.fillStyle = '#3B181E'; g.fill();
    g.strokeStyle = '#F87171'; g.lineWidth = 3; g.stroke();
    g.fillStyle = '#FCA5A5'; g.font = '900 24px "Segoe UI", system-ui, sans-serif';
    g.fillText('🌐 TEBAKAN LUAR (❌)', 565, 540);
    g.fillStyle = '#F8FAFC'; g.font = '700 27px "Segoe UI", system-ui, sans-serif';
    drawWrapped(g, 'Asumsi umum internet yang belum tentu cocok!', 565, 595, 365, 38);
    g.restore();
  }}

  if (t >= B.b3) {{
    const k3 = outBack(prog(t, B.b3, B.b3 + 0.45));
    g.save(); g.globalAlpha = clamp(k3);
    roundRect(g, 76, 800, W - 196, 420, 24);
    g.fillStyle = '#1B202B'; g.fill();
    g.strokeStyle = '#F59E0B'; g.lineWidth = 3; g.stroke();

    g.fillStyle = '#FCD34D'; g.font = '900 28px "Segoe UI", system-ui, sans-serif';
    g.fillText('RAWAN FATAL KALAU DIPAKAI UNTUK:', 110, 864);

    const risks = [
      '1. Juknis administrasi & aturan resmi lembaga',
      '2. SOP kerja kantor atau kontrak klien UMKM',
      '3. Materi ajar & soal ujian siswa dari buku kurikulum',
    ];
    risks.forEach((r, idx) => {{
      roundRect(g, 110, 905 + idx * 96, W - 264, 76, 14);
      g.fillStyle = '#11151E'; g.fill();
      g.fillStyle = '#F8FAFC'; g.font = '700 26px "Segoe UI", system-ui, sans-serif';
      g.fillText(r, 134, 953 + idx * 96);
    }});
    g.restore();
  }}

  drawCaptionBar(g, 'Bahaya kalau isi dokumenmu tercampur tebakan internet untuk juknis, SOP, atau materi ajar.', true, '#F59E0B');
}}
"""

    # SCENE 3: BRIGHT CLEAN WORKSPACE — GOOGLE NOTEBOOKLM LIVE UI + CITATION [1] CLICK + PDF SOURCE HIGHLIGHT!
    d3 = sc["03-notebooklm-demo"]["scene_dur"]
    s3 = f"""
const B = {{ ui: 0.15, move: 3.1, click: 4.5, END: {d3} }};
window.EVENTS = [{{ name: 'pop', t: B.click }}];

const cam = camera({{
  width: W, height: H,
  keys: [
    [0, {{ x: W/2, y: H/2, zoom: 1.0 }}],
    [2.9, {{ x: W/2, y: H/2, zoom: 1.0 }}],
    [4.4, {{ x: 490, y: 950, zoom: 1.10 }}, 'inOutCubic'],
    [7.8, {{ x: 490, y: 950, zoom: 1.10 }}],
    [9.2, {{ x: W/2, y: H/2, zoom: 1.0 }}, 'inOutCubic']
  ]
}});

function draw(g, t) {{
  cam.apply(g, t, {{ scale: SCALE }});
  drawLightBg(g, false);

  g.save();
  g.globalAlpha = clamp(1 - (cam.at(t).zoom - 1) / 0.06);
  g.fillStyle = '#0F172A'; g.font = '900 52px "Segoe UI", system-ui, sans-serif';
  drawWrapped(g, 'Pakai Google NotebookLM (100% Gratis & Akurat!)', 76, 305, W - 170, 63);
  g.restore();

  // Clean NotebookLM App Window
  const wy = 435, ww = W - 172, wh = 925;
  roundRect(g, 76, wy, ww, wh, 24);
  g.fillStyle = '#FFFFFF'; g.fill();
  g.strokeStyle = '#CBD5E1'; g.lineWidth = 3; g.stroke();

  // App Header
  roundRect(g, 76, wy, ww, 66, 24);
  g.fillStyle = '#0284C7'; g.fill();
  g.fillStyle = '#FFFFFF'; g.font = '800 25px "Segoe UI", system-ui, sans-serif';
  g.fillText('📓  NotebookLM • notebooklm.google.com', 108, wy + 42);

  // Checked Sources Strip
  roundRect(g, 104, wy + 88, ww - 56, 86, 14);
  g.fillStyle = '#F1F5F9'; g.fill();
  g.fillStyle = '#334155'; g.font = '800 20px "Segoe UI", system-ui, sans-serif';
  g.fillText('SUMBER AKTIF (Hanya jawab dari file ini):', 124, wy + 120);
  g.fillStyle = '#0369A1'; g.font = '700 21px Consolas, monospace';
  g.fillText('☑️ Juknis_2027.pdf (84 hal)   ☑️ Modul_Bab2.pdf', 124, wy + 154);

  // AI Answer Card with Citation Badge [1]
  const clicked = t >= B.click;
  roundRect(g, 104, wy + 194, ww - 56, 290, 18);
  g.fillStyle = '#F8FAFC'; g.fill();
  g.strokeStyle = '#CBD5E1'; g.lineWidth = 2; g.stroke();

  g.fillStyle = '#0F172A'; g.font = '800 24px "Segoe UI", system-ui, sans-serif';
  g.fillText('Jawaban NotebookLM:', 130, wy + 238);
  g.fillStyle = '#1E293B'; g.font = '600 25px "Segoe UI", system-ui, sans-serif';
  drawWrapped(g, 'Batas pengumpulan laporan ditetapkan tanggal 10 setiap bulan dan wajib melampirkan rekap digital terverifikasi.', 130, wy + 282, ww - 110, 37);

  // Clickable Citation Chip [1 • Hal. 14] — measured dynamically
  const chipLabel = '🔗 [1] Kutipan Hal. 14';
  g.font = '900 23px "Segoe UI", system-ui, sans-serif';
  const chipW = Math.ceil(g.measureText(chipLabel).width) + 46;
  roundRect(g, 130, wy + 402, chipW, 54, 27);
  g.fillStyle = clicked ? '#0284C7' : '#E0F2FE'; g.fill();
  g.strokeStyle = '#0284C7'; g.lineWidth = 2.5; g.stroke();
  g.fillStyle = clicked ? '#FFFFFF' : '#0369A1';
  g.fillText(chipLabel, 153, wy + 437);

  // PDF Original Paragraph Drawer popping open when [1] is clicked!
  if (clicked) {{
    const kd = outBack(prog(t, B.click, B.click + 0.45));
    g.save(); g.globalAlpha = clamp(kd);
    const dy = wy + 510 + (1 - kd) * 35;
    roundRect(g, 104, dy, ww - 56, 380, 18);
    g.fillStyle = '#FFFBEB'; g.fill();
    g.strokeStyle = '#F59E0B'; g.lineWidth = 3; g.stroke();

    g.fillStyle = '#92400E'; g.font = '900 22px "Segoe UI", system-ui, sans-serif';
    g.fillText('📄 BUKTI PARAGRAF ASLI • Juknis_2027.pdf (Halaman 14, Pasal 3):', 130, dy + 46);

    // Yellow marker highlight behind exact quote
    roundRect(g, 126, dy + 72, ww - 104, 155, 12);
    g.fillStyle = '#FEF08A'; g.fill();
    g.fillStyle = '#111827'; g.font = '700 25px Georgia, serif';
    drawWrapped(g, '"Pasal 3 Ayat (2): Setiap unit kerja wajib menyerahkan laporan paling lambat tanggal 10 setiap bulan disertai lampiran rekap digital..."', 144, dy + 114, ww - 140, 37);

    roundRect(g, 126, dy + 252, ww - 104, 96, 14);
    g.fillStyle = '#DCFCE7'; g.fill();
    g.fillStyle = '#065F46'; g.font = '800 25px "Segoe UI", system-ui, sans-serif';
    g.fillText('✅ 100% Sesuai Dokumen Asli • Bebas Ngarang!', 150, dy + 310);
    g.restore();
  }} else {{
    g.fillStyle = '#64748B'; g.font = '700 24px "Segoe UI", system-ui, sans-serif';
    g.fillText('👆 Klik nomor kutipan untuk cek halaman asli di PDF kamu!', 120, wy + 560);
  }}

  // Animated Cursor clicking [1] Kutipan Hal. 14
  if (t >= B.move && t <= B.click + 1.4) {{
    const mk = inOutCubic(prog(t, B.move, B.click - 0.08));
    const cx = lerp(760, 260, mk);
    const cy = lerp(1080, wy + 432, mk);
    const ck = prog(t, B.click, B.click + 0.5);
    drawCursor(g, cx, cy, ck);
  }}

  g.setTransform(SCALE, 0, 0, SCALE, 0, 0);
  drawTopHud(g, 'SOLUSI GRATIS GOOGLE', false, 2, 4, t, B.END, '#0284C7');
  drawCaptionBar(g, 'Upload PDF ke NotebookLM: setiap jawaban punya nomor kutipan langsung ke paragraf asli!', false, '#0284C7');
}}
"""

    # SCENE 4: BRIGHT WARM PAPER CTA — SAVE & SHARE NOTEBOOKLM
    d4 = sc["04-cta"]["scene_dur"]
    s4 = f"""
const B = {{ card: 0.1, btn: 0.75, END: {d4} }};
window.EVENTS = [{{ name: 'pop', t: B.btn }}];

function draw(g, t) {{
  drawLightBg(g, true);
  drawTopHud(g, 'SIMPAN BIAR NGGAK LUPA', false, 3, 4, t, B.END, '#0284C7');

  const kc = outCubic(prog(t, B.card, B.card + 0.45));
  g.save(); g.globalAlpha = kc;
  g.fillStyle = '#14171A'; g.font = '900 60px "Segoe UI", system-ui, sans-serif';
  drawWrapped(g, 'Sering Pusing Baca PDF Puluhan Halaman?', 76, 350, W - 180, 72);

  roundRect(g, 76, 535, W - 184, 360, 24);
  g.fillStyle = '#FFFFFF'; g.fill();
  g.strokeStyle = '#14171A'; g.lineWidth = 3; g.stroke();

  g.fillStyle = '#0284C7'; g.font = '900 32px "Segoe UI", system-ui, sans-serif';
  g.fillText('📓 Google NotebookLM', 112, 604);
  g.fillStyle = '#1E293B'; g.font = '700 28px "Segoe UI", system-ui, sans-serif';
  g.fillText('✅ Gratis di notebooklm.google.com', 112, 672);
  g.fillText('✅ Hanya menjawab dari dokumen yang kamu upload', 112, 736);
  g.fillText('✅ Cocok buat Juknis, SOP Kantor, & Modul Guru', 112, 800);
  g.restore();

  if (t >= B.btn) {{
    const kb = outBack(prog(t, B.btn, B.btn + 0.5));
    const pulse = 1 + Math.sin(t * 5.0) * 0.028;
    g.save();
    g.globalAlpha = clamp(kb);
    g.translate(76 + (W - 184)/2, 1065);
    g.scale(pulse, pulse);
    roundRect(g, -360, -82, 720, 164, 26);
    g.fillStyle = '#0284C7'; g.fill();
    g.fillStyle = '#FFFFFF'; g.font = '900 44px "Segoe UI", system-ui, sans-serif';
    g.textAlign = 'center'; g.textBaseline = 'middle';
    g.fillText('📌 SAVE & SHARE KE TIM!', 0, 4);
    g.restore();

    g.fillStyle = '#374151'; g.font = '800 29px "Segoe UI", system-ui, sans-serif';
    g.textAlign = 'center';
    g.fillText('Follow @elekngganteng buat tips AI praktis tiap hari', 76 + (W - 184)/2, 1220);
    g.textAlign = 'left';
  }}

  drawCaptionBar(g, 'Save biar nggak lupa namanya & bagikan ke grup guru atau teman kantor!', false, '#0284C7');
}}
"""

    pages = [
        ("01-hook.html", "B1-IG4 Hook", s1),
        ("02-problem.html", "B1-IG4 Problem", s2),
        ("03-notebooklm-demo.html", "B1-IG4 NotebookLM Demo", s3),
        ("04-cta.html", "B1-IG4 CTA", s4),
    ]
    for fn, title, js in pages:
        (scenes_dir / fn).write_text(make_page(title, js), encoding="utf-8")

    extra_sfx = [
        ("thud.wav", sc["01-hook"]["start"] + 1.95, 0.32),
        ("pop.wav", sc["02-problem"]["start"] + 1.4, 0.22),
        ("pop.wav", sc["03-notebooklm-demo"]["start"] + 4.5, 0.28),
        ("pop.wav", sc["04-cta"]["start"] + 0.75, 0.24),
    ]
    setup_audio_and_project(proj, pages, info, extra_sfx)


if __name__ == "__main__":
    timings = json.loads(TIMINGS_PATH.read_text(encoding="utf-8"))
    build_b1_ig3(timings["reels_b1_ig3_satu_tab_2027"])
    build_b1_ig4(timings["reels_b1_ig4_notebooklm_pdf"])
    print("BUILT_B1_IG3_AND_IG4_MOTLAB_PROJECTS")
