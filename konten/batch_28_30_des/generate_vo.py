import asyncio
import json
import subprocess
from pathlib import Path
import edge_tts

BASE = Path(r"H:\01_Projects\00_pengembangan_sosmed\konten\batch_28_30_des")
VOICE = "id-ID-ArdiNeural"
RATE = "+8%"

REELS = {
    "reels_b1_ig3_satu_tab_2027": [
        (
            "01-hook",
            "Stop! Masuk tahun dua ribu dua puluh tujuh nanti, jangan lagi bikin dua belas file rekap terpisah buat Januari sampai Desember.",
        ),
        (
            "02-chaos",
            "Kebiasaan ini bikin folder berantakan, dan giliran diminta laporan setahun penuh, kamu harus copy paste manual satu per satu.",
        ),
        (
            "03-master-tab",
            "Ubah polanya pakai satu file saja. Semua data sepanjang tahun masuk ke satu Tab Master, lalu buat satu Tab Ringkasan dengan pilihan bulan yang angkanya berubah otomatis pakai rumus dari Gemini.",
        ),
        (
            "04-cta",
            "Simpan video ini sebelum bikin file kerja tahun baru. Mau template dasarnya gratis? Follow dan komen MAU di bawah!",
        ),
    ],
    "reels_b1_ig4_notebooklm_pdf": [
        (
            "01-hook",
            "Stop! Jangan asal lempar file PDF penting kantor atau modul tebal ke AI chat biasa kalau nggak mau isinya ngarang.",
        ),
        (
            "02-problem",
            "AI chat umum kadang mencampur isi dokumenmu dengan tebakan dari internet. Ini bahaya banget kalau buat juknis, aturan kantor, atau materi ajar.",
        ),
        (
            "03-notebooklm-demo",
            "Solusinya, pakai NotebookLM gratis dari Google. Kamu tinggal upload PDF atau dokumenmu, tanya apa saja, dan setiap jawabannya punya nomor kutipan yang langsung menunjuk paragraf asli di file kamu.",
        ),
        (
            "04-cta",
            "Simpan video ini biar nggak lupa namanya, dan bagikan ke grup guru atau teman kantor yang sering pusing baca PDF tebal!",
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
                        await asyncio.sleep(0.6)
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
