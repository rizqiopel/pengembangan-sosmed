import asyncio
import json
import subprocess
from pathlib import Path
import edge_tts

BASE = Path(r"H:\01_Projects\00_pengembangan_sosmed\konten\batch_31_des_2_jan")
VOICE = "id-ID-ArdiNeural"
RATE = "+8%"

REELS = {
    "reels_b2_ig3_rekap_2027": [
        (
            "01-hook",
            "STOP! Jangan bikin file rekap dua ribu dua puluh tujuh dari nol lagi. Lihat nih, begitu status diubah jadi Selesai, jam dan laporannya jalan sendiri.",
        ),
        (
            "02-auto-timestamp",
            "Di tab Data Master, semua tugas dan rekap sepanjang tahun masuk ke satu tabel. Begitu dropdown status diganti jadi Selesai, kolom waktu selesai otomatis terisi tanggal dan jam lewat Apps Script.",
        ),
        (
            "03-dashboard-pdf",
            "Di tab Ringkasan, cukup pilih bulan di dropdown, semua angka KPI dan grafik langsung berubah otomatis. Tinggal klik menu Rekap dua ribu dua puluh tujuh, satu klik laporan PDF langsung tersimpan rapi di Google Drive.",
        ),
        (
            "04-cta",
            "File Excel, kode Apps Script siap tempel, plus PDF sepuluh prompt AI-nya sudah saya bundling gratis. Simpan videonya dan komen MAU di bawah ya!",
        ),
    ],
    "reels_b2_ig4_ai_ke_tabel": [
        (
            "01-hook",
            "STOP copy paste hasil AI ke Google Sheets satu baris satu baris. Itu buang waktu banget!",
        ),
        (
            "02-before-mess",
            "Biasanya kita minta AI bikin daftar jadwal atau tugas, hasilnya malah poin-poin dengan pembuka panjang. Pas ditempel ke Sheets, semuanya numpuk berantakan di kolom A.",
        ),
        (
            "03-after-table-gemini",
            "Cukup tambahkan kalimat ini di akhir prompt: buat dalam bentuk tabel tanpa teks pembuka atau penutup. Sekali tempel langsung terpisah rapi per kolom! Atau di Gemini, tinggal klik tombol Export to Sheets.",
        ),
        (
            "04-cta",
            "Simpan trik simpel ini biar kerjaan minggu depan jauh lebih cepat, dan bagikan ke teman yang masih sering lembur rapihin tabel!",
        ),
    ],
    "reels_b2_ig7_siap_senin_15m": [
        (
            "01-hook",
            "STOP! Jangan masuk kerja Senin empat Januari nanti sambil buka sepuluh tab berantakan dan bingung mulai dari mana.",
        ),
        (
            "02-min-1-10",
            "Pakai alur lima belas menit ini. Menit satu sampai lima, upload PDF proker atau silabus ke NotebookLM untuk ambil daftar deadline Januari yang akurat. Menit enam sampai sepuluh, pindahkan ke satu Tab Master di Google Sheets.",
        ),
        (
            "03-min-11-15",
            "Terakhir, menit sebelas sampai lima belas, simpan satu template prompt rutin mingguan pakai rumus peran, tugas, dan format di catatan. Jadi Senin pagi tinggal ganti isi dalam kurung.",
        ),
        (
            "04-cta",
            "Lima belas menit sekarang bisa hemat berjam-jam minggu depan. Simpan video ini dan bagikan ke rekan kerja atau grup guru biar Senin nanti lebih tenang!",
        ),
    ],
}


def ffprobe_duration(path: Path) -> float:
    out = subprocess.check_output(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "default=noprint_wrappers=1:nokey=1",
            str(path),
        ],
        text=True,
    ).strip()
    return float(out)


async def synth_all():
    timings = {}
    for proj_name, segs in REELS.items():
        proj_dir = BASE / proj_name
        audio_dir = proj_dir / "audio"
        seg_dir = audio_dir / "_segs"
        seg_dir.mkdir(parents=True, exist_ok=True)
        (proj_dir / "scenes").mkdir(parents=True, exist_ok=True)

        proj_timings = []
        concat_list = seg_dir / "concat.txt"
        concat_lines = []

        sil_wav = seg_dir / "silence.wav"
        subprocess.run(
            [
                "ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
                "-t", "0.30", "-c:a", "pcm_s16le", str(sil_wav),
            ],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )

        cursor = 0.0
        for idx, (slug, text) in enumerate(segs):
            mp3_path = seg_dir / f"{slug}.mp3"
            wav_path = seg_dir / f"{slug}.wav"
            if not (wav_path.exists() and wav_path.stat().st_size > 10000):
                last_err = None
                for attempt in range(1, 5):
                    try:
                        comm = edge_tts.Communicate(text, VOICE, rate=RATE)
                        await comm.save(str(mp3_path))
                        subprocess.run(
                            [
                                "ffmpeg", "-y", "-i", str(mp3_path),
                                "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", str(wav_path),
                            ],
                            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                        )
                        last_err = None
                        await asyncio.sleep(0.5)
                        break
                    except Exception as ex:
                        last_err = ex
                        await asyncio.sleep(2.0 * attempt)
                if last_err is not None:
                    raise last_err
            dur = ffprobe_duration(wav_path)
            pad = 0.60 if idx == len(segs) - 1 else 0.30
            scene_dur = round(dur + pad, 2)
            proj_timings.append({
                "slug": slug,
                "voice_dur": round(dur, 2),
                "scene_dur": scene_dur,
                "start": round(cursor, 2),
                "text": text,
            })
            cursor += scene_dur
            concat_lines.append(f"file '{wav_path.as_posix()}'")
            if idx < len(segs) - 1:
                concat_lines.append(f"file '{sil_wav.as_posix()}'")
            else:
                sil_end = seg_dir / "silence_end.wav"
                subprocess.run(
                    [
                        "ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
                        "-t", "0.60", "-c:a", "pcm_s16le", str(sil_end),
                    ],
                    check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                )
                concat_lines.append(f"file '{sil_end.as_posix()}'")

        concat_list.write_text("\n".join(concat_lines), encoding="utf-8")
        vo_wav = audio_dir / "vo.wav"
        subprocess.run(
            [
                "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_list),
                "-c:a", "pcm_s16le", str(vo_wav),
            ],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        timings[proj_name] = {
            "total": round(cursor, 2),
            "vo_wav_dur": round(ffprobe_duration(vo_wav), 2),
            "scenes": proj_timings,
        }

    out_json = BASE / "vo_timings.json"
    out_json.write_text(json.dumps(timings, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(timings, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    asyncio.run(synth_all())
