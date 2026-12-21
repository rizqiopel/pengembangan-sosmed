import asyncio
import json
import subprocess
from pathlib import Path
import edge_tts

BASE = Path(r"H:\01_Projects\00_pengembangan_sosmed\konten\minggu_1")
VOICE = "id-ID-ArdiNeural"
RATE = "+8%"

REELS = {
    "reels_ig2_prompt_ptf": [
        ("01-hook", "Jawaban AI kamu masih kaku dan ketahuan banget hasil copas? Ternyata ini salahnya."),
        ("02-before", "Kebanyakan orang cuma ngetik satu kalimat, misalnya: buatkan surat undangan rapat. Ya wajar kalau hasilnya datar dan generik."),
        ("03-ptf", "Coba pakai rumus P T F setiap kali nulis prompt. P, Peran: AI jadi siapa. T, Target dan Konteks: untuk siapa dan tujuannya apa. F, Format: mau tabel, poin, atau maksimal satu halaman."),
        ("04-after", "Begitu tiga hal ini masuk, hasilnya langsung rapi, sopan, lengkap dengan tabel jadwal, dan tinggal pakai."),
        ("05-cta", "Simpan video ini biar nanti tinggal contek rumusnya. Follow buat tips AI praktis tiap minggu!"),
    ],
    "reels_ig4_data_aman": [
        ("01-hook", "Stop! Jangan pernah ketik tiga data ini ke ChatGPT atau Gemini."),
        ("02-three-data", "Pertama, identitas pribadi asli seperti NIK, nomor KK, alamat rumah, dan nomor HP. Kedua, password, API key, dan data mutasi keuangan. Ketiga, dokumen rahasia kantor atau lembaga tanpa izin."),
        ("03-solution", "Solusinya gampang: samarkan dulu pakai nama dummy seperti Siswa A atau Klien Satu. Atau cukup minta AI buatkan rumus dan template-nya saja, lalu isi data aslinya secara offline."),
        ("04-cta", "Share video ini ke teman kerja atau grup kantor biar sama-sama aman pakai AI!"),
    ],
    "reels_ig5_paket_gratis": [
        ("01-hook", "Biar kerjaan minggu depan nggak bikin lembur lagi, saya bikinin satu paket gratis buat kamu."),
        ("02-sheets-preview", "Isinya pertama, template Google Sheets rekap tugas harian yang sudah ada ringkasan otomatis plus skrip auto-timestamp."),
        ("03-prompts-preview", "Kedua, sepuluh prompt AI siap pakai buat admin, guru, dan UMKM. Mulai dari bikin surat resmi, ringkas rapat, sampai bikin rumus Sheets. Tinggal copy dan ganti bagian dalam kurung."),
        ("04-cta", "Mau paket gratisnya? Follow akun ini dan komen MAU di bawah, nanti link-nya langsung saya kirim ke DM!"),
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

        # Create 0.30s silence file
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
                        await asyncio.sleep(0.8)
                        break
                    except Exception as ex:
                        last_err = ex
                        await asyncio.sleep(2.0 * attempt)
                if last_err is not None:
                    raise last_err
            dur = ffprobe_duration(wav_path)
            # Add tail padding (0.30s between scenes, 0.60s on last scene)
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
