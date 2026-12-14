"""Edit footage POV (tanpa transkrip) jadi klip vertikal 1080x1920: potong, stabilize, speed ramp, hook, loudness, dan sambung klip dengan transisi.

usage: python edit_pov.py in.mp4 [--out out.mp4] [--start 5] [--dur 25] [--stabilize] [--ramp 3-6:2.0] [--look hangat] [--zoom 0-4:1.2] [--hook "teks" [--hook-gaya bersih]] [--akhir "teks"] [--angin]
       python edit_pov.py --join a.mp4 b.mp4 [c.mp4 ...] --out x.mp4 [--transition fade] [--xdur 0.5]
       python edit_pov.py --selftest
--ramp S-E:F memutar detik S sampai E (setelah dipotong) dengan kecepatan F (0.5 sampai 2.0). --hook memakai | untuk memaksa baris baru. --hook-gaya bersih: teks putih bergaris tepi, muncul dan hilang pelan, tanpa kotak (bawaan: kotak).
--akhir menampilkan teks (gaya bersih) di 2,5 detik terakhir klip: untuk jawaban dari hook (payoff).
--angin membuang gemuruh angin di bawah 110 Hz sebelum loudness. --join dengan --transition potong menyambung dengan potongan langsung (tanpa efek).
--look memberi warna (hangat, sejuk, kontras, sinematik).
--zoom S-E:Z mendorong masuk pelan dari 1.0x ke Zx (1.05 sampai 1.5) antara detik S dan E hasil akhir. --join memakai klip hasil edit_pov.py.
Hasil diperiksa lagi dengan check.py. Tidak mengunggah apa pun.
"""
import argparse, os, re, shutil, subprocess, sys, tempfile, textwrap
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import tool, run, ffprobe

W, H, FPS = 1080, 1920, 30
LOUDNORM = "loudnorm=I=-14:TP=-1.5:LRA=11"
HIGHPASS = "highpass=f=110,"  # gemuruh angin mikrofon ponsel, bukan suara yang ingin didengar  # ponytail: satu putaran, dua putaran kalau loudness meleset
# ponytail: empat preset (colortemperature, eq, colorbalance), tanpa file LUT. lut3d bila perlu look khusus (butuh salin .cube ke folder kerja).
LOOKS = {
    "hangat": "colortemperature=temperature=5200,eq=saturation=1.12:contrast=1.04",
    "sejuk": "colortemperature=temperature=8000,eq=saturation=1.05",
    "kontras": "eq=contrast=1.15:saturation=1.1,curves=preset=medium_contrast",
    "sinematik": "eq=contrast=1.1:saturation=0.9,colorbalance=rs=-.04:bs=.05:rh=.05:bh=-.04",
}
TRANSITIONS = {"potong", "fade", "fadeblack", "dissolve", "wipeleft", "wiperight", "slideleft", "slideright", "circleopen", "zoomin"}
ENC = ["-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart"]
# ponytail: keluaran di-encode ulang tiap langkah (edit lalu join), kualitas turun sedikit. Satu graf bila terasa.


def font_file():
    fc = shutil.which("fc-match")
    if fc:
        r = subprocess.run([fc, "-f", "%{file}", "sans:bold"], capture_output=True, text=True)
        if r.returncode == 0 and r.stdout.strip():
            return r.stdout.strip()
    sys.exit("font tidak ditemukan (butuh fc-match). Pasang fontconfig atau font sans.")


def parse_span(s, flag, lo, hi):
    """Baca 'S-E:V' dengan 0 <= S < E dan lo <= V <= hi."""
    try:
        span, v = s.split(":")
        a, b = span.split("-")
        r = (float(a), float(b), float(v))
    except ValueError:
        sys.exit(f"{flag} harus berbentuk S-E:V, misalnya 3-6:{hi} (dapat {s!r})")
    if not (0 <= r[0] < r[1]) or not (lo <= r[2] <= hi):
        sys.exit(f"{flag}: butuh 0 <= S < E dan nilai {lo} sampai {hi}")
    return r


def parse_ramp(s):
    return parse_span(s, "--ramp", 0.5, 2.0)


def parse_zoom(s):
    return parse_span(s, "--zoom", 1.05, 1.5)


def build_vf(trf=None, hook_file=None, font=None, ramp=None, look=None, zoom=None, gaya="kotak", akhir=None):
    """Rantai filter video. Urutan: stabilize, speed ramp, isi 9:16, fps tetap, teks hook di 3 detik pertama."""
    f = []
    if trf:
        f.append(f"vidstabtransform=input={trf}:smoothing=15:zoom=2")
    if ramp:
        s, e, k = ramp
        f.append(f"setpts='(if(lt(T,{s}),T,if(lt(T,{e}),{s}+(T-{s})/{k},{s}+({e}-{s})/{k}+(T-{e}))))/TB'")
    f.append(f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1,fps={FPS}")
    if zoom:
        # ponytail: scale per frame lalu crop tengah, bukan zoompan (zoompan bergetar karena posisi bulat).
        # Ease smoothstep. Ukuran bulat genap bisa menggeser 1-2 piksel per frame, cukup halus untuk dorongan pelan.
        s, e, k = zoom
        pr = f"clip((t-{s})/({e}-{s}),0,1)"
        z = f"(1+({k}-1)*{pr}*{pr}*(3-2*{pr}))"
        f.append(f"scale=w='trunc({W}*{z}/2)*2':h='trunc({H}*{z}/2)*2':eval=frame:flags=bicubic,crop={W}:{H}")
    if look:
        f.append(LOOKS[look])
    if hook_file:
        # y=h*0.18: di bawah tepi atas, di atas area tombol platform. Teks dibaca dari berkas, bebas masalah escape.
        if gaya == "bersih":
            # Tanpa kotak: garis tepi tipis agar terbaca di langit terang maupun jalan gelap. Fade 0.3 detik masuk dan keluar.
            a = "if(lt(t,0.3),t/0.3,if(lt(t,2.7),1,max(0,(3-t)/0.3)))"
            f.append(f"drawtext=fontfile={font}:textfile={hook_file}:fontsize=58:fontcolor=white:borderw=3:bordercolor=black@0.55:"
                     f"line_spacing=10:x=(w-text_w)/2:y=h*0.13:alpha='{a}':enable='between(t,0,3)'")
        else:
            f.append(f"drawtext=fontfile={font}:textfile={hook_file}:fontsize=64:fontcolor=white:"
                     f"box=1:boxcolor=black@0.55:boxborderw=24:x=(w-text_w)/2:y=h*0.18:enable='between(t,0,3)'")
    if akhir:
        # akhir = (berkas teks, detik mulai, detik selesai). Gaya bersih, fade masuk 0.3 detik, lalu bertahan sampai frame terakhir.
        af, s, e = akhir
        a = f"min(1,(t-{s})/0.3)"
        f.append(f"drawtext=fontfile={font}:textfile={af}:fontsize=58:fontcolor=white:borderw=3:bordercolor=black@0.55:"
                 f"line_spacing=10:x=(w-text_w)/2:y=h*0.13:alpha='{a}':enable='between(t,{s},{e})'")
    return ",".join(f)


def build_af(ramp=None, total=None, angin=False):
    """Graf audio dari [0:a] ke [a]. Dengan ramp: pecah tiga bagian, atempo di bagian tengah, sambung lagi."""
    pre = HIGHPASS if angin else ""
    if not ramp:
        return f"[0:a]{pre}{LOUDNORM}[a]"
    s, e, k = ramp
    segs = []  # (filter, ) per bagian yang tidak kosong
    if s > 0:
        segs.append(f"atrim=end={s},asetpts=PTS-STARTPTS")
    segs.append(f"atrim=start={s}:end={e},asetpts=PTS-STARTPTS,atempo={k}")
    if total is None or e < total:
        segs.append(f"atrim=start={e},asetpts=PTS-STARTPTS")
    n = len(segs)
    g = f"[0:a]asplit={n}" + "".join(f"[s{i}]" for i in range(n)) + ";"
    g += ";".join(f"[s{i}]{x}[p{i}]" for i, x in enumerate(segs)) + ";"
    g += "".join(f"[p{i}]" for i in range(n)) + f"concat=n={n}:v=0:a=1,{pre}{LOUDNORM}[a]"
    return g


def wrap_hook(text, width=20, gaya="kotak"):
    """drawtext tidak membungkus baris. Lebar per baris mengikuti gaya: kotak 20 (22 bila ada |), bersih 28 bila ada |.
    Tanda | memaksa baris baru (supaya tidak ada kata yatim di baris terakhir). Segmen kosong dibuang."""
    w = (28 if gaya == "bersih" else 22) if "|" in text else width
    return "\n".join(l for part in text.split("|") if part.strip() for l in textwrap.wrap(part.strip(), w))


def media_info(path):
    info = ffprobe(path)
    v = next((x for x in info["streams"] if x["codec_type"] == "video"), None)
    if v is None:
        sys.exit(f"{path}: tidak ada aliran video")
    return float(info["format"]["duration"]), (v["width"], v["height"]), any(x["codec_type"] == "audio" for x in info["streams"])


def edit(src, out, start=None, dur=None, stabilize=False, hook=None, ramp=None, look=None, zoom=None, gaya="kotak", angin=False, akhir=None):
    ff = tool("ffmpeg")
    src, out = Path(src).resolve(), Path(out).resolve()
    if out.exists():
        sys.exit(f"{out} sudah ada, tidak ditimpa. Hapus atau pilih --out lain.")
    if (start is not None and start < 0) or (dur is not None and dur <= 0):
        sys.exit("--start harus >= 0 dan --dur harus > 0")
    full, _, audio = media_info(src)
    total = dur if dur is not None else full - (start or 0)
    if ramp and ramp[0] >= total:
        sys.exit(f"--ramp mulai di detik {ramp[0]}, klip hanya {total:.1f} detik")
    out_total = total
    if ramp:
        s, e, k = ramp
        seg = min(e, total) - s
        out_total = total - seg + seg / k
    if zoom:  # zoom memakai detik hasil akhir (out_total sudah memperhitungkan ramp)
        if zoom[0] >= out_total:
            sys.exit(f"--zoom mulai di detik {zoom[0]}, klip hasil hanya {out_total:.1f} detik")
        if zoom[1] > out_total:
            print(f"peringatan: --zoom berakhir di detik {zoom[1]}, klip hasil {out_total:.1f} detik, zoom tidak mencapai {zoom[2]}x", file=sys.stderr)
    if hook and akhir and out_total < 5.5:
        sys.exit(f"--hook (0 sampai 3 detik) dan --akhir (2,5 detik terakhir) bertumpuk pada klip {out_total:.1f} detik. Pakai klip minimal 5,5 detik.")
    trim = (["-ss", str(start)] if start is not None else []) + (["-t", str(dur)] if dur is not None else [])
    # Berkas sementara memakai nama relatif di folder kerja sementara, supaya karakter aneh di path
    # (titik dua, koma, kutip) tidak merusak filtergraph.
    cwd = os.getcwd()
    with tempfile.TemporaryDirectory() as td:
        os.chdir(td)
        try:
            trf = None
            if stabilize:
                trf = "t.trf"
                run([ff, "-y", *trim, "-i", str(src), "-vf", f"vidstabdetect=result={trf}", "-f", "null", "-"], capture=True)
            hook_file = font = None
            if hook:
                if len(hook.split()) > 9:
                    print("peringatan: hook lebih dari 9 kata, mungkin tidak muat", file=sys.stderr)
                hook_file, font = "hook.txt", "font.ttf"
                Path(hook_file).write_text(wrap_hook(hook, gaya=gaya), encoding="utf-8")
                shutil.copyfile(font_file(), font)
            akhir_arg = None
            if akhir:
                if not font:
                    font = "font.ttf"
                    shutil.copyfile(font_file(), font)
                Path("akhir.txt").write_text(wrap_hook(akhir, gaya="bersih"), encoding="utf-8")
                akhir_arg = ("akhir.txt", max(0.0, round(out_total - 2.5, 2)), round(out_total, 2))
            graph = f"[0:v]{build_vf(trf, hook_file, font, ramp, look, zoom, gaya, akhir_arg)}[v]"
            if audio:
                graph += ";" + build_af(ramp, total, angin)
            cmd = [ff, "-y", *trim, "-i", str(src), "-filter_complex", graph, "-map", "[v]"]
            cmd += ["-map", "[a]"] if audio else ["-an"]
            run(cmd + ENC + [str(out)], capture=True)
        finally:
            os.chdir(cwd)
    return out


def join(clips, out, transition="fade", xdur=0.5):
    """Sambung klip hasil edit() dengan xfade (video) dan acrossfade (audio)."""
    if transition not in TRANSITIONS:
        sys.exit(f"transisi {transition!r} tidak dikenal. Pilihan: {', '.join(sorted(TRANSITIONS))}")
    if len(clips) < 2:
        sys.exit("--join butuh minimal dua klip")
    if xdur <= 0:
        sys.exit("--xdur harus > 0")
    if Path(out).exists():
        sys.exit(f"{out} sudah ada, tidak ditimpa. Hapus atau pilih --out lain.")
    infos = [media_info(c) for c in clips]
    if {i[1] for i in infos} != {(W, H)}:
        sys.exit(f"semua klip harus {W}x{H}. Jalankan edit_pov.py pada tiap klip dulu.")
    if len({i[2] for i in infos}) != 1:
        sys.exit("semua klip harus sama: semuanya beraudio atau semuanya tanpa audio")
    if transition != "potong" and any(i[0] <= 2 * xdur for i in infos):
        sys.exit(f"tiap klip harus lebih panjang dari {2 * xdur} detik")
    audio = infos[0][2]
    if transition == "potong":
        # Potongan langsung. Fade 20 ms di tiap sambungan audio supaya tidak ada bunyi klik.
        g = []
        for i, (d, _, _) in enumerate(infos):
            if audio:
                g.append(f"[{i}:a]afade=t=in:d=0.02,afade=t=out:st={d - 0.02:.3f}:d=0.02[a{i}]")
        ins = "".join(f"[{i}:v][a{i}]" if audio else f"[{i}:v]" for i in range(len(clips)))
        g.append(f"{ins}concat=n={len(clips)}:v=1:a={1 if audio else 0}[v][a]" if audio else f"{ins}concat=n={len(clips)}:v=1:a=0[v]")
        cmd = [tool("ffmpeg"), "-y"] + [x for c in clips for x in ("-i", str(c))]
        cmd += ["-filter_complex", ";".join(g), "-map", "[v]"] + (["-map", "[a]"] if audio else ["-an"])
        run(cmd + ENC + [str(out)], capture=True)
        return out
    g, acc, prev_v, prev_a = [], 0.0, "[0:v]", "[0:a]"
    for i in range(1, len(clips)):
        acc += infos[i - 1][0]
        off = acc - i * xdur
        g.append(f"{prev_v}[{i}:v]xfade=transition={transition}:duration={xdur}:offset={off:.3f}[v{i}]")
        prev_v = f"[v{i}]"
        if audio:
            g.append(f"{prev_a}[{i}:a]acrossfade=d={xdur}[a{i}]")
            prev_a = f"[a{i}]"
    cmd = [tool("ffmpeg"), "-y"] + [x for c in clips for x in ("-i", str(c))]
    cmd += ["-filter_complex", ";".join(g), "-map", prev_v] + (["-map", prev_a] if audio else ["-an"])
    run(cmd + ENC + [str(out)], capture=True)
    return out


def avg_uv(path):
    """Rata-rata U dan V (chroma) frame ke-5. Abu-abu netral: 128, 128. V naik = lebih merah, U naik = lebih biru."""
    r = run([tool("ffmpeg"), "-i", str(path), "-vf",
             "select=eq(n\\,5),signalstats,metadata=print:key=lavfi.signalstats.UAVG:file=-,"
             "metadata=print:key=lavfi.signalstats.VAVG:file=-", "-frames:v", "1", "-f", "null", "-"], capture=True)
    vals = dict(l.split("=", 1) for l in (r.stdout + r.stderr).splitlines() if l.startswith("lavfi.signalstats."))
    return float(vals["lavfi.signalstats.UAVG"]), float(vals["lavfi.signalstats.VAVG"])


def frame_psnr(a, b, n):
    """PSNR antara frame ke-n dari dua video (per nomor frame, bukan detik: lebih tetap). inf = identik."""
    g = f"[0:v]select=eq(n\\,{n})[x];[1:v]select=eq(n\\,{n})[y];[x][y]psnr"
    r = run([tool("ffmpeg"), "-i", str(a), "-i", str(b), "-filter_complex", g, "-frames:v", "1", "-f", "null", "-"], capture=True)
    return float(re.search(r"average:(\S+)", r.stderr + r.stdout).group(1))


def selftest():
    ff = tool("ffmpeg")
    has_stab = "vidstabdetect" in run([ff, "-hide_banner", "-filters"], capture=True).stdout
    assert "vidstabtransform" in build_vf(trf="x.trf") and "drawtext" not in build_vf() and "setpts" not in build_vf()
    assert "enable='between(t,0,3)'" in build_vf(hook_file="h.txt", font="f.ttf")
    assert "box=1" in build_vf(hook_file="h.txt", font="f.ttf") and "box=1" not in build_vf(hook_file="h.txt", font="f.ttf", gaya="bersih")
    assert "setpts" in build_vf(ramp=(1, 2, 2.0)) and build_af((0, 2, 2.0), total=2).count("atrim") == 1
    assert "between(t,3.5,6)" in build_vf(font="f.ttf", akhir=("a.txt", 3.5, 6)) and "a.txt" not in build_vf()
    assert "highpass=f=110" in build_af(angin=True) and "highpass" not in build_af()
    assert "highpass=f=110" in build_af((0, 2, 2.0), total=2, angin=True) and "highpass" not in build_af((0, 2, 2.0), total=2)
    assert parse_ramp("3-6:2.0") == (3.0, 6.0, 2.0) and parse_zoom("0-4:1.2") == (0.0, 4.0, 1.2)
    assert "eval=frame" in build_vf(zoom=(0, 2, 1.2)) and LOOKS["hangat"] in build_vf(look="hangat")
    for bad in ("0-4:1.01", "0-4:2", "4-0:1.2"):
        try:
            parse_zoom(bad)
        except SystemExit:
            continue
        raise AssertionError(bad)
    assert max(map(len, wrap_hook("Turunan ini selalu bikin deg-degan semua orang").split("\n"))) <= 20
    assert wrap_hook("Road bike pakai sandal|di jalan basah.") == "Road bike pakai sandal\ndi jalan basah."
    assert wrap_hook("a||b") == "a\nb" and wrap_hook("|x") == "x"
    assert max(map(len, wrap_hook("Sandalnya masih nempel|Jangan ditiru sama sekali ya", gaya="bersih").split("\n"))) <= 28
    assert wrap_hook("Gowes road bike|pakai sandal.|Hujan pula.") == "Gowes road bike\npakai sandal.\nHujan pula."
    for bad in ("3-6:3", "6-3:1", "x", "-1-2:1"):
        try:
            parse_ramp(bad)
        except SystemExit:
            continue
        raise AssertionError(bad)
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        src, mute = td / "src.mp4", td / "mute.mp4"
        run([ff, "-y", "-f", "lavfi", "-i", "testsrc=size=1920x1080:rate=30:duration=4",
             "-f", "lavfi", "-i", "sine=frequency=440:duration=4", "-shortest", str(src)], capture=True)
        run([ff, "-y", "-i", str(src), "-an", "-c:v", "copy", str(mute)], capture=True)
        # (nama, sumber, opsi, durasi yang diharapkan). Ramp 0.5-1.5 pada klip 3 detik: cepat 2x = 2.5 dtk, lambat 0.5x = 4.0 dtk.
        cases = (("a", src, {"hook": "Turunan ini bikin deg-degan"}, 2.0), ("end", src, {"akhir": "Teks penutup tes"}, 2.0), ("clean", src, {"hook": "Teks bersih tanpa kotak", "gaya": "bersih"}, 2.0), ("b", mute, {}, 2.0),
                 ("c", src, {"stabilize": has_stab}, 2.0), ("fast", src, {"ramp": (0.5, 1.5, 2.0)}, 2.5),
                 ("slow", src, {"ramp": (0.5, 1.5, 0.5)}, 4.0),
                 ("look", src, {"look": "sinematik", "zoom": (0.0, 1.5, 1.3), "hook": "Tes warna dan zoom"}, 2.0),
                 ("allv", src, {"ramp": (0.5, 1.5, 2.0), "zoom": (0.0, 2.0, 1.2), "look": "kontras"}, 2.5), ("head", mute, {"ramp": (0, 1, 2.0)}, 2.5))
        outs = {}
        for name, s, kw, want in cases:
            out = outs[name] = td / f"{name}.mp4"
            edit(s, out, start=0.0, dur=(3 if want != 2.0 else 2), **kw)
            d, size, aud = media_info(out)
            assert size == (W, H), (name, size)
            assert abs(d - want) < 0.3, (name, d, want)
            assert aud == (s is src), name
        for tr, group in (("fade", ("a", "c")), ("slideleft", ("a", "fast")), ("fade", ("b", "head"))):
            out = td / f"j_{tr}_{'_'.join(group)}.mp4"
            join([outs[g] for g in group], out, transition=tr, xdur=0.5)
            d, size, _ = media_info(out)
            want = sum(media_info(outs[g])[0] for g in group) - 0.5
            assert size == (W, H) and abs(d - want) < 0.3, (tr, group, d, want)
        gray = td / "gray.mp4"  # arah warna: hangat harus menaikkan V dan menurunkan U, sejuk sebaliknya
        run([ff, "-y", "-f", "lavfi", "-i", "color=c=gray:size=640x360:rate=30:duration=1", str(gray)], capture=True)
        uv = {}
        for name in (None, "hangat", "sejuk"):
            o = td / f"g_{name}.mp4"
            edit(gray, o, look=name)
            uv[name] = avg_uv(o)
        assert uv["hangat"][1] > uv[None][1] + 2 and uv["hangat"][0] < uv[None][0] - 2, uv
        assert uv["sejuk"][0] > uv[None][0] + 2 and uv["sejuk"][1] < uv[None][1] - 2, uv
        a_base, a_end = td / "a_base.mp4", td / "a_end.mp4"  # --akhir: awal klip identik, frame terakhir berbeda (teks tampil)
        edit(src, a_base, start=0.0, dur=4)
        edit(src, a_end, start=0.0, dur=4, akhir="Teks penutup tes")
        q0, q1 = frame_psnr(a_base, a_end, 0), frame_psnr(a_base, a_end, 115)
        assert q0 > 50 and q1 < 40, f"--akhir: awal {q0} dB (harus identik), akhir {q1} dB (harus beda)"
        try:  # hook dan akhir bertumpuk pada klip pendek
            edit(src, td / "ovl.mp4", start=0.0, dur=3, hook="Satu", akhir="Dua")
        except SystemExit:
            pass
        else:
            raise AssertionError("hook dan akhir pada klip pendek harus ditolak")
        zbase, zoom_out = td / "zbase.mp4", td / "zoom.mp4"  # zoom harus benar-benar mengubah gambar, dan mulai dari 1.0x
        edit(src, zbase, start=0.0, dur=2)
        edit(src, zoom_out, start=0.0, dur=2, zoom=(0.0, 1.5, 1.3))
        # Tepi pola uji sangat tajam, jadi geseran 2 piksel sudah menurunkan PSNR. Yang diperiksa: awal hampir sama, akhir jauh beda.
        p0, p1 = frame_psnr(zbase, zoom_out, 0), frame_psnr(zbase, zoom_out, 55)
        assert p0 > 35 and p1 < 25 and p0 > p1 + 10, f"zoom tidak berjalan seperti seharusnya: awal {p0} dB, akhir {p1} dB"
        for bad in (dict(zoom=(5.0, 6.0, 1.2)), dict(zoom=(2.0, 3.0, 1.2), ramp=(0.0, 2.0, 2.0))):  # mulai di luar klip
            try:
                edit(src, td / "zbad.mp4", start=0.0, dur=2, **bad)
            except SystemExit:
                continue
            raise AssertionError(bad)
        try:  # tidak boleh menimpa keluaran yang sudah ada
            edit(src, outs["a"], start=0.0, dur=1)
        except SystemExit:
            pass
        else:
            raise AssertionError("edit harus menolak menimpa")
        weird = td / "a:b,c'd"  # path dengan karakter yang merusak filtergraph
        weird.mkdir()
        edit(src, weird / "o.mp4", start=0.0, dur=1, hook="Hook panjang sekali untuk menguji pembungkus teks", stabilize=has_stab)
        assert media_info(weird / "o.mp4")[1] == (W, H)
        for group in (("a", "c", "fast"), ("b", "head")):  # potongan langsung: durasi = jumlah klip, dengan dan tanpa audio
            out = td / f"cut_{'_'.join(group)}.mp4"
            join([outs[g] for g in group], out, transition="potong")
            d, size, aud = media_info(out)
            want = sum(media_info(outs[g])[0] for g in group)
            assert size == (W, H) and abs(d - want) < 0.2 and aud == (group[0] != "b"), (group, d, want, aud)
        for bad in ([outs["a"], outs["b"]], [outs["a"]]):  # audio campur, klip tunggal
            try:
                join(bad, td / "bad.mp4")
            except SystemExit:
                continue
            raise AssertionError("join harus menolak")
    print("edit_pov selftest ok" + ("" if has_stab else " (vidstab tidak ada, stabilize dilewati)"))


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("src", nargs="?")
    ap.add_argument("--out"); ap.add_argument("--start", type=float); ap.add_argument("--dur", type=float)
    ap.add_argument("--stabilize", action="store_true"); ap.add_argument("--hook"); ap.add_argument("--ramp"); ap.add_argument("--look", choices=sorted(LOOKS)); ap.add_argument("--zoom"); ap.add_argument("--hook-gaya", choices=("kotak", "bersih"), default="kotak"); ap.add_argument("--angin", action="store_true"); ap.add_argument("--akhir")
    ap.add_argument("--join", nargs="+", metavar="KLIP"); ap.add_argument("--transition", default="fade")
    ap.add_argument("--xdur", type=float, default=0.5); ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if a.join:
        if not a.out:
            ap.error("--join butuh --out")
        if a.src:
            ap.error("--join tidak dipakai bersama berkas tunggal")
        if any((a.look, a.zoom, a.ramp, a.hook, a.akhir, a.angin, a.hook_gaya != "kotak", a.stabilize, a.start is not None, a.dur is not None)):
            ap.error("--join hanya menyambung klip hasil edit_pov.py. Opsi edit (--look, --zoom, --ramp, --hook, --hook-gaya, --akhir, --angin, --stabilize, --start, --dur) dipakai pada tiap klip sebelum disambung.")
        out = Path(a.out)
        if out.resolve() in {Path(c).resolve() for c in a.join}:
            sys.exit("keluaran tidak boleh menimpa sumber")
        print(join(a.join, out, a.transition, a.xdur))
        return
    if not a.src:
        ap.error("butuh berkas video")
    src = Path(a.src)
    out = Path(a.out) if a.out else src.with_name(src.stem + "_reel.mp4")
    if out.resolve() == src.resolve():
        sys.exit("keluaran tidak boleh menimpa sumber")
    print(edit(src, out, a.start, a.dur, a.stabilize, a.hook,
               parse_ramp(a.ramp) if a.ramp else None, a.look, parse_zoom(a.zoom) if a.zoom else None, a.hook_gaya, a.angin, a.akhir))


if __name__ == "__main__":
    main()
