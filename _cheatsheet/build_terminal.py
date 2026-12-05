# -*- coding: utf-8 -*-
"""Generator cheat sheet perintah terminal DPPB -> HTML -> PDF (Chrome/Edge)."""
import html
import os

from pygments import highlight
from pygments.lexers import BashLexer, PowerShellLexer
from pygments.formatters import HtmlFormatter

FMT = HtmlFormatter(noclasses=True, style="monokai", nowrap=True)
PARTS = []


def add(s):
    PARTS.append(s)


def cmd(src, caption=None, lang="bash"):
    lexer = PowerShellLexer() if lang == "ps" else BashLexer()
    body = highlight(src.strip("\n"), lexer, FMT)
    cap = f'<div class="code-cap">{html.escape(caption)}</div>' if caption else ""
    return f'<div class="code-wrap">{cap}<pre class="code">{body}</pre></div>'


def note(text, kind="info", title=None):
    t = f'<b>{title}</b><br>' if title else ""
    return f'<div class="note {kind}">{t}{text}</div>'


def table(headers, rows, cls=""):
    th = "".join(f"<th>{h}</th>" for h in headers)
    trs = "".join(
        "<tr>" + "".join(f"<td>{c}</td>" for c in row) + "</tr>" for row in rows
    )
    return f'<table class="{cls}"><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table>'


def h3(text):
    return f'<h3 class="sub">{text}</h3>'


def h4(text):
    return f'<h4 class="mini">{text}</h4>'


CSS = r"""
@page { size: A4; margin: 14mm 12mm 15mm 12mm; }
* { box-sizing: border-box; }
html, body { margin: 0; padding: 0; }
body {
  font-family: "Segoe UI", "Helvetica Neue", Arial, sans-serif;
  font-size: 10.2pt; line-height: 1.5; color: #1e293b;
  -webkit-print-color-adjust: exact; print-color-adjust: exact;
}
h1,h2,h3,h4 { margin: 0; line-height: 1.25; }
p { margin: 5px 0 8px; }
ul, ol { margin: 5px 0 9px; padding-left: 20px; }
li { margin: 2px 0; }
b, strong { color: #0f172a; }
code.inline {
  font-family: "Cascadia Code", Consolas, monospace; font-size: 8.9pt;
  background: #eef2ff; color: #3730a3; padding: 1px 5px; border-radius: 4px;
}
.cover {
  page-break-after: always; height: 267mm; border-radius: 16px;
  background: linear-gradient(145deg, #07111f 0%, #0f2a4a 55%, #0e7490 100%);
  color: #fff; padding: 30mm 20mm; position: relative; overflow: hidden;
}
.cover:before {
  content: ""; position: absolute; width: 430px; height: 430px;
  border-radius: 50%; right: -170px; top: -160px;
  background: radial-gradient(circle, rgba(34,211,238,.30), transparent 70%);
}
.cover:after {
  content: ""; position: absolute; width: 320px; height: 320px;
  border-radius: 50%; left: -140px; bottom: -130px;
  background: radial-gradient(circle, rgba(59,130,246,.28), transparent 70%);
}
.cover .kicker { font-size: 9.5pt; letter-spacing: 4px; text-transform: uppercase; color: #67e8f9; }
.cover h1 { font-size: 32pt; margin: 12px 0 4px; letter-spacing: -1px; }
.cover h1 span { color: #67e8f9; }
.cover .subtitle { font-size: 13.5pt; color: #dbeafe; margin-top: 10px; max-width: 145mm; }
.cover .line { width: 90px; height: 5px; background: #22d3ee; border-radius: 3px; margin: 24px 0; }
.cover .meta { position: absolute; bottom: 26mm; left: 20mm; right: 20mm; font-size: 9.5pt; color: #bfdbfe; }
.cover .meta b { color: #fff; }
.cover .badges { margin-top: 28px; }
.cover .badge {
  display: inline-block; border: 1px solid rgba(255,255,255,.35);
  background: rgba(255,255,255,.08); color: #e0f2fe;
  padding: 6px 12px; border-radius: 999px; font-size: 8.8pt; margin: 0 6px 6px 0;
}
.intro { page-break-after: always; }
.intro h2 { font-size: 20pt; color: #0f172a; margin-bottom: 4px; }
.intro .lead { color: #475569; margin-bottom: 12px; }
.toc-item {
  display: flex; align-items: center; gap: 12px; padding: 6px 9px;
  border-bottom: 1px dashed #cbd5e1;
}
.toc-item .num {
  width: 28px; height: 28px; border-radius: 8px; background: #0e7490;
  color: #fff; font-weight: 700; font-size: 8.8pt; display: flex;
  align-items: center; justify-content: center; flex: none;
}
.toc-item .t { font-weight: 600; color: #0f172a; }
.toc-item .d { color: #64748b; font-size: 8.9pt; }
h3.sub {
  font-size: 13.4pt; color: #0f172a; margin: 18px 0 7px;
  border-left: 5px solid #0e7490; padding-left: 9px;
  page-break-after: avoid; break-after: avoid;
}
h4.mini { font-size: 10.6pt; color: #155e75; margin: 11px 0 4px; page-break-after: avoid; break-after: avoid; }
.code-wrap {
  margin: 7px 0 11px; border-radius: 9px; overflow: hidden;
  border: 1px solid #1e293b; background: #0f172a;
}
.code-cap {
  background: #1e293b; color: #94a3b8; font-family: Consolas, monospace;
  font-size: 8pt; padding: 4px 11px; border-bottom: 1px solid #334155;
  page-break-after: avoid; break-after: avoid;
}
pre.code {
  margin: 0; padding: 10px 12px; background: #0f172a; color: #e2e8f0;
  font-family: "Cascadia Code", Consolas, "Courier New", monospace;
  font-size: 8.3pt; line-height: 1.48; white-space: pre-wrap; word-break: break-word;
  orphans: 4; widows: 4;
}
table {
  width: 100%; border-collapse: collapse; margin: 6px 0 12px;
  font-size: 9.1pt;
}
thead { display: table-header-group; }
tr { page-break-inside: avoid; break-inside: avoid; }
th {
  background: #e2e8f0; color: #0f172a; text-align: left;
  padding: 5px 7px; border: 1px solid #cbd5e1; font-size: 8.8pt;
}
td { padding: 5px 7px; border: 1px solid #cbd5e1; vertical-align: top; }
td:first-child { width: 36%; }
table.compact { font-size: 8.9pt; }
table.compact td, table.compact th { padding: 3.5px 7px; }
tr:nth-child(even) td { background: #f8fafc; }
.note {
  padding: 8px 12px; margin: 8px 0 12px; border-radius: 0 7px 7px 0;
  font-size: 9.3pt; page-break-inside: avoid;
}
.note.info { background: #eff6ff; border-left: 4px solid #2563eb; }
.note.tip { background: #f0fdf4; border-left: 4px solid #16a34a; }
.note.warn { background: #fff7ed; border-left: 4px solid #ea580c; }
.note.key { background: #f5f3ff; border-left: 4px solid #7c3aed; }
.steps { counter-reset: step; margin: 6px 0 12px; padding: 0; list-style: none; }
.steps li {
  counter-increment: step; position: relative; padding: 5px 8px 5px 38px;
  margin: 4px 0; background: #f8fafc; border: 1px solid #e2e8f0;
  border-radius: 7px; page-break-inside: avoid;
}
.steps li:before {
  content: counter(step); position: absolute; left: 8px; top: 5px;
  width: 21px; height: 21px; border-radius: 50%; background: #0e7490;
  color: #fff; font-size: 8.5pt; font-weight: 700;
  display: flex; align-items: center; justify-content: center;
}
.footer-note { margin-top: 14px; border-top: 2px solid #e2e8f0; padding-top: 8px; color: #64748b; font-size: 8.6pt; }
"""


def render():
    doc = f"""<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8">
<title>Cheat Sheet Terminal DPPB</title>
<style>{CSS}</style>
</head>
<body>
{''.join(PARTS)}
</body>
</html>"""
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "terminal.html")
    with open(out, "w", encoding="utf-8") as f:
        f.write(doc)
    print("HTML:", out)


# ============================ COVER ============================
add(r"""
<section class="cover">
  <div class="kicker">Cheat Sheet Ujian Live Coding</div>
  <h1>Terminal &amp; <span>Flutter CLI</span></h1>
  <div class="subtitle">Perintah yang benar-benar dipakai di praktikum DPPB Modul 1&ndash;11, lengkap dengan fungsi, urutan pemakaian, dan solusi error umum.</div>
  <div class="line"></div>
  <div class="badges">
    <span class="badge">Windows PowerShell</span>
    <span class="badge">Flutter</span>
    <span class="badge">Dart CLI</span>
    <span class="badge">Copy-paste siap</span>
  </div>
  <div class="meta">
    <b>Mata Kuliah:</b> Dasar Pemrograman Perangkat Bergerak (DPPB)<br>
    <b>Fokus:</b> perintah yang perlu diketik saat praktikum dan ujian<br>
    <b>Disusun dari:</b> README dan struktur proyek Modul 1&ndash;11
  </div>
</section>
""")

# ============================ INTRO / TOC ============================
add(r"""
<section class="intro">
  <h2>Isi &amp; Cara Pakai</h2>
  <div class="lead">Semua perintah dijalankan di <b>PowerShell</b> pada Windows. Ganti teks dalam tanda kurung siku dengan nama project atau file milikmu.</div>
""")
add(r"""
<div class="toc-item"><div class="num">1</div><div><div class="t">Cek lingkungan</div><div class="d">flutter doctor, devices, versi, PATH</div></div></div>
<div class="toc-item"><div class="num">2</div><div><div class="t">Membuat proyek</div><div class="d">flutter create, dart create, masuk folder</div></div></div>
<div class="toc-item"><div class="num">3</div><div><div class="t">Menjalankan Flutter</div><div class="d">flutter run, pilih device, pilih entrypoint</div></div></div>
<div class="toc-item"><div class="num">4</div><div><div class="t">Menjalankan Dart CLI</div><div class="d">dart run untuk Modul 1&ndash;4</div></div></div>
<div class="toc-item"><div class="num">5</div><div><div class="t">Dependency &amp; asset</div><div class="d">flutter pub add, pubspec, folder assets</div></div></div>
<div class="toc-item"><div class="num">6</div><div><div class="t">Build aplikasi</div><div class="d">APK, AAB, web, Windows</div></div></div>
<div class="toc-item"><div class="num">7</div><div><div class="t">Bersih-bersih &amp; error</div><div class="d">flutter clean, cache, port, lock</div></div></div>
<div class="toc-item"><div class="num">8</div><div><div class="t">Peta per modul</div><div class="d">command utama tiap modul praktikum</div></div></div>
<div class="toc-item"><div class="num">9</div><div><div class="t">Urutan live coding</div><div class="d">copy-paste dari nol sampai jalan</div></div></div>
<div class="toc-item"><div class="num">10</div><div><div class="t">Error umum &rarr; solusi</div><div class="d">pesan error yang sering muncul</div></div></div>
""")
add(r"""
<div class="note tip" style="margin-top:14px;">
  <b>Aturan aman:</b> command Flutter harus dijalankan dari <b>root project</b> (folder yang punya <code class="inline">pubspec.yaml</code>).
  Kalau terminal menampilkan <code class="inline">No pubspec.yaml file found</code>, berarti kamu berada di folder yang salah.
</div>
<div class="note info">
  <b>Konvensi:</b> <code class="inline">#</code> adalah komentar (jangan diketik). Teks <code class="inline">&lt;nama&gt;</code> adalah placeholder.
  Di PowerShell, gunakan <code class="inline">cd</code> untuk pindah folder dan <code class="inline">Get-ChildItem</code> (atau <code class="inline">dir</code>) untuk melihat isi folder.
</div>
<div class="footer-note">
  Cheat Sheet Terminal DPPB Modul 1&ndash;11 &middot; disusun dari README dan struktur proyek praktikum.
  Fokus: perintah yang perlu diketik, bukan teori. Simpan file ini di samping cheat sheet kode.
</div>
</section>
""")

# ============================ 1. CEK LINGKUNGAN ============================
add(h3("1. Cek lingkungan sebelum mulai"))
add(r"""
<p>Langkah ini memastikan Flutter, Dart, dan device benar-benar siap. Jangan langsung <code class="inline">flutter run</code> sebelum tahu device apa yang tersedia.</p>
""")
add(cmd(r"""
flutter --version
dart --version
flutter doctor
flutter doctor -v
flutter devices
flutter emulators
""", "Cek versi, kesehatan Flutter, dan device"))
add(table(["Command", "Fungsi", "Kapan dipakai"], [
    ["<code class='inline'>flutter --version</code>", "Menampilkan versi Flutter, Dart, dan channel.", "Awal praktikum; memastikan Flutter terbaca."],
    ["<code class='inline'>dart --version</code>", "Menampilkan versi Dart SDK.", "Sebelum menjalankan kode CLI Modul 1&ndash;4."],
    ["<code class='inline'>flutter doctor</code>", "Ringkasan kesehatan instalasi (Android, web, IDE).", "Saat ada error aneh atau build gagal."],
    ["<code class='inline'>flutter doctor -v</code>", "Detail lengkap plus path SDK dan JDK.", "Saat perlu mencari penyebab error."],
    ["<code class='inline'>flutter devices</code>", "Daftar device yang bisa dipakai (<i>edge</i>, <i>chrome</i>, <i>windows</i>).", "Sebelum <code class='inline'>flutter run</code>; untuk tahu ID device."],
    ["<code class='inline'>flutter emulators</code>", "Daftar emulator Android yang tersedia.", "Kalau ingin menjalankan emulator."],
    ["<code class='inline'>where flutter</code>", "Menampilkan lokasi <code class='inline'>flutter.exe</code>.", "Kalau perintah <code class='inline'>flutter</code> tidak dikenali."],
    ["<code class='inline'>where dart</code>", "Menampilkan lokasi <code class='inline'>dart.exe</code>.", "Sama, untuk memastikan PATH benar."],
]))
add(note("Kalau <code class='inline'>flutter</code> tidak dikenali, tutup lalu buka ulang terminal. Jika tetap gagal, tambahkan folder <code class='inline'>flutter\\bin</code> ke <b>Environment Variables &rarr; Path</b>, lalu buka terminal baru.", "warn", "Masalah PATH"))
add(h4("Menjalankan emulator Android"))
add(cmd(r"""
flutter emulators
flutter emulators --launch <id_emulator>
""", "Lihat lalu jalankan emulator"))
add(note("Contoh: <code class='inline'>flutter emulators --launch Pixel_7_API_34</code>. Untuk praktikum DPPB, cara paling cepat biasanya langsung <code class='inline'>flutter run -d edge</code> tanpa emulator.", "tip", "Praktis"))

# ============================ 2. MEMBUAT PROYEK ============================
add(h3("2. Membuat proyek baru"))
add(h4("2.1 Proyek Flutter"))
add(cmd(r"""
flutter create nama_project
cd nama_project
flutter pub get
""", "Buat proyek Flutter lalu masuk folder"))
add(h4("2.2 Proyek Flutter di folder yang sudah ada"))
add(cmd(r"""
flutter create --project-name dppb_ujian --org com.afza .
flutter pub get
""", "Generate proyek di folder saat ini"))
add(h4("2.3 Proyek Dart CLI (Modul 1&ndash;4)"))
add(cmd(r"""
dart create -t console latihan_dart
cd latihan_dart
dart run bin/latihan_dart.dart
""", "Buat proyek Dart console"))
add(table(["Command / bagian", "Fungsi", "Catatan"], [
    ["<code class='inline'>flutter create nama_project</code>", "Membuat folder proyek Flutter lengkap (android, web, lib, test).", "Nama folder = nama project."],
    ["<code class='inline'>--project-name</code>", "Menentukan nama package saat generate di folder yang sudah ada.", "Huruf kecil, angka, underscore."],
    ["<code class='inline'>--org com.afza</code>", "Menentukan application ID / package Android.", "Contoh: <code class='inline'>com.afza.dppb_ujian</code>."],
    ["<code class='inline'>.</code> (titik)", "Menjalankan generate di folder saat ini.", "Folder sebaiknya kosong."],
    ["<code class='inline'>dart create -t console</code>", "Membuat proyek Dart CLI dengan folder <code class='inline'>bin/</code>.", "Cocok untuk Modul 1&ndash;4."],
    ["<code class='inline'>cd nama_project</code>", "Masuk ke folder proyek.", "Wajib sebelum <code class='inline'>pub get</code> / <code class='inline'>run</code>."],
    ["<code class='inline'>flutter pub get</code>", "Mengunduh dependency dan menyiapkan package.", "Wajib setelah clone / ubah pubspec."],
]))
add(note("Nama project <b>tidak boleh</b> mengandung spasi, huruf besar, atau tanda hubung. Gunakan huruf kecil dan underscore, misalnya <code class='inline'>tes_akhir_11_707012500064</code>.", "warn", "Aturan nama"))

# ============================ 3. MENJALANKAN FLUTTER ============================
add(h3("3. Menjalankan aplikasi Flutter"))
add(cmd(r"""
flutter pub get
flutter run
flutter run -d edge
flutter run -d chrome
flutter run -d windows
""", "Jalankan di device default atau pilih device"))
add(h4("Memilih file entrypoint (satu project, banyak main)"))
add(cmd(r"""
flutter run -t lib/main.dart
flutter run -t lib/tugas_praktikum/main.dart
flutter run -t lib/tes_akhir/main.dart
flutter run -d edge -t lib/tes_akhir/main.dart
""", "Flag -t untuk memilih main.dart"))
add(table(["Command", "Fungsi", "Kapan dipakai"], [
    ["<code class='inline'>flutter run</code>", "Menjalankan aplikasi di device yang sedang aktif.", "Kalau hanya ada satu device."],
    ["<code class='inline'>flutter run -d edge</code>", "Menjalankan di Microsoft Edge (web).", "Paling cepat di laptop praktikum."],
    ["<code class='inline'>flutter run -d chrome</code>", "Menjalankan di Google Chrome.", "Alternatif kalau Edge bermasalah."],
    ["<code class='inline'>flutter run -d windows</code>", "Menjalankan sebagai aplikasi desktop Windows.", "Kalau web bermasalah."],
    ["<code class='inline'>-t lib/tes_akhir/main.dart</code>", "Menentukan file entrypoint selain <code class='inline'>lib/main.dart</code>.", "Project Modul 7 yang punya beberapa main."],
    ["<code class='inline'>--release</code>", "Mode release (lebih cepat, tanpa hot reload).", "Uji performa / build final."],
    ["<code class='inline'>--no-web-resources-cdn</code>", "Tidak mengambil resource web dari CDN.", "Saat internet lambat / offline."],
    ["<code class='inline'>--no-pub</code>", "Melewati <code class='inline'>pub get</code> otomatis.", "Kalau dependency sudah siap."],
    ["<code class='inline'>--web-port 8080</code>", "Menentukan port web.", "Kalau port default bentrok."],
]))
add(h4("Shortcut saat flutter run aktif"))
add(table(["Tombol", "Fungsi"], [
    ["<code class='inline'>r</code>", "Hot reload: memuat ulang perubahan kode tanpa kehilangan state."],
    ["<code class='inline'>R</code>", "Hot restart: restart aplikasi, state kembali ke awal."],
    ["<code class='inline'>q</code>", "Keluar dari aplikasi dan menghentikan proses."],
    ["<code class='inline'>d</code>", "Detach: aplikasi tetap jalan, terminal dilepas."],
    ["<code class='inline'>h</code>", "Menampilkan bantuan semua shortcut."],
]))
add(note("Setelah mengubah <code class='inline'>pubspec.yaml</code>, menambah asset, atau mengganti dependency: <b>hentikan</b> proses (<code class='inline'>q</code>), lalu jalankan ulang <code class='inline'>flutter run</code>. Hot reload tidak cukup untuk perubahan pubspec/asset.", "warn", "Sering keliru"))

# ============================ 4. DART CLI ============================
add(h3("4. Menjalankan kode Dart CLI (Modul 1&ndash;4)"))
add(cmd(r"""
dart run nama_file.dart
dart run bin/latihan_dart.dart
dart nama_file.dart
""", "Menjalankan file Dart langsung"))
add(cmd(r"""
dart analyze
dart format .
dart fix --apply
""", "Cek, rapikan, dan perbaiki kode Dart"))
add(table(["Command", "Fungsi", "Catatan"], [
    ["<code class='inline'>dart run nama_file.dart</code>", "Menjalankan file Dart dari folder saat ini.", "Cara utama untuk Modul 1&ndash;4."],
    ["<code class='inline'>dart run bin/latihan_dart.dart</code>", "Menjalankan entrypoint proyek hasil <code class='inline'>dart create</code>.", "Sesuaikan nama file."],
    ["<code class='inline'>dart nama_file.dart</code>", "Cara lama menjalankan file Dart.", "Masih bisa, tapi <code class='inline'>dart run</code> lebih dianjurkan."],
    ["<code class='inline'>dart analyze</code>", "Menganalisis error dan warning.", "Sebelum mengumpulkan tugas."],
    ["<code class='inline'>dart format .</code>", "Merapikan format seluruh file Dart di folder.", "Titik berarti folder saat ini."],
    ["<code class='inline'>dart fix --apply</code>", "Memperbaiki otomatis masalah yang bisa diperbaiki.", "Setelah <code class='inline'>dart analyze</code>."],
]))
add(note("Kalau file Dart mengimpor <code class='inline'>package:flutter/material.dart</code>, jalankan dengan <code class='inline'>flutter run</code>, bukan <code class='inline'>dart run</code>. <code class='inline'>dart run</code> hanya untuk kode Dart murni tanpa UI Flutter.", "key", "Batas Dart vs Flutter"))

# ============================ 5. DEPENDENCY & ASSET ============================
add(h3("5. Dependency dan asset"))
add(h4("5.1 Menambah / menghapus package"))
add(cmd(r"""
flutter pub add audioplayers video_player
flutter pub add audioplayers:^6.1.0 video_player:^2.9.2
flutter pub remove audioplayers
flutter pub get
flutter pub upgrade
flutter pub outdated
""", "Kelola dependency lewat terminal"))
add(table(["Command", "Fungsi", "Kapan dipakai"], [
    ["<code class='inline'>flutter pub add nama_package</code>", "Menambah dependency versi terbaru yang kompatibel.", "Modul 11: audio/video."],
    ["<code class='inline'>flutter pub add nama:^versi</code>", "Menambah dependency dengan versi tertentu.", "Kalau butuh versi yang sama dengan modul."],
    ["<code class='inline'>flutter pub remove nama</code>", "Menghapus dependency dari pubspec.", "Saat package tidak dipakai."],
    ["<code class='inline'>flutter pub get</code>", "Mengunduh semua dependency di pubspec.", "Setelah clone / edit pubspec."],
    ["<code class='inline'>flutter pub upgrade</code>", "Memperbarui dependency ke versi yang diizinkan.", "Kalau ada bug package."],
    ["<code class='inline'>flutter pub outdated</code>", "Melihat dependency yang sudah usang.", "Cek versi, bukan wajib dipakai."],
]))
add(h4("5.2 Mendaftarkan folder asset"))
add(cmd(r"""
flutter:
  uses-material-design: true
  assets:
    - assets/images/
    - assets/audio/
    - assets/video/
""", "Potongan pubspec.yaml"))
add(table(["Lokasi file", "Cara akses di kode"], [
    ["<code class='inline'>assets/images/terminal.png</code>", "<code class='inline'>Image.asset('assets/images/terminal.png')</code>"],
    ["<code class='inline'>assets/audio/indonesia_raya.mp3</code>", "<code class='inline'>AssetSource('audio/indonesia_raya.mp3')</code> (audioplayers otomatis menambah <code class='inline'>assets/</code>)"],
    ["<code class='inline'>assets/video/panduan.mp4</code>", "<code class='inline'>VideoPlayerController.asset('assets/video/panduan.mp4')</code>"],
]))
add(note("Setelah menambah asset: jalankan <code class='inline'>flutter pub get</code>, lalu <b>restart</b> aplikasi. Kalau muncul <code class='inline'>Unable to load asset</code>, cek tiga hal: nama folder di pubspec, lokasi file, dan indentasi YAML (harus 2 spasi di bawah <code class='inline'>flutter:</code>).", "warn", "Asset tidak terbaca"))

# ============================ 6. BUILD ============================
add(h3("6. Build aplikasi"))
add(cmd(r"""
flutter build apk --release
flutter build apk --split-per-abi
flutter build appbundle
flutter build web
flutter build windows
""", "Build ke berbagai target"))
add(table(["Command", "Hasil", "Lokasi output"], [
    ["<code class='inline'>flutter build apk --release</code>", "APK release untuk Android.", "<code class='inline'>build\\app\\outputs\\flutter-apk\\app-release.apk</code>"],
    ["<code class='inline'>flutter build apk --split-per-abi</code>", "APK terpisah per arsitektur (lebih kecil).", "<code class='inline'>build\\app\\outputs\\flutter-apk\\</code>"],
    ["<code class='inline'>flutter build appbundle</code>", "AAB untuk Google Play.", "<code class='inline'>build\\app\\outputs\\bundle\\release\\app-release.aab</code>"],
    ["<code class='inline'>flutter build web</code>", "Folder web siap deploy.", "<code class='inline'>build\\web\\</code>"],
    ["<code class='inline'>flutter build windows</code>", "Aplikasi desktop Windows.", "<code class='inline'>build\\windows\\x64\\runner\\Release\\</code>"],
]))
add(note("Build APK membutuhkan Android SDK dan JDK yang sehat. Cek dengan <code class='inline'>flutter doctor -v</code>. Build pertama bisa lama karena Gradle mengunduh komponen.", "info", "Build pertama"))

# ============================ 7. BERSIH-BERSIH & TROUBLESHOOTING ============================
add(h3("7. Bersih-bersih dan troubleshooting"))
add(cmd(r"""
flutter clean
flutter pub get
flutter pub cache repair
flutter analyze
flutter test
""", "Reset build dan cek kualitas kode"))
add(cmd(r"""
Remove-Item -Recurse -Force .dart_tool, build
Remove-Item -Force pubspec.lock
Get-Process dart,flutter -ErrorAction SilentlyContinue | Stop-Process -Force
""", "PowerShell: hapus cache lokal dan proses nyangkut", lang="ps"))
add(cmd(r"""
netstat -ano | findstr :8080
taskkill /PID 1234 /F
flutter run -d edge --web-port 8081
""", "PowerShell: cek port bentrok lalu ganti port", lang="ps"))
add(table(["Command", "Fungsi", "Catatan"], [
    ["<code class='inline'>flutter clean</code>", "Menghapus folder <code class='inline'>build</code> dan <code class='inline'>.dart_tool</code>.", "Tidak menghapus kode sumber."],
    ["<code class='inline'>flutter pub get</code>", "Menyiapkan ulang dependency setelah clean.", "Selalu jalankan setelah clean."],
    ["<code class='inline'>flutter pub cache repair</code>", "Memperbaiki cache package yang rusak.", "Kalau pub get gagal terus."],
    ["<code class='inline'>flutter analyze</code>", "Cek error/warning seluruh proyek Flutter.", "Sebelum mengumpulkan."],
    ["<code class='inline'>flutter test</code>", "Menjalankan semua test.", "Pastikan widget test lulus."],
    ["<code class='inline'>flutter test test/widget_test.dart</code>", "Menjalankan satu file test.", "Kalau ingin fokus satu test."],
    ["<code class='inline'>Remove-Item -Recurse -Force .dart_tool, build</code>", "Menghapus cache secara manual (PowerShell).", "Hati-hati: hanya folder cache."],
    ["<code class='inline'>Remove-Item -Force pubspec.lock</code>", "Menghapus lockfile agar dependency di-resolve ulang.", "Cadangan: commit/git dulu."],
    ["<code class='inline'>Stop-Process -Force</code>", "Menghentikan proses Dart/Flutter yang nyangkut.", "Tutup IDE dulu agar tidak bentrok."],
    ["<code class='inline'>netstat -ano | findstr :8080</code>", "Mencari PID yang memakai port 8080.", "Untuk error address already in use."],
    ["<code class='inline'>taskkill /PID 1234 /F</code>", "Menghentikan proses dengan PID tertentu.", "Ganti 1234 dengan PID hasil netstat."],
    ["<code class='inline'>flutter run -d edge --web-port 8081</code>", "Menjalankan web di port lain.", "Solusi cepat port bentrok."],
]))
add(note("Untuk error <b>Waiting for another flutter command to release the startup lock</b>: tutup semua terminal/IDE yang menjalankan Flutter, lalu hapus file <code class='inline'>bin\\cache\\lockfile</code> di folder instalasi Flutter (lokasinya bisa dilihat dari <code class='inline'>where flutter</code>).", "warn", "Startup lock"))

# ============================ 8. PETA PER MODUL ============================
add(h3("8. Peta command per modul"))
add(table(["Modul", "Jenis aplikasi", "Command utama"], [
    ["1 &ndash; 4", "Dart CLI (tanpa UI)", "<code class='inline'>dart run nama_file.dart</code>"],
    ["6", "Flutter dasar", "<code class='inline'>flutter pub get</code> &rarr; <code class='inline'>flutter run -d edge</code>"],
    ["7", "Layout + asset gambar", "<code class='inline'>flutter pub get</code> &rarr; <code class='inline'>flutter run -d edge</code> (atau <code class='inline'>-t lib/tes_akhir/main.dart</code>)"],
    ["8", "List, grid, model", "<code class='inline'>flutter pub get</code> &rarr; <code class='inline'>flutter run -d edge</code>"],
    ["9", "Navigasi &amp; event", "<code class='inline'>flutter pub get</code> &rarr; <code class='inline'>flutter run -d edge</code>"],
    ["10", "Dialog, date picker, SnackBar", "<code class='inline'>flutter pub get</code> &rarr; <code class='inline'>flutter run -d edge</code>"],
    ["11", "Audio &amp; video", "<code class='inline'>flutter pub add audioplayers video_player</code> &rarr; <code class='inline'>flutter pub get</code> &rarr; <code class='inline'>flutter run -d edge</code>"],
]))
add(note("Modul 5 tidak ada di folder praktikum, jadi tidak ada command khusus untuk modul tersebut. Semua modul 6&ndash;11 memakai pola yang sama: <b>pub get &rarr; run</b>; yang berbeda hanya dependency dan entrypoint.", "info", "Pola umum"))

# ============================ 9. URUTAN LIVE CODING ============================
add(h3("9. Urutan live coding dari nol"))
add(h4("A. Dart CLI (Modul 1&ndash;4)"))
add(cmd(r"""
dart create -t console latihan_dppb
cd latihan_dppb
dart run bin/latihan_dppb.dart
""", "Buat, masuk, jalankan"))
add(h4("B. Flutter biasa (Modul 6&ndash;10)"))
add(cmd(r"""
flutter create ujian_dppb
cd ujian_dppb
flutter pub get
flutter run -d edge
""", "Buat, masuk, ambil dependency, jalankan"))
add(h4("C. Flutter + audio/video (Modul 11)"))
add(cmd(r"""
flutter create ujian_transjakarta
cd ujian_transjakarta
flutter pub add audioplayers video_player
flutter pub get
flutter run -d edge
""", "Tambah dependency lalu jalankan"))
add(h4("D. Setelah mengubah kode saat aplikasi berjalan"))
add(table(["Perubahan", "Aksi"], [
    ["Mengubah tampilan / logika di <code class='inline'>lib/</code>", "Tekan <code class='inline'>r</code> (hot reload)."],
    ["Mengubah <code class='inline'>initState</code>, state awal, atau struktur widget", "Tekan <code class='inline'>R</code> (hot restart)."],
    ["Mengubah <code class='inline'>pubspec.yaml</code> atau menambah asset", "Tekan <code class='inline'>q</code>, lalu <code class='inline'>flutter pub get</code> dan <code class='inline'>flutter run</code> lagi."],
    ["Menambah package baru", "<code class='inline'>flutter pub add ...</code>, lalu restart aplikasi."],
]))
add(note("Saat live coding, biasakan urutan: <b>tulis kode &rarr; simpan &rarr; r &rarr; cek error di terminal &rarr; perbaiki</b>. Jangan menunggu sampai semua fitur selesai baru dijalankan.", "tip", "Kebiasaan aman"))

# ============================ 10. ERROR UMUM ============================
add(h3("10. Error umum dan solusinya"))
add(table(["Pesan error", "Penyebab", "Solusi"], [
    ["<code class='inline'>'flutter' is not recognized</code>", "Folder <code class='inline'>flutter\\bin</code> belum ada di PATH.", "Tambah ke PATH, buka terminal baru, cek <code class='inline'>where flutter</code>."],
    ["<code class='inline'>No pubspec.yaml file found</code>", "Menjalankan command di folder yang salah.", "<code class='inline'>cd</code> ke root project yang punya <code class='inline'>pubspec.yaml</code>."],
    ["<code class='inline'>No devices found</code>", "Tidak ada device aktif / web belum aktif.", "<code class='inline'>flutter devices</code>, <code class='inline'>flutter config --enable-web</code>, lalu <code class='inline'>flutter run -d edge</code>."],
    ["<code class='inline'>Target file ... not found</code>", "Path <code class='inline'>-t</code> salah atau tidak dari root project.", "Cek path relatif, jalankan dari root project."],
    ["<code class='inline'>Because ... requires SDK version ...</code>", "Versi Flutter/Dart lebih rendah dari syarat package.", "<code class='inline'>flutter upgrade</code> atau turunkan constraint di pubspec."],
    ["<code class='inline'>Unable to load asset</code>", "Asset belum didaftarkan / path salah.", "Cek pubspec, <code class='inline'>flutter pub get</code>, restart aplikasi."],
    ["<code class='inline'>MissingPluginException</code>", "Plugin belum terpasang di build yang berjalan.", "<code class='inline'>flutter clean</code>, <code class='inline'>flutter pub get</code>, jalankan ulang."],
    ["<code class='inline'>Waiting for another flutter command...</code>", "Ada proses Flutter lain yang masih memegang lock.", "Tutup terminal/IDE lain, hapus <code class='inline'>bin\\cache\\lockfile</code>."],
    ["<code class='inline'>Address already in use</code>", "Port web dipakai proses lain.", "<code class='inline'>flutter run -d edge --web-port 8081</code> atau kill PID."],
    ["<code class='inline'>Gradle build failed</code>", "JDK/Android SDK bermasalah atau cache rusak.", "<code class='inline'>flutter doctor -v</code>, <code class='inline'>flutter clean</code>, cek JDK."],
    ["<code class='inline'>RenderFlex overflowed</code>", "Layout tidak muat (bukan error terminal).", "Bungkus dengan <code class='inline'>Expanded</code>/<code class='inline'>Flexible</code>/<code class='inline'>SingleChildScrollView</code>."],
]))
add(note("Urutan penyelamatan saat error misterius: <b>flutter clean &rarr; flutter pub get &rarr; flutter run</b>. Kalau masih gagal, baca pesan error paling atas (bukan yang paling bawah), lalu <code class='inline'>flutter doctor -v</code>.", "key", "Jurus pamungkas"))

# ============================ 11. QUICK REFERENCE ============================
add(h3("11. Quick reference semua command"))
add(table(["Kebutuhan", "Command"], [
    ["Cek versi", "<code class='inline'>flutter --version</code>"],
    ["Cek kesehatan", "<code class='inline'>flutter doctor -v</code>"],
    ["Lihat device", "<code class='inline'>flutter devices</code>"],
    ["Buat proyek Flutter", "<code class='inline'>flutter create nama_project</code>"],
    ["Buat proyek Dart", "<code class='inline'>dart create -t console nama</code>"],
    ["Masuk folder", "<code class='inline'>cd nama_project</code>"],
    ["Ambil dependency", "<code class='inline'>flutter pub get</code>"],
    ["Tambah package", "<code class='inline'>flutter pub add nama_package</code>"],
    ["Jalankan Flutter", "<code class='inline'>flutter run -d edge</code>"],
    ["Pilih entrypoint", "<code class='inline'>flutter run -t lib/tes_akhir/main.dart</code>"],
    ["Jalankan Dart", "<code class='inline'>dart run nama_file.dart</code>"],
    ["Rapikan format", "<code class='inline'>dart format .</code>"],
    ["Cek error", "<code class='inline'>flutter analyze</code>"],
    ["Jalankan test", "<code class='inline'>flutter test</code>"],
    ["Bersihkan build", "<code class='inline'>flutter clean</code>"],
    ["Build APK", "<code class='inline'>flutter build apk --release</code>"],
    ["Build web", "<code class='inline'>flutter build web</code>"],
], "compact"))
render()
