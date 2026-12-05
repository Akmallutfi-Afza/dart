# -*- coding: utf-8 -*-
"""Generator cheat sheet DPPB Modul 1-11 -> HTML -> PDF (Chrome/Edge)."""
import html
import os

from pygments import highlight
from pygments.lexers import DartLexer
from pygments.formatters import HtmlFormatter

FMT = HtmlFormatter(noclasses=True, style="monokai", nowrap=True)
PARTS = []


def add(s):
    PARTS.append(s)


def code(src, caption=None):
    body = highlight(src.strip("\n"), DartLexer(), FMT)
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
@page { size: A4; margin: 13mm 12mm 14mm 12mm; }
* { box-sizing: border-box; }
html, body { margin: 0; padding: 0; }
body {
  font-family: "Segoe UI", "Helvetica Neue", Arial, sans-serif;
  font-size: 10.1pt; line-height: 1.52; color: #1e293b;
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
  background: linear-gradient(145deg, #0b1220 0%, #12224a 55%, #1d4ed8 100%);
  color: #fff; padding: 28mm 20mm; position: relative; overflow: hidden;
}
.cover:before {
  content: ""; position: absolute; width: 420px; height: 420px;
  border-radius: 50%; right: -160px; top: -150px;
  background: radial-gradient(circle, rgba(96,165,250,.35), transparent 70%);
}
.cover:after {
  content: ""; position: absolute; width: 300px; height: 300px;
  border-radius: 50%; left: -130px; bottom: -120px;
  background: radial-gradient(circle, rgba(34,211,238,.22), transparent 70%);
}
.cover .kicker { font-size: 10pt; letter-spacing: 4px; text-transform: uppercase; color: #93c5fd; }
.cover h1 { font-size: 34pt; margin: 10px 0 4px; letter-spacing: -1px; }
.cover h1 span { color: #67e8f9; }
.cover .subtitle { font-size: 14pt; color: #dbeafe; margin-top: 8px; }
.cover .line { width: 90px; height: 5px; background: #22d3ee; border-radius: 3px; margin: 22px 0; }
.cover .meta { position: absolute; bottom: 26mm; left: 20mm; right: 20mm; font-size: 9.5pt; color: #bfdbfe; }
.cover .meta b { color: #fff; }
.cover .badges { margin-top: 26px; }
.cover .badge {
  display: inline-block; border: 1px solid rgba(255,255,255,.35);
  background: rgba(255,255,255,.08); color: #e0f2fe;
  padding: 6px 12px; border-radius: 999px; font-size: 8.8pt; margin: 0 6px 6px 0;
}
.toc { page-break-after: always; }
.toc h2 { font-size: 20pt; color: #0f172a; margin-bottom: 4px; }
.toc .lead { color: #64748b; margin-bottom: 16px; }
.toc-item {
  display: flex; align-items: center; gap: 12px; padding: 7px 10px;
  border-bottom: 1px dashed #cbd5e1;
}
.toc-item .num {
  width: 30px; height: 30px; border-radius: 8px; background: #1d4ed8;
  color: #fff; font-weight: 700; font-size: 9pt; display: flex;
  align-items: center; justify-content: center; flex: none;
}
.toc-item .t { font-weight: 600; color: #0f172a; }
.toc-item .d { color: #64748b; font-size: 9pt; }
.toc-item .p { margin-left: auto; color: #94a3b8; font-size: 8.5pt; }
.module { page-break-before: always; }
.module-head {
  background: linear-gradient(135deg, #0f172a 0%, #1e3a8a 70%, #1d4ed8 100%);
  color: #fff; border-radius: 12px; padding: 14px 18px; margin-bottom: 14px;
}
.module-head .kicker { font-size: 8.5pt; letter-spacing: 3px; text-transform: uppercase; color: #93c5fd; }
.module-head h2 { font-size: 21pt; margin: 3px 0 2px; }
.module-head .desc { font-size: 10pt; color: #dbeafe; }
.module-head .tags { margin-top: 8px; }
.module-head .tag {
  display: inline-block; background: rgba(255,255,255,.13); border: 1px solid rgba(255,255,255,.22);
  padding: 3px 9px; border-radius: 999px; font-size: 8pt; margin: 0 5px 4px 0;
}
h3.sub {
  font-size: 13.2pt; color: #0f172a; margin: 16px 0 7px;
  border-left: 5px solid #1d4ed8; padding-left: 9px;
  page-break-after: avoid; break-after: avoid;
}
h4.mini { font-size: 10.6pt; color: #1e3a8a; margin: 11px 0 4px; page-break-after: avoid; break-after: avoid; }
.code-wrap {
  margin: 7px 0 12px; border-radius: 9px; overflow: hidden;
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
  font-size: 8.15pt; line-height: 1.45; white-space: pre-wrap; word-break: break-word;
  orphans: 5; widows: 5;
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
  width: 21px; height: 21px; border-radius: 50%; background: #1d4ed8;
  color: #fff; font-size: 8.5pt; font-weight: 700;
  display: flex; align-items: center; justify-content: center;
}
.two-col { display: flex; gap: 12px; }
.two-col > div { flex: 1; }
.kv { display: flex; gap: 8px; margin: 4px 0; }
.kv .k {
  flex: none; min-width: 120px; font-family: Consolas, monospace;
  font-size: 8.8pt; color: #3730a3; background: #eef2ff;
  padding: 2px 7px; border-radius: 4px;
}
.kv .v { flex: 1; font-size: 9.3pt; }
.small { font-size: 9pt; color: #475569; }
.center { text-align: center; }
.page-end { page-break-after: always; }
.footer-note { margin-top: 14px; border-top: 2px solid #e2e8f0; padding-top: 8px; color: #64748b; font-size: 8.6pt; }
"""


def render():
    doc = f"""<!DOCTYPE html>
<html lang="id"><head><meta charset="utf-8">
<title>Cheat Sheet DPPB Modul 1-11</title>
<style>{CSS}</style></head>
<body>
{''.join(PARTS)}
</body></html>"""
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cheatsheet.html")
    with open(out, "w", encoding="utf-8") as f:
        f.write(doc)
    print("HTML:", out)


add(r"""
<section class="cover">
  <div class="kicker">Cheat Sheet Ujian Live Coding</div>
  <h1>DPPB <span>Modul 1&ndash;11</span></h1>
  <div class="subtitle">Dart Dasar &rarr; OOP &rarr; Flutter &rarr; Navigasi &rarr; Dialog &rarr; Media</div>
  <div class="line"></div>
  <p style="font-size:12pt;color:#dbeafe;max-width:150mm;">
    Ringkasan lengkap setiap kode praktikum dan tes akhir: urutan pembuatan,
    fungsi tiap bagian, konsep kunci, serta pola yang wajib dihafal saat live coding.
  </p>
  <div class="badges">
    <span class="badge">11 Modul</span>
    <span class="badge">50+ File Dart</span>
    <span class="badge">Dart &amp; Flutter</span>
    <span class="badge">Siap Cetak A4</span>
  </div>
  <div class="meta">
    <b>Mata Kuliah:</b> Dasar Pemrograman Perangkat Bergerak (DPPB)<br>
    <b>Disusun dari:</b> seluruh file <i>.dart</i> pada folder Modul 1&ndash;11<br>
    <b>Fokus:</b> memahami urutan kode, bukan sekadar menyalin
  </div>
</section>
""")

add(r"""
<section class="toc">
  <h2>Daftar Isi</h2>
  <div class="lead">Urutan belajar disusun dari fondasi Dart sampai Flutter lanjutan. Setiap modul punya bagian <b>Urutan Pembuatan</b>, <b>Kode + Penjelasan</b>, dan <b>Pola Wajib Hafal</b>.</div>
""")

toc = [
    ("00", "Fondasi Wajib", "Sintaks Dart, null safety, collection, class, kerangka Flutter"),
    ("01", "Dart Dasar & Koleksi", "List, Set, Map, Queue, fungsi, exception"),
    ("02", "Queue, Null Safety & Error", "Bedah kode TA baris per baris"),
    ("03", "OOP Dasar", "Class, object, field, constructor, method, list of object"),
    ("04", "OOP Lanjutan", "Encapsulation, inheritance, polymorphism, composition, late"),
    ("06", "Flutter Dasar", "StatelessWidget, StatefulWidget, setState, ternary"),
    ("07", "Layout & Styling", "Container, Row/Column, Expanded, Stack, Positioned"),
    ("08", "List, Grid & Model", "ListView.builder, GridView.builder, ListTile, mock data"),
    ("09", "Navigasi & Event", "push/pop, kirim & balik data, BottomNavigationBar"),
    ("10", "Dialog, Date Picker & SnackBar", "Bottom sheet, dialog, date picker, feedback"),
    ("11", "Audio & Video", "audioplayers, video_player, lifecycle, dispose"),
    ("A", "Lampiran Live Coding", "Urutan universal, error umum, checklist, snippet cepat"),
]
for num, title, desc in toc:
    add(f'<div class="toc-item"><div class="num">{num}</div><div><div class="t">{title}</div><div class="d">{desc}</div></div></div>')

add(r"""
<div class="note tip" style="margin-top:18px;">
  <b>Cara pakai:</b> saat ujian, baca judul modul &rarr; lihat <i>Urutan Pembuatan</i> &rarr; tulis kerangka dulu &rarr; baru isi detail.
  Jangan menghafal seluruh baris; hafalkan <b>pola</b> dan <b>nama widget/method</b>-nya.
</div>
<div class="note info" style="margin-top:10px;">
  <b>Catatan Modul 5:</b> folder praktikum tidak memiliki Modul 5 (kemungkinan dipakai untuk UTS), jadi tidak ada file kode yang bisa dirangkum. Urutan modul di dokumen ini mengikuti folder yang tersedia.
</div>
</section>
""")

# ============================ FONDASI ============================
add(r"""
<section class="module">
<div class="module-head">
  <div class="kicker">Bagian 00</div>
  <h2>Fondasi Wajib</h2>
  <div class="desc">Semua modul berdiri di atas bagian ini. Kuasai dulu, sisanya cuma variasi.</div>
  <div class="tags"><span class="tag">Sintaks Dart</span><span class="tag">Null Safety</span><span class="tag">Collection</span><span class="tag">Class</span><span class="tag">Kerangka Flutter</span></div>
</div>
""")

add(h3("0.1 Kerangka program Dart"))
add(code(r"""
void main() {
  // titik awal eksekusi program Dart
  print('Hello DPPB');
}
""", "main.dart paling dasar"))
add(table(["Bagian", "Fungsi"], [
    ["<code class='inline'>void main()</code>", "Titik masuk program. Semua kode yang dijalankan harus dipanggil dari sini."],
    ["<code class='inline'>print()</code>", "Menampilkan teks ke konsol. Dipakai untuk membuktikan output."],
    ["<code class='inline'>;</code>", "Akhir statement. Lupa titik koma = error paling sering."],
    ["<code class='inline'>//</code> dan <code class='inline'>/* */</code>", "Komentar, tidak dijalankan."],
]))

add(h3("0.2 Variabel dan tipe data"))
add(code(r"""
var nama = 'Budi';          // tipe ditentukan otomatis
String kota = 'Bandung';    // tipe eksplisit
int umur = 20;
double ipk = 3.75;
bool aktif = true;
final nim = '707012500064'; // tidak bisa diubah setelah diisi
const phi = 3.14;           // konstanta compile-time

print('$nama dari $kota, umur $umur, IPK $ipk');
""", "Deklarasi variabel"))
add(table(["Tipe", "Contoh", "Kegunaan"], [
    ["<code class='inline'>String</code>", "<code class='inline'>'Bandung'</code>", "Teks"],
    ["<code class='inline'>int</code>", "<code class='inline'>20</code>", "Bilangan bulat"],
    ["<code class='inline'>double</code>", "<code class='inline'>3.75</code>", "Bilangan desimal"],
    ["<code class='inline'>bool</code>", "<code class='inline'>true / false</code>", "Kondisi / status"],
    ["<code class='inline'>List</code>", "<code class='inline'>[1, 2, 3]</code>", "Daftar berurutan, boleh duplikat"],
    ["<code class='inline'>Set</code>", "<code class='inline'>{1, 2, 3}</code>", "Kumpulan unik, tidak berurutan"],
    ["<code class='inline'>Map</code>", "<code class='inline'>{'k': 'v'}</code>", "Pasangan key-value"],
    ["<code class='inline'>Queue</code>", "<code class='inline'>Queue&lt;String&gt;()</code>", "Antrean FIFO (butuh dart:collection)"],
]))

add(h3("0.3 Null safety: ?, ??, !, late"))
add(code(r"""
String? nama;                 // boleh null
String tampil = nama ?? 'Anonim';  // null-coalescing: pakai kanan jika kiri null
// String paksa = nama!;      // ! = paksa tidak null (hati-hati crash)

late String data;             // diinisialisasi belakangan, sebelum dipakai
data = 'siap';
print(tampil);
""", "Null safety"))
add(note("Gunakan <code class='inline'>?</code> hanya jika data memang boleh kosong. Gunakan <code class='inline'>??</code> untuk nilai cadangan. Hindari <code class='inline'>!</code> kecuali benar-benar yakin tidak null.", "warn", "Aturan aman"))

add(h3("0.4 Percabangan dan perulangan"))
add(code(r"""
int nilai = 85;

if (nilai >= 80) {
  print('A');
} else if (nilai >= 70) {
  print('B');
} else {
  print('C');
}

for (int i = 1; i <= 3; i++) {
  print('Angka $i');
}

for (String nama in ['Andi', 'Budi']) {
  print(nama);
}

int i = 0;
while (i < 3) {
  print(i);
  i++;
}
""", "if / else / for / while"))
add(code(r"""
String status = nilai >= 80 ? 'Lulus' : 'Remedial';
print(status);
""", "Ternary: if-else ringkas dalam satu baris"))

add(h3("0.5 Fungsi"))
add(code(r"""
// fungsi dengan return
double hitungDiskon(int total) {
  if (total >= 100000) return total * 0.1;
  return 0.0;
}

// arrow function (satu ekspresi)
int kuadrat(int x) => x * x;

// parameter bernama + required
void daftar({required String nama, int umur = 0}) {
  print('$nama, $umur');
}

void main() {
  print(hitungDiskon(150000));
  print(kuadrat(5));
  daftar(nama: 'Budi', umur: 20);
}
""", "Bentuk fungsi Dart"))

add(h3("0.6 Collection: List, Set, Map"))
add(code(r"""
// List: urutan penting, boleh duplikat
List<String> pendaftar = ['Andi', 'Budi', 'Andi'];
pendaftar.add('Citra');
print(pendaftar.length);        // 4
print(pendaftar[0]);            // Andi

// Set: otomatis unik
Set<String> unik = pendaftar.toSet();
print(unik.length);             // 3

// Map: key -> value
Map<String, String> gedung = {'TULT': 'Telkom Landmark Tower'};
gedung['GKU'] = 'Gedung Kuliah Umum';  // tambah
gedung['TULT'] = 'Telkom University Landmark Tower'; // ubah
gedung.remove('GKU');           // hapus
print(gedung['TULT']);
""", "Tiga collection utama"))

add(h3("0.7 Class: cetak biru object"))
add(code(r"""
class Mahasiswa {
  String nama;
  int umur;
  String status = 'Aktif';

  // constructor bernama + required
  Mahasiswa({required this.nama, required this.umur});

  void tampil() {
    print('$nama ($umur) - $status');
  }
}

void main() {
  var mhs = Mahasiswa(nama: 'Budi', umur: 20);
  mhs.tampil();
}
""", "Class + constructor + method"))
add(table(["Istilah", "Arti", "Contoh"], [
    ["Class", "Cetak biru / blueprint", "<code class='inline'>class Mahasiswa {}</code>"],
    ["Object", "Hasil nyata dari class", "<code class='inline'>Mahasiswa(...)</code>"],
    ["Field / atribut", "Data milik object", "<code class='inline'>String nama;</code>"],
    ["Method", "Perilaku / fungsi milik object", "<code class='inline'>void tampil() {}</code>"],
    ["Constructor", "Cara membuat object", "<code class='inline'>Mahasiswa({required this.nama})</code>"],
    ["Getter / Setter", "Akses terkontrol ke field private", "<code class='inline'>int get umur =&gt; _umur;</code>"],
    ["extends", "Mewarisi class lain", "<code class='inline'>class Dokter extends Pegawai {}</code>"],
    ["@override", "Menimpa method induk", "<code class='inline'>@override void bekerja() {}</code>"],
]))

add(h3("0.8 Async / await (dipakai di navigasi & dialog)"))
add(code(r"""
Future<void> ambilData() async {
  print('Mulai');
  await Future.delayed(Duration(seconds: 1));
  print('Selesai setelah menunggu');
}
""", "Pola async sederhana"))
add(note("<code class='inline'>await</code> hanya boleh dipakai di dalam fungsi <code class='inline'>async</code>. Di Flutter, <code class='inline'>await Navigator.push(...)</code> dan <code class='inline'>await showDialog(...)</code> adalah pola paling sering keluar saat live coding.", "info", "Ingat"))

add(h3("0.9 Kerangka aplikasi Flutter"))
add(code(r"""
import 'package:flutter/material.dart';

void main() {
  runApp(const MyApp());
}

class MyApp extends StatelessWidget {
  const MyApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      title: 'Aplikasi Saya',
      theme: ThemeData(
        useMaterial3: true,
        colorScheme: ColorScheme.fromSeed(seedColor: Colors.indigo),
      ),
      home: const HalamanUtama(),
    );
  }
}

class HalamanUtama extends StatelessWidget {
  const HalamanUtama({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Beranda')),
      body: const Center(child: Text('Halo Flutter')),
    );
  }
}
""", "Kerangka wajib setiap aplikasi Flutter"))
add(table(["Lapisan", "Widget", "Fungsi"], [
    ["Aplikasi", "<code class='inline'>MaterialApp</code>", "Tema, rute, halaman awal"],
    ["Halaman", "<code class='inline'>Scaffold</code>", "Kerangka layar: AppBar, body, bottomNavigationBar"],
    ["Atas", "<code class='inline'>AppBar</code>", "Judul dan tombol atas"],
    ["Isi", "<code class='inline'>body</code>", "Widget utama halaman"],
    ["Tata letak", "<code class='inline'>Column / Row / Stack</code>", "Menyusun widget vertikal / horizontal / bertumpuk"],
    ["Dasar", "<code class='inline'>Container / Text / Icon / Image</code>", "Elemen visual"],
    ["Interaksi", "<code class='inline'>ElevatedButton / InkWell / GestureDetector</code>", "Merespons sentuhan"],
    ["State", "<code class='inline'>setState()</code>", "Memperbarui tampilan saat data berubah"],
]))
add(note("<b>Alur pikir live coding Flutter:</b> tentukan dulu <i>halaman</i> &rarr; tentukan <i>data/state</i> &rarr; susun <i>widget tree</i> &rarr; pasang <i>event</i> &rarr; baru styling. Jangan mulai dari warna.", "tip", "Strategi"))

# ============================ MODUL 1 ============================
add(r"""
</section>
<section class="module">
<div class="module-head">
  <div class="kicker">Modul 01</div>
  <h2>Dart Dasar &amp; Koleksi</h2>
  <div class="desc">Fungsi, List, Set, Map, Queue, null safety, dan exception. Semua program masih berbasis CLI.</div>
  <div class="tags"><span class="tag">function</span><span class="tag">List</span><span class="tag">Set</span><span class="tag">Map</span><span class="tag">Queue</span><span class="tag">try-catch</span></div>
</div>
""")

add(h3("Urutan pembuatan Modul 1"))
add(r"""
<ol class="steps">
<li>Buat file baru, tulis <code class="inline">void main() { }</code>.</li>
<li>Tentukan data yang dibutuhkan: satu nilai, banyak nilai, atau pasangan key-value.</li>
<li>Pilih collection: <b>List</b> (urutan/duplikat), <b>Set</b> (unik), <b>Map</b> (key-value), <b>Queue</b> (antrean FIFO).</li>
<li>Jika ada perhitungan, pisahkan ke fungsi dengan return type yang jelas.</li>
<li>Jika input bisa salah, bungkus dengan <code class="inline">try-catch</code>.</li>
<li>Cetak hasil dengan <code class="inline">print()</code> dan string interpolation <code class="inline">$variabel</code>.</li>
</ol>
""")

add(h3("1.1 kalkulatorDiskon.dart &mdash; fungsi + if-else"))
add(code(r"""
double hitungDiskon(int totalBelanja) {
  if (totalBelanja >= 100000) {
    return totalBelanja * 0.1;
  } else {
    return 0.0;
  }
}

void main() {
  int belanjaSaya = 150000;

  double potonganHarga = hitungDiskon(belanjaSaya);

  print("Total belanja : Rp $belanjaSaya");
  print("Diskon yang didapat : Rp $potonganHarga");
}
""", "kalkulatorDiskon.dart"))
add(table(["Bagian", "Fungsi / kegunaan"], [
    ["<code class='inline'>double hitungDiskon(int totalBelanja)</code>", "Fungsi menerima int dan mengembalikan double. Tipe return wajib cocok dengan nilai yang di-return."],
    ["<code class='inline'>if (totalBelanja &gt;= 100000)</code>", "Batas diskon: belanja minimal Rp100.000."],
    ["<code class='inline'>return totalBelanja * 0.1;</code>", "Diskon 10% dari total belanja."],
    ["<code class='inline'>return 0.0;</code>", "Jika tidak memenuhi syarat, diskon nol (tetap double, bukan int)."],
    ["<code class='inline'>double potonganHarga = hitungDiskon(belanjaSaya);</code>", "Memanggil fungsi dan menyimpan hasilnya."],
    ["<code class='inline'>$belanjaSaya</code>", "String interpolation: menyisipkan nilai variabel ke dalam teks."],
]))
add(note("Pola live coding: <b>fungsi dulu, main kemudian</b>. Tentukan parameter, return type, lalu panggil di main. Ini urutan yang paling aman saat diminta &ldquo;buat fungsi diskon&rdquo;.", "tip", "Pola"))

add(h3("1.2 pendaftaranLomba.dart &mdash; List ke Set"))
add(code(r"""
void main() {
  List<String> pendaftarKasar = ["Andi", "Budi", "Citra", "Andi", "Budi"];
  print("Total pendaftar awal : ${pendaftarKasar.length}");

  Set<String> pendaftarBersih = pendaftarKasar.toSet();
  print("Total pendaftar valid : ${pendaftarBersih.length}");
}
""", "pendaftaranLomba.dart"))
add(table(["Kode", "Fungsi"], [
    ["<code class='inline'>List&lt;String&gt; pendaftarKasar = [...]</code>", "Menampung semua pendaftar apa adanya, termasuk duplikat."],
    ["<code class='inline'>.length</code>", "Menghitung jumlah elemen. Hasil awal 5."],
    ["<code class='inline'>.toSet()</code>", "Mengubah List menjadi Set: duplikat otomatis dibuang."],
    ["<code class='inline'>pendaftarBersih.length</code>", "Hasil valid 3 (Andi, Budi, Citra)."],
]))
add(note("Jika soal meminta <b>menghapus duplikat</b>, jawabannya hampir selalu <code class='inline'>toSet()</code>. Jika butuh urutan tetap, gunakan <code class='inline'>LinkedHashSet</code> atau <code class='inline'>toSet().toList()</code>.", "info", "Cepat"))

add(h3("1.3 keaktifanMahasiswa.dart &mdash; intersection &amp; union"))
add(code(r"""
void main() {
  Set<String> pengurusHimpunan = {"Andi", "Budi", "Citra", "Dina"};
  Set<String> pesertaLomba = {"Eko", "Andi", "Citra", "Fajar"};

  Set<String> beasiswa = pengurusHimpunan.intersection(pesertaLomba);

  Set<String> seluruhMahasiswaAktif = pengurusHimpunan.union(pesertaLomba);

  print("Mahasiswa yang diajukan beasiswa : $beasiswa");

  print("Total Mahasiswa : ${seluruhMahasiswaAktif.length}");
}
""", "keaktifanMahasiswa.dart"))
add(table(["Method", "Arti", "Hasil pada kode"], [
    ["<code class='inline'>intersection()</code>", "Irisan: elemen yang ada di <b>kedua</b> Set.", "Andi, Citra"],
    ["<code class='inline'>union()</code>", "Gabungan: semua elemen, duplikat dihapus.", "Andi, Budi, Citra, Dina, Eko, Fajar (6)"],
    ["<code class='inline'>difference()</code>", "Elemen di Set pertama yang tidak ada di Set kedua (tidak dipakai di file ini).", "Budi, Dina"],
]))
add(note("Hafalkan tiga operasi himpunan: <b>intersection</b> = irisan, <b>union</b> = gabungan, <b>difference</b> = selisih. Ini sering keluar sebagai soal cerita.", "key", "Wajib"))

add(h3("1.4 kodeGedung.dart &mdash; Map CRUD"))
add(code(r"""
void main() {
  Map<String, String> kamusGedung = {
    "TULT": "Telkom Landmark Tower",
    "FIT": "Fakultas Ilmu Terapan",
    "GSG": "Gedung Serba Guna",
  };

  kamusGedung["GKU"] = "Gedung Kuliah Umum";

  kamusGedung["TULT"] = "Telkom University Landmark Tower";

  kamusGedung.remove("GSG");

  print("Lokasi Ujian Anda di : ${kamusGedung['TULT']}");
  print("Daftar Gedung Yang Aktif : $kamusGedung");
}
""", "kodeGedung.dart"))
add(table(["Baris", "Operasi", "Fungsi"], [
    ["<code class='inline'>Map&lt;String, String&gt; kamusGedung = {...}</code>", "Create", "Membuat Map dengan key dan value bertipe String."],
    ["<code class='inline'>kamusGedung['GKU'] = ...</code>", "Create / insert", "Menambah pasangan key-value baru."],
    ["<code class='inline'>kamusGedung['TULT'] = ...</code>", "Update", "Key sudah ada, jadi nilainya ditimpa."],
    ["<code class='inline'>kamusGedung.remove('GSG')</code>", "Delete", "Menghapus entri berdasarkan key."],
    ["<code class='inline'>kamusGedung['TULT']</code>", "Read", "Mengambil value berdasarkan key."],
]))
add(note("Map = kamus. Bedakan <b>key</b> (unik, untuk mencari) dan <b>value</b> (boleh sama). Saat menulis Map, gunakan kurung kurawal dan pasangan <code class='inline'>'key': 'value'</code>.", "info", "Analogi"))

add(h3("1.5 BukuTamu.dart &mdash; null safety"))
add(code(r"""
void main() {
  String? namaMahasiswa;
  int? nimMahasiswa;

  String tampilNama = namaMahasiswa ?? "Anonim";
  int tampilNim = nimMahasiswa ?? 0;

  print("Nim : $tampilNim");
  print("Nama Mahasiswa : $tampilNama");
}
""", "BukuTamu.dart"))
add(table(["Kode", "Fungsi"], [
    ["<code class='inline'>String? namaMahasiswa;</code>", "Variabel nullable; belum diisi berarti null."],
    ["<code class='inline'>int? nimMahasiswa;</code>", "Sama, untuk angka."],
    ["<code class='inline'>namaMahasiswa ?? 'Anonim'</code>", "Jika null, pakai 'Anonim'. Jika tidak, pakai nilai aslinya."],
    ["<code class='inline'>nimMahasiswa ?? 0</code>", "Nilai cadangan 0 untuk NIM yang kosong."],
]))
add(note("Tanpa <code class='inline'>?</code>, Dart menolak variabel kosong. Tanpa <code class='inline'>??</code>, kamu harus cek manual <code class='inline'>if (nama != null)</code>. Pasangan <code class='inline'>?</code> + <code class='inline'>??</code> adalah jawaban paling aman untuk soal &ldquo;nilai default&rdquo;.", "warn", "Sering salah"))

add(h3("1.6 FormRegistrasi.dart &mdash; try-catch-finally"))
add(code(r"""
void main() {
  String inputAngkatan = "Dua Puluh Tiga";

  try {
    int angkatanValid = int.parse(inputAngkatan);
    print("Tahun Angkatan berhasil disimpan : $angkatanValid");
  } on FormatException catch (e) {
    print("Input angkatan harus berupa angkat!");
    print("Pesan Sistem:$e");
  } finally {
    print("Sistem Selesai Melakukan Pengecekan form pendaftaran.");
  }
}
""", "FormRegistrasi.dart"))
add(table(["Blok", "Kapan dijalankan", "Fungsi"], [
    ["<code class='inline'>try</code>", "Selalu dicoba", "Kode berisiko error, di sini <code class='inline'>int.parse</code>."],
    ["<code class='inline'>on FormatException catch (e)</code>", "Jika input bukan angka", "Menangani error spesifik dan menyimpan pesan di <code class='inline'>e</code>."],
    ["<code class='inline'>finally</code>", "Selalu, baik error maupun tidak", "Pembersihan / penutupan proses."],
]))
add(note("Urutan wajib: <b>try &rarr; catch &rarr; finally</b>. <code class='inline'>catch (e)</code> menangkap semua error; <code class='inline'>on FormatException</code> lebih spesifik. Untuk live coding, tulis <code class='inline'>try { ... } catch (e) { print(e); }</code> jika tipe error tidak diminta.", "tip", "Pola"))

add(h3("1.7 ValidasiKeamanan.dart &mdash; throw Exception"))
add(code(r"""
void validasiPassword(String password) {
  if (password.length < 8) {
    throw Exception("Password terlalu pendek! minimal 8 karakter.");
  }

  print("Password valid dan berhasil disimpan di database.");
}

void main() {
  try {
    validasiPassword("budi123");
  } catch (e) {
    print("Pendaftran gagal");
    print("Pesan Error: $e");
  }
}
""", "ValidasiKeamanan.dart"))
add(table(["Bagian", "Fungsi"], [
    ["<code class='inline'>void validasiPassword(String password)</code>", "Fungsi validasi, tidak mengembalikan nilai."],
    ["<code class='inline'>password.length &lt; 8</code>", "Aturan minimal 8 karakter."],
    ["<code class='inline'>throw Exception('...')</code>", "Melempar error secara sengaja agar ditangkap pemanggil."],
    ["<code class='inline'>try { validasiPassword(...) }</code>", "Memanggil fungsi yang berpotensi melempar error."],
    ["<code class='inline'>catch (e)</code>", "Menangkap error dan menampilkan pesan."],
]))
add(note("<b>throw</b> = membuat error; <b>catch</b> = menangkap error. Fungsi yang melempar error tidak perlu return; eksekusi langsung berhenti di baris <code class='inline'>throw</code>.", "key", "Bedakan"))

add(h3("1.8 AntreanPengambilanAlmet.dart &mdash; Queue (FIFO)"))
add(code(r"""
import 'dart:collection';

void main() {
  Queue<String> antreanAlmet = Queue<String>();

  antreanAlmet.add("Andi");
  antreanAlmet.add("Budi");
  antreanAlmet.add("Citra");

  print("Antrean Awal : $antreanAlmet");

  antreanAlmet.removeFirst();
  print("Andi selesai dilayani. Antrean saat ini: $antreanAlmet");

  antreanAlmet.add("Dina");
  print("Dina ikut mengantre. Antrean akhir: $antreanAlmet");
}
""", "AntreanPengambilanAlmet.dart"))
add(table(["Kode", "Fungsi"], [
    ["<code class='inline'>import 'dart:collection';</code>", "Wajib untuk memakai <code class='inline'>Queue</code>."],
    ["<code class='inline'>Queue&lt;String&gt; antreanAlmet = Queue&lt;String&gt;();</code>", "Membuat antrean kosong bertipe String."],
    ["<code class='inline'>.add('Andi')</code>", "Menambahkan ke <b>belakang</b> antrean (enqueue)."],
    ["<code class='inline'>.removeFirst()</code>", "Mengeluarkan dari <b>depan</b> antrean (dequeue). FIFO."],
    ["<code class='inline'>print('$antreanAlmet')</code>", "Menampilkan isi antrean."],
]))
add(note("Queue = antrean kasir: yang pertama datang, pertama dilayani (<b>FIFO</b>). Lawannya Stack = tumpukan: terakhir masuk, pertama keluar (<b>LIFO</b>).", "info", "Analogi"))

add(h3("1.9 ta_707012500064_1.dart &mdash; gabungan semua konsep"))
add(code(r"""
import 'dart:collection';

void main() {
  String? namaMhs;
  String tampilNama = namaMhs ?? "Mahasisawa Anonim";

  Queue<String> pelapor = Queue<String>();

  pelapor.add("Andi");
  pelapor.add("Budi");
  pelapor.add("Citra");
  pelapor.add(tampilNama);

  print("Pelapor Awal : $pelapor");

  pelapor.removeFirst();
  print("Laporan Andi. Pelapor saat ini: $pelapor");

  try {
    validasilaporan("AC mati");
  } catch (e) {
    print("Pelaporan gagal");
    print("Pesan Error: $e");
  }

  print(cekPrioritas("Listrik Mati"));
}

String cekPrioritas(String jenisKerusakan) {
  if (jenisKerusakan == "Listrik Mati") {
    return ("Prioritas Tinggi (1 hari)");
  } else {
    return ("Prioritas Normal (3 hari)");
  }
}

validasilaporan(String deskripsi) {
  if (deskripsi.length < 10) {
    throw Exception("Deskripsi terlalu singkat");
  }
}
""", "ta_707012500064_1.dart (Tugas Akhir Modul 1 / Modul 2)"))
add(table(["Bagian", "Konsep", "Penjelasan"], [
    ["<code class='inline'>String? namaMhs</code> + <code class='inline'>??</code>", "Null safety", "Nama kosong diganti 'Mahasisawa Anonim'."],
    ["<code class='inline'>Queue&lt;String&gt; pelapor</code>", "Queue", "Daftar pelapor berurutan."],
    ["<code class='inline'>pelapor.add(...)</code>", "Enqueue", "Menambah pelapor ke belakang."],
    ["<code class='inline'>pelapor.removeFirst()</code>", "Dequeue", "Pelapor pertama selesai."],
    ["<code class='inline'>try { validasilaporan('AC mati'); }</code>", "Exception", "'AC mati' hanya 7 karakter (&lt;10), jadi error dilempar."],
    ["<code class='inline'>catch (e)</code>", "Error handling", "Menangkap dan mencetak pesan error."],
    ["<code class='inline'>cekPrioritas()</code>", "Function + if", "Menentukan prioritas berdasarkan jenis kerusakan."],
    ["<code class='inline'>validasilaporan()</code>", "throw", "Melempar Exception jika deskripsi &lt;10 karakter."],
]))
add(note("<b>Perhatikan:</b> fungsi <code class='inline'>validasilaporan</code> tidak menulis tipe return. Dart menganggapnya <code class='inline'>dynamic</code>. Untuk kode ujian yang rapi, tulis <code class='inline'>void validasilaporan(String deskripsi)</code>.", "warn", "Perbaikan kecil"))

add(h3("Pola wajib hafal Modul 1"))
add(table(["Kebutuhan", "Jawaban"], [
    ["Hapus duplikat", "<code class='inline'>list.toSet()</code>"],
    ["Irisan dua Set", "<code class='inline'>a.intersection(b)</code>"],
    ["Gabungan dua Set", "<code class='inline'>a.union(b)</code>"],
    ["Selisih dua Set", "<code class='inline'>a.difference(b)</code>"],
    ["Tambah / ubah Map", "<code class='inline'>map['key'] = value;</code>"],
    ["Hapus Map", "<code class='inline'>map.remove('key');</code>"],
    ["Nilai default nullable", "<code class='inline'>nilai ?? default</code>"],
    ["Antrean FIFO", "<code class='inline'>Queue&lt;T&gt;()</code> + <code class='inline'>add</code> + <code class='inline'>removeFirst</code>"],
    ["Tangkap error", "<code class='inline'>try { } catch (e) { }</code>"],
    ["Lempar error", "<code class='inline'>throw Exception('pesan');</code>"],
]))
add("</section>")

# ============================ MODUL 2 ============================
add(r"""
<section class="module">
<div class="module-head">
  <div class="kicker">Modul 02</div>
  <h2>Queue, Null Safety &amp; Penanganan Error</h2>
  <div class="desc">Modul ini tidak punya file kode terpisah; implementasinya adalah <i>ta_707012500064_1.dart</i> yang sudah dibahas di Modul 1. Di sini kita bedah baris per baris.</div>
  <div class="tags"><span class="tag">Queue</span><span class="tag">FIFO</span><span class="tag">??</span><span class="tag">try-catch</span><span class="tag">throw</span></div>
</div>
""")
add(h3("Urutan pembuatan Modul 2"))
add(r"""
<ol class="steps">
<li><code class="inline">import 'dart:collection';</code> untuk Queue.</li>
<li>Buat <code class="inline">main()</code>.</li>
<li>Siapkan variabel nullable dan nilai cadangan dengan <code class="inline">??</code>.</li>
<li>Buat <code class="inline">Queue</code>, isi dengan <code class="inline">add()</code>.</li>
<li>Cetak isi awal, lalu <code class="inline">removeFirst()</code> untuk melayani yang pertama.</li>
<li>Bungkus validasi dengan <code class="inline">try-catch</code>.</li>
<li>Buat fungsi <code class="inline">cekPrioritas()</code> dan <code class="inline">validasilaporan()</code>.</li>
<li>Panggil keduanya dari <code class="inline">main()</code>.</li>
</ol>
""")
add(h3("2.1 Bedah kode TA baris per baris"))
add(table(["Baris", "Kode / bagian", "Penjelasan"], [
    ["1", "<code class='inline'>import 'dart:collection';</code>", "Mengimpor pustaka koleksi, termasuk Queue."],
    ["3", "<code class='inline'>void main()</code>", "Titik awal eksekusi program."],
    ["4", "<code class='inline'>String? namaMhs;</code>", "Variabel nullable, default null."],
    ["5", "<code class='inline'>namaMhs ?? 'Mahasisawa Anonim'</code>", "Null-coalescing: jika null, pakai teks kanan."],
    ["7", "<code class='inline'>Queue&lt;String&gt; pelapor = Queue&lt;String&gt;();</code>", "Membuat antrean kosong bertipe String."],
    ["9&ndash;11", "<code class='inline'>pelapor.add('Andi'); ...</code>", "Menambahkan tiga pelapor ke belakang antrean."],
    ["12", "<code class='inline'>pelapor.add(tampilNama);</code>", "Menambahkan nilai hasil null-coalescing."],
    ["14", "<code class='inline'>print('Pelapor Awal : $pelapor')</code>", "Menampilkan isi antrean awal."],
    ["16", "<code class='inline'>pelapor.removeFirst();</code>", "Mengeluarkan pelapor pertama (Andi)."],
    ["17", "<code class='inline'>print(...)</code>", "Menampilkan sisa antrean setelah Andi dilayani."],
    ["19", "<code class='inline'>try {</code>", "Memulai blok berisiko error."],
    ["20", "<code class='inline'>validasilaporan('AC mati');</code>", "Memanggil validasi; teks hanya 7 karakter sehingga error."],
    ["21", "<code class='inline'>} catch (e) {</code>", "Menangkap exception yang dilempar."],
    ["22&ndash;23", "<code class='inline'>print('Pelaporan gagal'); print('$e');</code>", "Menampilkan pesan gagal dan detail error."],
    ["26", "<code class='inline'>print(cekPrioritas('Listrik Mati'));</code>", "Memanggil fungsi prioritas dan mencetak hasilnya."],
    ["29", "<code class='inline'>String cekPrioritas(String jenisKerusakan)</code>", "Fungsi dengan parameter String dan return String."],
    ["30&ndash;34", "<code class='inline'>if-else</code>", "Jika 'Listrik Mati' &rarr; prioritas tinggi; selain itu normal."],
    ["37", "<code class='inline'>validasilaporan(String deskripsi)</code>", "Fungsi validasi (tanpa tipe return = dynamic)."],
    ["38&ndash;40", "<code class='inline'>if (deskripsi.length &lt; 10) throw Exception(...)</code>", "Melempar error jika deskripsi kurang dari 10 karakter."],
]))
add(note("Kalau diminta menjelaskan <b>mengapa</b> 'AC mati' gagal: karena panjangnya 7, sedangkan syarat minimal 10. Kalau diminta memperbaiki: ubah input menjadi kalimat &ge;10 karakter, atau turunkan batas validasi.", "tip", "Soal favorit"))
add(h3("Pola wajib hafal Modul 2"))
add(table(["Konsep", "Rumus"], [
    ["Queue", "<code class='inline'>Queue&lt;String&gt; q = Queue&lt;String&gt;();</code>"],
    ["Enqueue", "<code class='inline'>q.add('data');</code>"],
    ["Dequeue", "<code class='inline'>q.removeFirst();</code>"],
    ["Cek kosong", "<code class='inline'>q.isEmpty</code> / <code class='inline'>q.isNotEmpty</code>"],
    ["Nilai default", "<code class='inline'>nama ?? 'Anonim'</code>"],
    ["Try-catch", "<code class='inline'>try { ... } catch (e) { print(e); }</code>"],
    ["Lempar error", "<code class='inline'>throw Exception('pesan');</code>"],
]))
add("</section>")

# ============================ MODUL 3 ============================
add(r"""
<section class="module">
<div class="module-head">
  <div class="kicker">Modul 03</div>
  <h2>OOP Dasar</h2>
  <div class="desc">Dari class sederhana sampai constructor, method, dan daftar object. Semua program masih CLI.</div>
  <div class="tags"><span class="tag">class</span><span class="tag">object</span><span class="tag">field</span><span class="tag">constructor</span><span class="tag">method</span><span class="tag">List of object</span></div>
</div>
""")
add(h3("Urutan pembuatan Modul 3"))
add(r"""
<ol class="steps">
<li>Tentukan entitas: di modul ini <b>warga</b> (dan <b>sensorUdara</b> untuk TA).</li>
<li>Tulis <code class="inline">class NamaClass { }</code>.</li>
<li>Tambahkan field / atribut yang dibutuhkan.</li>
<li>Tambahkan constructor: positional dulu, lalu versi named + <code class="inline">required</code>.</li>
<li>Tambahkan method untuk menampilkan data atau logika.</li>
<li>Di <code class="inline">main()</code>, buat object dengan constructor.</li>
<li>Jika data banyak, masukkan object ke <code class="inline">List&lt;Class&gt;</code> lalu looping.</li>
</ol>
""")
add(note("Urutan evolusi di modul ini: <b>tanpa constructor &rarr; positional constructor &rarr; named constructor + required &rarr; List of object</b>. Pahami alasan tiap perubahan, karena itu yang biasanya ditanya saat ujian.", "key", "Benang merah"))

add(h3("3.1 AplikasiPendataanWarga.dart &mdash; class tanpa constructor"))
add(code(r"""
class warga {
  String? nama;
  String? nik;
}

void main() {
  warga warga1 = warga();

  warga1.nik = "12345566789";
  warga1.nama = "Asep Surasep";

  print("-----Data Warga-----");
  print("Nama Warga : ${warga1.nama}");
  print("Nik Warga : ${warga1.nik}");
}
""", "AplikasiPendataanWarga .dart"))
add(table(["Bagian", "Fungsi"], [
    ["<code class='inline'>class warga { ... }</code>", "Membuat blueprint data warga."],
    ["<code class='inline'>String? nama; String? nik;</code>", "Field nullable; boleh kosong saat object dibuat."],
    ["<code class='inline'>warga warga1 = warga();</code>", "Membuat object tanpa argumen."],
    ["<code class='inline'>warga1.nik = ...</code>", "Mengisi field setelah object dibuat."],
    ["<code class='inline'>${warga1.nama}</code>", "Mengambil nilai field untuk dicetak."],
]))
add(note("Cara ini <b>valid tapi merepotkan</b>: setiap object harus diisi manual satu per satu. Jika ada 100 warga, kode menjadi panjang. Inilah alasan constructor diperkenalkan.", "warn", "Kesimpulan modul"))

add(h3("3.2 FiturCetakIdentitas.dart &mdash; menambah method"))
add(code(r"""
class warga {
  String? nama;
  String? nik;

  void tampilData() {
    print("===Data Warga Baru===");

    print("Nama Warga : $nama");
    print("Nik Warga : $nik");
  }
}

void main() {
  warga warga1 = warga();

  warga1.nama = "Asep Surasep";
  warga1.nik = "123456789";

  warga1.tampilData();
}
""", "FiturCetakIdentitas .dart"))
add(table(["Bagian", "Fungsi"], [
    ["<code class='inline'>void tampilData()</code>", "Method milik class; memakai field <code class='inline'>nama</code> dan <code class='inline'>nik</code> langsung."],
    ["<code class='inline'>warga1.tampilData()</code>", "Memanggil method pada object."],
]))
add(note("Method di dalam class bisa mengakses field tanpa <code class='inline'>warga1.</code>. Cukup tulis <code class='inline'>nama</code>, karena method sudah berada di dalam object yang sama.", "info", "Penting"))

add(h3("3.3 PeningkatanKecepatanInput.dart &mdash; positional constructor"))
add(code(r"""
class warga {
  String nama;
  String nik;
  int umur;

  warga(this.nama, this.nik, this.umur);

  void tampilData() {
    print("Nama : $nama, NIK : $nik, Umur : $umur");
  }
}

void main() {
  warga warga1 = warga("Asep Surasep", "1234567789", 90);
  warga warga2 = warga("Komeng", "1234567721", 30);
  warga warga3 = warga("Udin", "1234561389", 15);

  print("==== Data Warga Terdaftar ====");
  warga1.tampilData();
  warga2.tampilData();
  warga3.tampilData();
}
""", "PeningkatanKecepatanInput .dart"))
add(table(["Kode", "Fungsi"], [
    ["<code class='inline'>String nama; String nik; int umur;</code>", "Field non-nullable, wajib diisi."],
    ["<code class='inline'>warga(this.nama, this.nik, this.umur);</code>", "Constructor positional: urutan argumen harus sama dengan urutan parameter."],
    ["<code class='inline'>warga('Asep', '123', 90)</code>", "Membuat object sekaligus mengisi semua field."],
]))
add(note("Risiko positional: <b>urutan salah</b>. Memanggil <code class='inline'>warga('123', 'Asep', 90)</code> tetap valid secara tipe jika keduanya String, tetapi datanya tertukar. Solusinya: named constructor.", "warn", "Kekurangan"))

add(h3("3.4 MengatasiKesalahanUrutanData.dart &mdash; named constructor + required"))
add(code(r"""
class warga {
  String nama;
  String nik;
  int umur;

  warga({required this.nama, required this.nik, required this.umur});

  void tampilData() {
    print("Nama : $nama, NIK : $nik, Umur : $umur");
  }
}

void main() {
  warga warga1 = warga(nama: "Asep Surasep", nik: "123456789", umur: 12);
  warga warga2 = warga(nama: "Udin", nik: "123412789", umur: 21);
  warga warga3 = warga(nama: "Komeng", nik: "121236789", umur: 45);

  print("====== Data Warga Terdaftar ======");
  warga1.tampilData();
  warga2.tampilData();
  warga3.tampilData();
}
""", "MengatasiKesalahanUrutanData.dart"))
add(table(["Kode", "Fungsi"], [
    ["<code class='inline'>{required this.nama, ...}</code>", "Named parameter: argumen dikirim dengan nama, bukan urutan."],
    ["<code class='inline'>required</code>", "Wajib diisi; lupa mengisi = compile error."],
    ["<code class='inline'>warga(nama: 'Asep', nik: '123', umur: 12)</code>", "Lebih aman dan lebih mudah dibaca."],
]))
add(table(["Jenis constructor", "Contoh", "Kelebihan", "Kekurangan"], [
    ["Positional", "<code class='inline'>warga(this.nama, this.nik)</code>", "Singkat", "Rawan tertukar"],
    ["Named", "<code class='inline'>warga({required this.nama})</code>", "Jelas, aman", "Sedikit lebih panjang"],
    ["Default value", "<code class='inline'>warga({this.status = 'Aktif'})</code>", "Tidak wajib diisi", "Nilai bisa terlupakan"],
]))

add(h3("3.5 E-5.dart &mdash; constructor + method dengan if-else"))
add(code(r"""
class warga {
  String nama;
  String nik;
  int umur;
  String statusBansos = "Belum mengajukan";

  warga({required this.nama, required this.nik, required this.umur});

  void ajukanBansos(int pendapatan) {
    if (pendapatan <= 2500000) {
      statusBansos = "Disetujui";
      print("Sistem : Pengajuan $nama DITERIMA");
    } else {
      statusBansos = "Ditolak";
      print("Sistem : pengajuan $nama DITOLAK (pendapatan melebihi batas).");
    }
  }

  void tampilData() {
    print("Nama : $nama, Status Bansos : $statusBansos");
  }
}

void main() {
  warga warga1 = warga(nama: "Asep Surasep", nik: "123456789", umur: 100);
  warga warga2 = warga(nama: "Rajuuu", nik: "123456712", umur: 80);

  print("==== PENGAJUAN BANSOS ====");
  warga1.ajukanBansos(1500000);
  warga2.ajukanBansos(5000000);

  print("==== DATA AKHIR ====");
  warga1.tampilData();
  warga2.tampilData();
}
""", "E-5.dart"))
add(table(["Bagian", "Fungsi"], [
    ["<code class='inline'>String statusBansos = 'Belum mengajukan';</code>", "Field dengan nilai awal (default), tidak perlu diisi constructor."],
    ["<code class='inline'>void ajukanBansos(int pendapatan)</code>", "Method yang mengubah state object berdasarkan parameter."],
    ["<code class='inline'>if (pendapatan &lt;= 2500000)</code>", "Batas penerima bansos."],
    ["<code class='inline'>statusBansos = 'Disetujui';</code>", "Mengubah field dari dalam method."],
    ["<code class='inline'>warga1.ajukanBansos(1500000);</code>", "Memanggil method dengan argumen berbeda untuk tiap object."],
]))
add(note("Field yang punya nilai awal tidak perlu <code class='inline'>required</code>. Contoh: <code class='inline'>statusBansos</code>. Field yang harus diisi saat object dibuat baru memakai <code class='inline'>required</code>.", "tip", "Aturan"))

add(h3("3.6 E-6.dart &mdash; List of object + looping"))
add(code(r"""
class warga {
  String nama;
  String nik;
  int umur;
  String statusBansos = "Belum mengajukan";

  warga({required this.nama, required this.nik, required this.umur});

  void tampilData() {
    print("Nama : $nama, NiK : $nik, Umur : $umur");
  }
}

void main() {
  warga warga1 = warga(nama: "Asep Surasep", nik: "123456789", umur: 100);
  warga warga2 = warga(nama: "Rajuuu", nik: "123456712", umur: 80);

  List<warga> dataBase = [];

  dataBase.add(warga1);
  dataBase.add(warga2);

  dataBase.add(warga(nama: "Udin", nik: "12348689", umur: 18));
  dataBase.add(warga(nama: "Komeng", nik: "12333689", umur: 8));
  dataBase.add(warga(nama: "Zekzong", nik: "124444689", umur: 56));

  print("==== DATABASE WARGA ====");
  print("Total penduduk : ${dataBase.length} orang\n");

  for (warga w in dataBase) {
    w.tampilData();
  }
}
""", "E-6.dart"))
add(table(["Kode", "Fungsi"], [
    ["<code class='inline'>List&lt;warga&gt; dataBase = [];</code>", "List kosong yang hanya boleh berisi object warga."],
    ["<code class='inline'>dataBase.add(warga1);</code>", "Menambahkan object yang sudah dibuat."],
    ["<code class='inline'>dataBase.add(warga(...));</code>", "Membuat dan langsung menambahkan object baru."],
    ["<code class='inline'>dataBase.length</code>", "Jumlah object dalam list."],
    ["<code class='inline'>for (warga w in dataBase)</code>", "Loop setiap object; tipe variabel bisa ditulis eksplisit."],
    ["<code class='inline'>w.tampilData();</code>", "Memanggil method pada tiap object."],
]))
add(note("Ini pola <b>database sederhana</b>: model &rarr; list &rarr; loop. Hampir semua aplikasi Flutter di modul berikutnya memakai pola ini.", "key", "Jembatan ke Flutter"))

add(h3("3.7 pekan3_ta.dart &mdash; TA sensor udara"))
add(code(r"""
class sensorUdara {
  String lokasi;
  int indeksAQI;
  String statusKualiatas = "Belum dianalisa";

  sensorUdara({required this.lokasi, required this.indeksAQI});

  void analisisUdara() {
    if (indeksAQI <= 50) {
      statusKualiatas = "Udara Bersih";
    } else {
      statusKualiatas = "Polusi, Wajib Masker!";
    }
  }

  void cetakLaporan() {
    print("Lokasi : $lokasi | AQI : $indeksAQI | Status : $statusKualiatas");
  }
}

void main() {
  sensorUdara s1 = sensorUdara(lokasi: "Ciganitri", indeksAQI: 90);
  sensorUdara s2 = sensorUdara(lokasi: "Bojong", indeksAQI: 100);

  List<sensorUdara> sensor = [];

  sensor.add(s1);
  sensor.add(s2);

  sensor.add(sensorUdara(lokasi: "Alun - alun", indeksAQI: 85));
  sensor.add(sensorUdara(lokasi: "Dago", indeksAQI: 30));
  sensor.add(sensorUdara(lokasi: "Pasar Gedebage", indeksAQI: 120));

  for (sensorUdara s in sensor) {
    s.analisisUdara();
    s.cetakLaporan();
  }
}
""", "pekan3_ta.dart (Tugas Akhir Modul 3)"))
add(table(["Bagian", "Fungsi"], [
    ["<code class='inline'>statusKualiatas = 'Belum dianalisa'</code>", "Status awal sebelum analisis."],
    ["<code class='inline'>analisisUdara()</code>", "Menentukan status berdasarkan AQI."],
    ["<code class='inline'>if (indeksAQI &lt;= 50)</code>", "Ambang udara bersih."],
    ["<code class='inline'>cetakLaporan()</code>", "Menampilkan lokasi, AQI, dan status."],
    ["<code class='inline'>List&lt;sensorUdara&gt; sensor = [];</code>", "Menampung banyak sensor."],
    ["<code class='inline'>for (sensorUdara s in sensor)</code>", "Analisis dan cetak semua data."],
]))
add(note("Perhatikan urutan di dalam loop: <b>analisis dulu</b>, baru <b>cetak</b>. Jika dibalik, status masih 'Belum dianalisa' saat dicetak. Urutan eksekusi adalah hal yang sering ditanyakan.", "warn", "Jebakan"))

add(h3("Pola wajib hafal Modul 3"))
add(table(["Kebutuhan", "Bentuk kode"], [
    ["Class", "<code class='inline'>class Warga { ... }</code>"],
    ["Field", "<code class='inline'>String nama; int umur;</code>"],
    ["Constructor positional", "<code class='inline'>Warga(this.nama, this.umur);</code>"],
    ["Constructor named", "<code class='inline'>Warga({required this.nama, required this.umur});</code>"],
    ["Method", "<code class='inline'>void tampil() { print(nama); }</code>"],
    ["Object", "<code class='inline'>var w = Warga(nama: 'A', umur: 20);</code>"],
    ["List of object", "<code class='inline'>List&lt;Warga&gt; data = [];</code>"],
    ["Loop object", "<code class='inline'>for (var w in data) { w.tampil(); }</code>"],
]))
add("</section>")

# ============================ MODUL 4 ============================
add(r"""
<section class="module">
<div class="module-head">
  <div class="kicker">Modul 04</div>
  <h2>OOP Lanjutan</h2>
  <div class="desc">Empat pilar yang diuji: encapsulation, inheritance, polymorphism, dan composition. Ditutup dengan TA CepatKirim.</div>
  <div class="tags"><span class="tag">private _</span><span class="tag">getter/setter</span><span class="tag">extends</span><span class="tag">@override</span><span class="tag">composition</span><span class="tag">late</span></div>
</div>
""")
add(h3("Urutan pembuatan Modul 4"))
add(r"""
<ol class="steps">
<li>Buat class induk / class dasar terlebih dahulu.</li>
<li>Tentukan field mana yang harus <b>private</b> (awali <code class="inline">_</code>).</li>
<li>Buat <b>getter</b> untuk membaca dan <b>setter</b> untuk mengubah dengan validasi.</li>
<li>Jika ada turunan, gunakan <code class="inline">extends</code> dan panggil <code class="inline">super(...)</code>.</li>
<li>Jika perilaku turunan berbeda, tulis <code class="inline">@override</code>.</li>
<li>Jika class A <i>memiliki</i> class B (has-a), gunakan field object / <code class="inline">late</code>, bukan extends.</li>
<li>Di <code class="inline">main()</code>, buat object lalu panggil method-nya.</li>
</ol>
""")

add(h3("4.1 E-1.dart &mdash; encapsulation pada Pasien"))
add(code(r"""
import 'dart:io';

class Pasien {
  String nama;
  int _umur;

  Pasien(this.nama, this._umur);

  int get bacaUmur => _umur;

  set ubahUmur(int nilai) {
    if (nilai >= 0) {
      _umur = nilai;
    } else {
      print("Error : Umur tidak bisa bernilai negatif!");
      _umur = 0;
    }
  }
}

void main() {
  print("=== Pendaftaran Pasien ===");
  stdout.write("Masukkan nama pasien : ");
  String inputNama = stdin.readLineSync() ?? "";
  stdout.write("Masukkan umur : ");
  int inputUmur = int.parse(stdin.readLineSync() ?? "0");
  var pasienBaru = Pasien(inputNama, 0);

  pasienBaru.ubahUmur = inputUmur;

  print("==== Data tersimpan ====");
  print("Nama : ${pasienBaru.nama}, Umur : ${pasienBaru.bacaUmur} tahun");
}
""", "E-1.dart"))
add(table(["Bagian", "Fungsi"], [
    ["<code class='inline'>int _umur;</code>", "Field private: hanya bisa diakses langsung dari dalam class."],
    ["<code class='inline'>int get bacaUmur =&gt; _umur;</code>", "Getter: membaca nilai private dari luar."],
    ["<code class='inline'>set ubahUmur(int nilai) { ... }</code>", "Setter: mengubah nilai private sambil memvalidasi."],
    ["<code class='inline'>if (nilai &gt;= 0)</code>", "Validasi: umur tidak boleh negatif."],
    ["<code class='inline'>pasienBaru.ubahUmur = inputUmur;</code>", "Memakai setter seperti assignment biasa."],
    ["<code class='inline'>pasienBaru.bacaUmur</code>", "Memakai getter seperti field biasa."],
    ["<code class='inline'>stdin.readLineSync()</code>", "Membaca input pengguna dari terminal."],
    ["<code class='inline'>int.parse(... ?? '0')</code>", "Mengubah String ke int; jika null, pakai 0."],
]))
add(note("Nama getter/setter bebas, tidak harus sama dengan field. Di sini field <code class='inline'>_umur</code>, getter <code class='inline'>bacaUmur</code>, setter <code class='inline'>ubahUmur</code>. Yang penting: field private tetap tidak bisa diakses langsung.", "tip", "Paham"))

add(h3("4.2 E-2.dart &mdash; getter/setter pada KasirRSUD"))
add(code(r"""
class KasirRSUD {
  String namaPetugas;
  double _totalPendapatan;

  KasirRSUD(this.namaPetugas, this._totalPendapatan);

  double get cekPendapatan => _totalPendapatan;

  set bayarTagihan(double nominal) {
    if (nominal > 0) {
      _totalPendapatan += nominal;
      print("Pembayaran Rp$nominal berhasil masuk ke sistem!");
    } else {
      print("Error : Nominal pembayaran tidak valid");
    }
  }
}

void main() {
  var kasirShift = KasirRSUD("Siti", 0);
  print("Pendapatan awal: ${kasirShift.cekPendapatan}");

  kasirShift.bayarTagihan = -50000;
  kasirShift.bayarTagihan = 100000;

  print("Pendapatan setelah pembayaran : Rp${kasirShift.cekPendapatan}");
}
""", "E-2.dart"))
add(table(["Bagian", "Fungsi"], [
    ["<code class='inline'>double _totalPendapatan;</code>", "Data sensitif dibuat private."],
    ["<code class='inline'>double get cekPendapatan =&gt; _totalPendapatan;</code>", "Hanya bisa dibaca, tidak bisa diubah langsung."],
    ["<code class='inline'>set bayarTagihan(double nominal)</code>", "Setter menambah pendapatan, bukan menimpa."],
    ["<code class='inline'>_totalPendapatan += nominal;</code>", "Akumulasi pembayaran."],
    ["<code class='inline'>if (nominal &gt; 0)</code>", "Menolak nominal nol atau negatif."],
]))
add(note("Setter tidak harus mengganti nilai; bisa juga menambah seperti <code class='inline'>+=</code>. Inilah kekuatan encapsulation: aturan bisnis dikumpulkan di satu tempat.", "key", "Nilai plus"))

add(h3("4.3 E-3.dart &mdash; inheritance (extends)"))
add(code(r"""
class PegawaiRS {
  String nama;
  String idPegawai;

  PegawaiRS(this.nama, this.idPegawai);

  void info() => print("Pegawai : $nama (ID : $idPegawai)");
}

class Dokter extends PegawaiRS {
  String spesialisasi;

  Dokter(super.nama, super.idPegawai, this.spesialisasi);
}

class Perawat extends PegawaiRS {
  String shiftJaga;

  Perawat(super.nama, super.idPegawai, this.shiftJaga);
}

void main() {
  var dokter1 = Dokter("Budi", "D-1", "Penyakit Dalam");
  dokter1.info();

  var perawat1 = Perawat("Siti", "P-1", "Siang");
  perawat1.info();
}
""", "E-3.dart"))
add(table(["Bagian", "Fungsi"], [
    ["<code class='inline'>class PegawaiRS</code>", "Superclass / class induk."],
    ["<code class='inline'>class Dokter extends PegawaiRS</code>", "Subclass mewarisi semua field dan method induk."],
    ["<code class='inline'>Dokter(super.nama, super.idPegawai, this.spesialisasi)</code>", "Memanggil constructor induk lewat <code class='inline'>super</code>, lalu mengisi field sendiri."],
    ["<code class='inline'>dokter1.info()</code>", "Method <code class='inline'>info()</code> diwarisi dari induk."],
]))
add(note("Inheritance = <b>is-a</b> (Dokter <i>adalah</i> Pegawai). Gunakan extends hanya jika hubungannya benar-benar seperti itu. Jika hanya &ldquo;memiliki&rdquo;, gunakan composition.", "key", "Bedakan"))

add(h3("4.4 E-4.dart &mdash; polymorphism (@override)"))
add(code(r"""
class PegawaiRS {
  String nama;

  PegawaiRS(this.nama);
  void bekerja() => print("$nama melakukan tugas rumah sakit");
}

class Dokter extends PegawaiRS {
  String spesialisasi;

  Dokter(super.nama, this.spesialisasi);

  @override
  void bekerja() {
    print("Dokter $nama sedang memeriksa pasien di poli $spesialisasi");
  }
}

class Perawat extends PegawaiRS {
  Perawat(super.nama);

  @override
  void bekerja() {
    print("Perawat $nama sedang berkeliling mengecek infus pasien");
  }
}

void main() {
  var dokter1 = Dokter("Budi", "Saraf");
  dokter1.bekerja();

  var perawat1 = Perawat("Siti");
  perawat1.bekerja();
}
""", "E-4.dart"))
add(table(["Bagian", "Fungsi"], [
    ["<code class='inline'>void bekerja()</code> di induk", "Method default."],
    ["<code class='inline'>@override</code>", "Menandai bahwa method menimpa versi induk."],
    ["<code class='inline'>Dokter ... bekerja()</code>", "Versi khusus dokter."],
    ["<code class='inline'>Perawat ... bekerja()</code>", "Versi khusus perawat."],
    ["<code class='inline'>dokter1.bekerja()</code>", "Yang dipanggil adalah versi sesuai tipe object."],
]))
add(note("Polymorphism = satu nama method, banyak perilaku. Kuncinya: <code class='inline'>@override</code> + nama method sama + parameter sama. Tanpa <code class='inline'>@override</code> pun bisa jalan, tetapi penanda ini membuat maksud kode jelas dan error lebih mudah dideteksi.", "tip", "Hafal"))

add(h3("4.5 E-5.dart &mdash; composition (has-a)"))
add(code(r"""
class Pasien {
  String nama;

  Pasien(this.nama);
}

class Ruangtunggu {
  String namaRuang;

  List<Pasien> daftarAntean = [];

  Ruangtunggu(this.namaRuang);

  void tambahPasien(Pasien pasienBaru) {
    daftarAntean.add(pasienBaru);

    print("Pasien ${pasienBaru.nama}, masuk ke antrean $namaRuang.");
  }
}

void main() {
  var pasien1 = Pasien("Caca");
  var pasien2 = Pasien("Doni");

  var poliGigi = Ruangtunggu("Poli Gigi");

  poliGigi.tambahPasien(pasien1);
  poliGigi.tambahPasien(pasien2);
}
""", "E-5.dart"))
add(table(["Bagian", "Fungsi"], [
    ["<code class='inline'>List&lt;Pasien&gt; daftarAntean = [];</code>", "Ruang tunggu <b>memiliki</b> daftar pasien."],
    ["<code class='inline'>void tambahPasien(Pasien pasienBaru)</code>", "Menerima object Pasien, bukan mewarisinya."],
    ["<code class='inline'>daftarAntean.add(pasienBaru);</code>", "Menyimpan object ke list milik Ruangtunggu."],
]))
add(note("Composition = <b>has-a</b> (RuangTunggu <i>memiliki</i> Pasien). Ini lebih fleksibel daripada inheritance karena class tidak terikat hierarki.", "key", "Bedakan"))

add(h3("4.6 E-6.dart &mdash; composition + late"))
add(code(r"""
class LogRekamMedis {
  void catat() => print("Menulis Log perkembangan detak jantung pasien");
}

class KamarInap {
  String nomorKamar;

  late LogRekamMedis logHarian;

  KamarInap(this.nomorKamar) {
    logHarian = LogRekamMedis();

    print("Kamar $nomorKamar diaktifkan. Buku rekam medis otomatis dibuat");
  }

  void kunjunganDokter() {
    print("\nDokter mengunjungi kamar $nomorKamar");
    logHarian.catat();
  }
}

void main() {
  var kamar202 = KamarInap("202");

  kamar202.kunjunganDokter();
}
""", "E-6.dart"))
add(table(["Bagian", "Fungsi"], [
    ["<code class='inline'>late LogRekamMedis logHarian;</code>", "Field object yang diinisialisasi belakangan, di dalam constructor."],
    ["<code class='inline'>logHarian = LogRekamMedis();</code>", "Membuat object pendukung saat kamar dibuat."],
    ["<code class='inline'>logHarian.catat()</code>", "Memakai object pendukung di method lain."],
]))
add(note("<code class='inline'>late</code> berguna jika nilai baru bisa diisi setelah deklarasi, misalnya di <code class='inline'>initState()</code> atau constructor. Jangan pakai <code class='inline'>late</code> jika field bisa langsung diisi.", "warn", "Hati-hati"))

add(h3("4.7 ta.dart &mdash; TA CepatKirim (inheritance + polymorphism + list + menu)"))
add(code(r"""
import 'dart:io';

class Paket {
  String namaPengirim;
  String tujuan;
  double beratKg;

  Paket(this.namaPengirim, this.tujuan, this.beratKg);

  hitungOngkir() => 0;
}

class PaketReguler extends Paket {
  PaketReguler(super.namaPengirim, super.tujuan, super.beratKg);
  @override
  hitungOngkir() {
    return beratKg * 10000;
  }
}

class PaketKilat extends Paket {
  PaketKilat(super.namaPengirim, super.tujuan, super.beratKg);
  @override
  hitungOngkir() {
    return (beratKg * 15000) + 5000;
  }
}

class AgenEkspedisi {
  List<Paket> daftarPaket = [];

  double _totalPendapatan = 0;

  double get cekPendapatan => _totalPendapatan;

  void terimaPaket(Paket p) {
    daftarPaket.add(p);
    _totalPendapatan += p.hitungOngkir();

    print("Paket tujuan ${p.tujuan} berhasil diterima agen");
  }
}

void main() {
  var agenPusat = AgenEkspedisi();

  while (true) {
    print("\n=== AGEN EKSPEDISI CEPATKIRIM ===");
    print("1. Terima Paket Baru");
    print("2. Lihat Semua Paket");
    print("3. Cek Total Pendapatan Agen");
    print("4. Keluar");
    stdout.write("Pilih menu (1-4): ");

    String pilihan = stdin.readLineSync() ?? "";

    if (pilihan == "1") {
      stdout.write("Nama Pengirim: ");
      String nama = stdin.readLineSync() ?? "";
      stdout.write("Tujuan: ");
      String tujuan = stdin.readLineSync() ?? "";
      stdout.write("Berat (Kg): ");
      double berat = double.parse(stdin.readLineSync() ?? "0");
      stdout.write("Jenis Layanan (1: Reguler, 2: Kilat): ");
      String jenis = stdin.readLineSync() ?? "";

      if (jenis == "1") {
        var p = PaketReguler(nama, tujuan, berat);
        agenPusat.terimaPaket(p);
      } else if (jenis == "2") {
        var p = PaketKilat(nama, tujuan, berat);
        agenPusat.terimaPaket(p);
      } else {
        print("Pilihan layanan tidak valid!");
      }
    } else if (pilihan == "2") {
      print("\n--- DAFTAR PAKET MASUK ---");
      for (var p in agenPusat.daftarPaket) {
        print("Pengirim: ${p.namaPengirim}, Tujuan: ${p.tujuan}");
      }
    } else if (pilihan == "3") {
      print("\nTotal Pendapatan: Rp ${agenPusat.cekPendapatan}");
    } else if (pilihan == "4") {
      print("Menutup sistem... Terima kasih!");
      break;
    } else {
      print("Menu tidak tersedia!");
    }
  }
}
""", "ta.dart (Tugas Akhir Modul 4)"))
add(table(["Bagian", "Konsep", "Fungsi"], [
    ["<code class='inline'>class Paket</code>", "Inheritance", "Class dasar dengan method <code class='inline'>hitungOngkir()</code>."],
    ["<code class='inline'>PaketReguler extends Paket</code>", "Inheritance", "Turunan dengan tarif Rp10.000/kg."],
    ["<code class='inline'>PaketKilat extends Paket</code>", "Inheritance", "Turunan dengan tarif Rp15.000/kg + Rp5.000."],
    ["<code class='inline'>@override hitungOngkir()</code>", "Polymorphism", "Setiap turunan punya rumus sendiri."],
    ["<code class='inline'>List&lt;Paket&gt; daftarPaket</code>", "Polymorphism", "List bertipe induk bisa menampung semua turunan."],
    ["<code class='inline'>double _totalPendapatan</code>", "Encapsulation", "Data private."],
    ["<code class='inline'>double get cekPendapatan</code>", "Encapsulation", "Getter untuk membaca total."],
    ["<code class='inline'>agenPusat.terimaPaket(p)</code>", "Composition", "Agen memiliki daftar paket."],
    ["<code class='inline'>while (true)</code> + <code class='inline'>break</code>", "Control flow", "Menu berulang sampai pilihan 4."],
    ["<code class='inline'>stdin.readLineSync() ?? ''</code>", "Null safety", "Input null diganti string kosong."],
    ["<code class='inline'>double.parse(...)</code>", "Konversi", "String ke double untuk berat."],
]))
add(note("Perhatikan: <code class='inline'>daftarPaket</code> bertipe <code class='inline'>List&lt;Paket&gt;</code>, tetapi bisa diisi <code class='inline'>PaketReguler</code> dan <code class='inline'>PaketKilat</code>. Saat loop, <code class='inline'>p.hitungOngkir()</code> otomatis memanggil versi yang benar. Itulah polymorphism.", "key", "Inti TA"))

add(h3("Pola wajib hafal Modul 4"))
add(table(["Kebutuhan", "Bentuk kode"], [
    ["Field private", "<code class='inline'>int _umur;</code>"],
    ["Getter", "<code class='inline'>int get umur =&gt; _umur;</code>"],
    ["Setter + validasi", "<code class='inline'>set umur(int v) { if (v &gt;= 0) _umur = v; }</code>"],
    ["Inheritance", "<code class='inline'>class Anak extends Induk {}</code>"],
    ["Panggil constructor induk", "<code class='inline'>Anak(super.a, super.b);</code>"],
    ["Override", "<code class='inline'>@override void method() {}</code>"],
    ["Composition", "<code class='inline'>late Objek lain;</code> atau <code class='inline'>List&lt;Objek&gt; data = [];</code>"],
    ["Menu loop", "<code class='inline'>while (true) { ... if (pilih == '4') break; }</code>"],
]))
add("</section>")

# ============================ MODUL 6 ============================
add(r"""
<section class="module">
<div class="module-head">
  <div class="kicker">Modul 06</div>
  <h2>Flutter Dasar</h2>
  <div class="desc">Dari CLI ke aplikasi mobile. Fokus: StatelessWidget, StatefulWidget, state, dan setState.</div>
  <div class="tags"><span class="tag">MaterialApp</span><span class="tag">Scaffold</span><span class="tag">Stateless</span><span class="tag">Stateful</span><span class="tag">setState</span><span class="tag">ternary</span></div>
</div>
""")
add(h3("Urutan pembuatan Modul 6"))
add(r"""
<ol class="steps">
<li>Buat proyek: <code class="inline">flutter create nama_project</code>.</li>
<li>Buka <code class="inline">lib/main.dart</code>, tulis <code class="inline">import 'package:flutter/material.dart';</code>.</li>
<li>Buat <code class="inline">void main() =&gt; runApp(const MyApp());</code>.</li>
<li>Buat <code class="inline">MyApp</code> (StatelessWidget) yang mengembalikan <code class="inline">MaterialApp</code>.</li>
<li>Tentukan <code class="inline">home</code>: widget halaman pertama.</li>
<li>Di halaman, buat <code class="inline">Scaffold</code> + <code class="inline">AppBar</code> + <code class="inline">body</code>.</li>
<li>Jika data berubah: ubah widget menjadi <code class="inline">StatefulWidget</code> + <code class="inline">State</code>.</li>
<li>Bungkus perubahan data dengan <code class="inline">setState(() { ... });</code>.</li>
<li>Hubungkan tombol dengan <code class="inline">onPressed</code>.</li>
</ol>
""")
add(note("Perbedaan kunci: <b>StatelessWidget</b> = tampilan statis, tidak punya state yang berubah. <b>StatefulWidget</b> = punya state, bisa berubah dan dirender ulang lewat <code class='inline'>setState()</code>.", "key", "Hafal"))

add(h3("6.1 E-1.dart / main.dart &mdash; StatelessWidget + Card"))
add(code(r"""
import 'package:flutter/material.dart';

void main() {
  runApp(
    const MaterialApp(
      debugShowCheckedModeBanner: false,
      home: KasusCitizenCard(
        namaWarga: 'Asep Ridwan',
        nik: '12344566789086',
        wilayah: 'coblong, kota bandung',
      ),
    ),
  );
}

class KasusCitizenCard extends StatelessWidget {
  final String namaWarga;
  final String nik;
  final String wilayah;

  const KasusCitizenCard({
    super.key,
    required this.namaWarga,
    required this.nik,
    required this.wilayah,
  });

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Kasus 1: Kartu Warga Cerdas'),
        backgroundColor: Colors.indigo,
        foregroundColor: Colors.white,
      ),
      body: Center(
        child: Card(
          elevation: 4,
          margin: const EdgeInsets.all(16.0),
          child: Padding(
            padding: const EdgeInsets.all(20.0),
            child: Column(
              mainAxisSize: MainAxisSize.min,
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                const Text(
                  'KARTU IDENTITAS WARGA CERDAS',
                  style: TextStyle(
                    fontWeight: FontWeight.bold,
                    fontSize: 16.0,
                    color: Colors.indigo,
                  ),
                ),
                const Divider(thickness: 1.5),
                const SizedBox(height: 10),
                Text('Nama Lengkap: $namaWarga'),
                Text('NIK: $nik'),
                Text('Wilayah Dom.: $wilayah'),
              ],
            ),
          ),
        ),
      ),
    );
  }
}
""", "E-1.dart (identik dengan main.dart)"))
add(table(["Bagian", "Fungsi"], [
    ["<code class='inline'>runApp(...)</code>", "Menjalankan aplikasi."],
    ["<code class='inline'>MaterialApp</code>", "Membungkus aplikasi dengan tema Material."],
    ["<code class='inline'>home: KasusCitizenCard(...)</code>", "Menentukan halaman pertama sekaligus mengirim data lewat constructor."],
    ["<code class='inline'>final String namaWarga;</code>", "Data tetap; tidak berubah selama widget hidup."],
    ["<code class='inline'>const KasusCitizenCard({required ...})</code>", "Constructor const + named parameter."],
    ["<code class='inline'>build(BuildContext context)</code>", "Wajib ada; mengembalikan widget tree."],
    ["<code class='inline'>Scaffold</code>", "Kerangka halaman."],
    ["<code class='inline'>AppBar</code>", "Judul dan warna atas."],
    ["<code class='inline'>Center &gt; Card &gt; Padding &gt; Column</code>", "Susunan: tengah &rarr; kartu &rarr; jarak &rarr; vertikal."],
    ["<code class='inline'>mainAxisSize: MainAxisSize.min</code>", "Column hanya setinggi isinya, tidak memenuhi layar."],
    ["<code class='inline'>crossAxisAlignment: CrossAxisAlignment.start</code>", "Isi Column rata kiri."],
    ["<code class='inline'>Divider</code> / <code class='inline'>SizedBox</code>", "Garis pemisah / jarak vertikal."],
]))
add(note("StatelessWidget cocok untuk <b>kartu identitas, profil, detail produk</b> yang datanya tidak berubah. Jika data berubah karena interaksi, gunakan StatefulWidget.", "tip", "Kapan pakai"))

add(h3("6.2 E-2.dart &mdash; StatefulWidget + counter + setState"))
add(code(r"""
class Kasus2PassengerCounterState extends State<Kasus2PassengerCounter> {
  int jumlahPenumpang = 0;
  final int kapasitasMaksimal = 15;

  void _tambahPenumpang() {
    setState(() {
      if (jumlahPenumpang < kapasitasMaksimal) {
        jumlahPenumpang++;
      }
    });
  }

  void _kurangPenumpang() {
    setState(() {
      if (jumlahPenumpang > 0) {
        jumlahPenumpang--;
      }
    });
  }

  @override
  Widget build(BuildContext context) {
    bool isPenuh = jumlahPenumpang >= kapasitasMaksimal;

    return Scaffold(
      appBar: AppBar(title: const Text('Kasus 2: Counter Okupansi Halte')),
      body: Center(
        child: Column(
          mainAxisAlignment: MainAxisAlignment.center,
          children: [
            Text('$jumlahPenumpang / $kapasitasMaksimal',
                style: TextStyle(
                  fontSize: 36,
                  fontWeight: FontWeight.bold,
                  color: isPenuh ? Colors.red : Colors.indigo,
                )),
            if (isPenuh)
              const Text('PERINGATAN: Halte Penuh!',
                  style: TextStyle(color: Colors.red)),
            Row(
              mainAxisAlignment: MainAxisAlignment.center,
              children: [
                ElevatedButton.icon(
                  onPressed: _kurangPenumpang,
                  icon: const Icon(Icons.remove),
                  label: const Text('Keluar'),
                ),
                const SizedBox(width: 15),
                ElevatedButton.icon(
                  onPressed: _tambahPenumpang,
                  icon: const Icon(Icons.add),
                  label: const Text('Masuk'),
                ),
              ],
            ),
          ],
        ),
      ),
    );
  }
}
""", "E-2.dart (bagian state & build)"))
add(table(["Bagian", "Fungsi"], [
    ["<code class='inline'>extends StatefulWidget</code>", "Widget yang punya state."],
    ["<code class='inline'>createState() =&gt; Kasus2PassengerCounterState()</code>", "Menghubungkan widget dengan class State."],
    ["<code class='inline'>extends State&lt;Kasus2PassengerCounter&gt;</code>", "Tempat menyimpan data yang berubah."],
    ["<code class='inline'>int jumlahPenumpang = 0;</code>", "State awal."],
    ["<code class='inline'>setState(() { jumlahPenumpang++; })</code>", "Mengubah state + memicu rebuild."],
    ["<code class='inline'>if (jumlahPenumpang &lt; kapasitasMaksimal)</code>", "Membatasi agar tidak melebihi kapasitas."],
    ["<code class='inline'>bool isPenuh = ...</code>", "Variabel turunan untuk kondisi tampilan."],
    ["<code class='inline'>isPenuh ? Colors.red : Colors.indigo</code>", "Ternary untuk warna."],
    ["<code class='inline'>if (isPenuh) Text(...)</code>", "Widget kondisional: hanya muncul jika penuh."],
    ["<code class='inline'>onPressed: _tambahPenumpang</code>", "Menghubungkan tombol ke fungsi."],
]))
add(note("<b>Tanpa setState, data berubah tetapi layar tidak.</b> Ini error konsep paling sering saat live coding. Setiap perubahan state yang harus terlihat di layar wajib dibungkus <code class='inline'>setState()</code>.", "warn", "Jebakan utama"))

add(h3("6.3 E-3.dart &mdash; bool state + ternary"))
add(code(r"""
class _Kasus3SmartPjuState extends State<Kasus3SmartPju> {
  bool _isLampuNyala = false;

  void _toggleSaklar() {
    setState(() {
      _isLampuNyala = true;
    });
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Kasus 3 : Saklar Smart PJU')),
      body: Center(
        child: Column(
          mainAxisAlignment: MainAxisAlignment.center,
          children: [
            Icon(
              _isLampuNyala ? Icons.lightbulb : Icons.lightbulb_outline,
              color: _isLampuNyala ? Colors.amber : Colors.grey,
            ),
            const SizedBox(height: 20),
            Text(
              _isLampuNyala ? 'Lampu Jalan : Menyala' : 'Lampu Jalan : Padam',
              style: const TextStyle(fontSize: 18, fontWeight: FontWeight.bold),
            ),
            const SizedBox(height: 24),
            ElevatedButton(
              onPressed: _toggleSaklar,
              style: ElevatedButton.styleFrom(
                backgroundColor: _isLampuNyala ? Colors.redAccent : Colors.grey,
                foregroundColor: Colors.white,
              ),
              child: Text(_isLampuNyala ? 'Matikan Lampu' : 'Nyalakan Lampu'),
            ),
          ],
        ),
      ),
    );
  }
}
""", "E-3.dart (bagian state & build)"))
add(table(["Bagian", "Fungsi"], [
    ["<code class='inline'>bool _isLampuNyala = false;</code>", "State boolean: padam secara default."],
    ["<code class='inline'>_isLampuNyala ? ... : ...</code>", "Ternary memilih ikon, warna, teks, dan label tombol."],
    ["<code class='inline'>setState(() { _isLampuNyala = true; })</code>", "Mengubah state."],
]))
add(note("<b>Ada bug logika di file ini:</b> <code class='inline'>_toggleSaklar()</code> selalu mengisi <code class='inline'>true</code>, jadi lampu tidak bisa dimatikan. Perbaikan yang benar: <code class='inline'>_isLampuNyala = !_isLampuNyala;</code>. Saat ujian, tunjukkan kesadaran akan bug ini.", "warn", "Temuan penting"))

add(h3("6.4 E-4.dart &mdash; String state + pilihan layanan"))
add(code(r"""
class _Kasus4PilihanLayananState extends State<Kasus4PilihanLayanan> {
  String _layananTerpilih = 'Belum Ada Layanan Dipilih';

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Kasus 4: Pilihan Layanan Publik')),
      body: Center(
        child: Padding(
          padding: const EdgeInsets.all(20.0),
          child: Column(
            mainAxisAlignment: MainAxisAlignment.center,
            children: [
              const Text('Silakan Pilih Layanan Loket:'),
              const SizedBox(height: 20),
              SizedBox(
                width: 250,
                child: ElevatedButton.icon(
                  onPressed: () {
                    setState(() {
                      _layananTerpilih = 'Layanan KTP Digital';
                    });
                  },
                  icon: const Icon(Icons.badge),
                  label: const Text('Layanan KTP Digital'),
                ),
              ),
              const SizedBox(height: 12),
              SizedBox(
                width: 250,
                child: ElevatedButton.icon(
                  onPressed: () {
                    setState(() {
                      _layananTerpilih = 'Layanan Kartu Keluarga';
                    });
                  },
                  icon: const Icon(Icons.family_restroom),
                  label: const Text('Layanan Kartu Keluarga'),
                ),
              ),
              const Divider(height: 40),
              const Text('Layanan Terpilih Saat Ini:'),
              const SizedBox(height: 8),
              Text(
                _layananTerpilih,
                style: const TextStyle(
                  fontSize: 18,
                  fontWeight: FontWeight.bold,
                  color: Colors.indigo,
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }
}
""", "E-4.dart (bagian state & build)"))
add(table(["Bagian", "Fungsi"], [
    ["<code class='inline'>String _layananTerpilih = 'Belum Ada...';</code>", "State teks awal."],
    ["<code class='inline'>setState(() { _layananTerpilih = '...'; })</code>", "Mengganti teks saat tombol ditekan."],
    ["<code class='inline'>Text(_layananTerpilih)</code>", "Menampilkan state terbaru."],
    ["<code class='inline'>SizedBox(width: 250)</code>", "Membatasi lebar tombol agar rapi."],
]))
add(note("Pola ini adalah dasar <b>selection / pilihan</b>: satu variabel state, beberapa tombol yang mengubahnya, satu area yang menampilkan nilainya. Sering keluar sebagai soal &ldquo;pilih layanan&rdquo;, &ldquo;pilih kategori&rdquo;, atau &ldquo;pilih metode pembayaran&rdquo;.", "tip", "Pola"))

add(h3("6.5 pekan6_ta.dart &mdash; kerangka TA yang belum lengkap"))
add(code(r"""
import 'package:flutter/material.dart';

void main() {
  runApp(
    const MaterialApp(debugShowCheckedModeBanner: false, home: TamanWisata()),
  );
}

class TamanWisata extends StatefulWidget {}
""", "pekan6_ta.dart (kondisi file)"))
add(note("File ini <b>belum bisa dijalankan</b> karena <code class='inline'>StatefulWidget</code> wajib punya <code class='inline'>createState()</code> dan class <code class='inline'>State</code> dengan <code class='inline'>build()</code>. Jika diminta melengkapi, tambahkan:<br><code class='inline'>@override State&lt;TamanWisata&gt; createState() =&gt; _TamanWisataState();</code><br>lalu buat <code class='inline'>class _TamanWisataState extends State&lt;TamanWisata&gt; { @override Widget build(...) { ... } }</code>.", "warn", "Perbaikan"))

add(h3("Pola wajib hafal Modul 6"))
add(table(["Kebutuhan", "Bentuk kode"], [
    ["Stateless", "<code class='inline'>class X extends StatelessWidget { @override Widget build(...) {} }</code>"],
    ["Stateful", "<code class='inline'>class X extends StatefulWidget { @override State&lt;X&gt; createState() =&gt; _XState(); }</code>"],
    ["State", "<code class='inline'>class _XState extends State&lt;X&gt; { ... }</code>"],
    ["Ubah state", "<code class='inline'>setState(() { nilai++; });</code>"],
    ["Tombol", "<code class='inline'>ElevatedButton(onPressed: fungsi, child: Text('...'))</code>"],
    ["Teks dinamis", "<code class='inline'>Text('$nilai')</code>"],
    ["Kondisi tampilan", "<code class='inline'>kondisi ? WidgetA() : WidgetB()</code>"],
    ["Widget muncul/kondisional", "<code class='inline'>if (kondisi) Widget()</code> di dalam list children"],
]))
add("</section>")

# ============================ MODUL 7 ============================
add(r"""
<section class="module">
<div class="module-head">
  <div class="kicker">Modul 07</div>
  <h2>Layout &amp; Styling</h2>
  <div class="desc">Menyusun tampilan: Container, BoxDecoration, Row/Column, Expanded, Stack/Positioned, dan scroll.</div>
  <div class="tags"><span class="tag">Container</span><span class="tag">BoxDecoration</span><span class="tag">Row</span><span class="tag">Column</span><span class="tag">Expanded</span><span class="tag">Stack</span><span class="tag">Positioned</span></div>
</div>
""")
add(h3("Urutan pembuatan Modul 7"))
add(r"""
<ol class="steps">
<li>Buat <code class="inline">Scaffold</code> dengan <code class="inline">AppBar</code>.</li>
<li>Bungkus isi dengan <code class="inline">SingleChildScrollView</code> agar tidak overflow.</li>
<li>Susun bagian utama dengan <code class="inline">Column</code>.</li>
<li>Untuk setiap kartu, gunakan <code class="inline">Container</code> + <code class="inline">BoxDecoration</code>.</li>
<li>Untuk baris horizontal, gunakan <code class="inline">Row</code>; beri <code class="inline">Expanded</code> pada anak yang boleh melebar.</li>
<li>Untuk badge yang menimpa gambar, gunakan <code class="inline">Stack</code> + <code class="inline">Positioned</code>.</li>
<li>Beri jarak dengan <code class="inline">SizedBox</code> atau <code class="inline">padding</code>.</li>
</ol>
""")
add(note("Rumus anti-overflow: <b>Column/Row + Expanded</b> untuk isi yang panjang, <b>SingleChildScrollView</b> untuk halaman yang tinggi, dan <b>ClipRRect</b> untuk gambar yang sudutnya membulat.", "key", "Anti-overflow"))

add(h3("7.1 tugas_praktikum/main.dart &mdash; kartu header + status bar"))
add(code(r"""
Widget buildHeaderCard() {
  return Container(
    width: double.infinity,
    padding: EdgeInsets.all(16.0),
    decoration: BoxDecoration(
      borderRadius: BorderRadius.circular(14.0),
      gradient: LinearGradient(
        begin: Alignment.topLeft,
        end: Alignment.bottomRight,
        colors: [Colors.blue.shade900, Colors.blue.shade600],
      ),
      boxShadow: [
        BoxShadow(color: Colors.black26, blurRadius: 6, offset: Offset(0, 3)),
      ],
    ),
    child: Row(
      crossAxisAlignment: CrossAxisAlignment.center,
      children: [
        Icon(Icons.directions_bus, color: Colors.white, size: 32),
        SizedBox(width: 12),
        Text('Terminal Kota Bandung',
            style: TextStyle(color: Colors.white, fontSize: 16)),
      ],
    ),
  );
}

Widget buildStatusBar() {
  return Container(
    padding: EdgeInsets.all(12),
    decoration: BoxDecoration(
      color: Colors.white,
      borderRadius: BorderRadius.circular(8),
      border: Border.all(color: Colors.grey.shade300),
    ),
    child: Row(
      children: [
        Icon(Icons.access_time, color: Colors.orange),
        SizedBox(width: 8),
        Text('Operasional: 05.00 - 23.00'),
        Spacer(),
        Container(
          padding: EdgeInsets.symmetric(horizontal: 8, vertical: 4),
          decoration: BoxDecoration(
            color: Colors.green.shade100,
            borderRadius: BorderRadius.circular(6),
          ),
          child: Text('LANCAR', style: TextStyle(color: Colors.green.shade900)),
        ),
      ],
    ),
  );
}
""", "Soal 1 & 2 &mdash; header dan status"))
add(table(["Widget / properti", "Fungsi"], [
    ["<code class='inline'>width: double.infinity</code>", "Lebar memenuhi layar."],
    ["<code class='inline'>padding: EdgeInsets.all(16)</code>", "Jarak dalam di semua sisi."],
    ["<code class='inline'>BoxDecoration</code>", "Wadah dekorasi: warna, gradient, border, radius, shadow."],
    ["<code class='inline'>BorderRadius.circular(14)</code>", "Sudut membulat."],
    ["<code class='inline'>LinearGradient</code>", "Gradasi dua warna atau lebih."],
    ["<code class='inline'>BoxShadow</code>", "Bayangan kartu."],
    ["<code class='inline'>Row</code>", "Menyusun anak secara horizontal."],
    ["<code class='inline'>Spacer()</code>", "Mendorong widget berikutnya ke kanan."],
    ["<code class='inline'>EdgeInsets.symmetric(horizontal: 8, vertical: 4)</code>", "Padding kiri-kanan 8, atas-bawah 4."],
]))

add(h3("7.2 tugas_praktikum/main.dart &mdash; grid armada + Stack banner"))
add(code(r"""
Widget buildArmadaGrid() {
  return Row(
    children: [
      Expanded(
        flex: 3,
        child: Container(
          padding: EdgeInsets.all(12),
          decoration: BoxDecoration(
            color: Colors.teal.shade50,
            borderRadius: BorderRadius.circular(8),
          ),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Row(
                mainAxisAlignment: MainAxisAlignment.spaceBetween,
                children: [
                  Icon(Icons.directions_bus, color: Colors.teal),
                  Text('60% KAPASITAS',
                      style: TextStyle(fontSize: 9, color: Colors.teal)),
                ],
              ),
              SizedBox(height: 8),
              Text('18 Bus Utama',
                  style: TextStyle(fontWeight: FontWeight.bold)),
            ],
          ),
        ),
      ),
      SizedBox(width: 12),
      Expanded(
        flex: 2,
        child: Container(
          padding: EdgeInsets.all(12),
          decoration: BoxDecoration(
            color: Colors.indigo.shade50,
            borderRadius: BorderRadius.circular(8),
          ),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Row(
                mainAxisAlignment: MainAxisAlignment.spaceBetween,
                children: [
                  Icon(Icons.tram, color: Colors.indigo),
                  Text('40%', style: TextStyle(fontSize: 9, color: Colors.indigo)),
                ],
              ),
              SizedBox(height: 8),
              Text('6 LRT Feeder',
                  style: TextStyle(fontWeight: FontWeight.bold)),
            ],
          ),
        ),
      ),
    ],
  );
}

Widget buildFotoBannerStack() {
  return Stack(
    clipBehavior: Clip.none,
    children: [
      Container(
        decoration: BoxDecoration(
          color: Colors.white,
          borderRadius: BorderRadius.circular(12),
          boxShadow: [
            BoxShadow(color: Colors.black12, blurRadius: 6, offset: Offset(0, 3)),
          ],
        ),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            ClipRRect(
              borderRadius: BorderRadius.vertical(top: Radius.circular(12)),
              child: Image.asset(
                'assets/images/terminal.png',
                height: 130,
                width: double.infinity,
                fit: BoxFit.cover,
                errorBuilder: (context, error, stackTrace) {
                  return Container(
                    height: 130,
                    color: Colors.blueGrey[200],
                    child: Center(
                      child: Icon(Icons.image, size: 40, color: Colors.blueGrey),
                    ),
                  );
                },
              ),
            ),
            Padding(
              padding: EdgeInsets.all(12),
              child: Text('Pemantauan kamera telemetri dan CCTV halte cerdas '
                  'beroperasi 24 jam untuk keselamatan publik.'),
            ),
          ],
        ),
      ),
      Positioned(
        top: 10,
        right: 10,
        child: Container(
          padding: EdgeInsets.symmetric(horizontal: 8, vertical: 4),
          decoration: BoxDecoration(
            color: Colors.red[700],
            borderRadius: BorderRadius.circular(6),
          ),
          child: Text('LIVE CCTV',
              style: TextStyle(
                  color: Colors.white,
                  fontSize: 9,
                  fontWeight: FontWeight.bold)),
        ),
      ),
    ],
  );
}
""", "Soal 3 & 4 &mdash; proporsi 60:40 dan badge overlay"))
add(table(["Widget / properti", "Fungsi"], [
    ["<code class='inline'>Expanded(flex: 3)</code> / <code class='inline'>flex: 2</code>", "Membagi lebar Row dengan perbandingan 3:2 (60%:40%)."],
    ["<code class='inline'>MainAxisAlignment.spaceBetween</code>", "Mendorong ikon ke kiri dan teks ke kanan."],
    ["<code class='inline'>Stack</code>", "Menumpuk widget: gambar di bawah, badge di atas."],
    ["<code class='inline'>Positioned(top: 10, right: 10)</code>", "Menempatkan badge dari sudut kanan atas."],
    ["<code class='inline'>clipBehavior: Clip.none</code>", "Membiarkan badge keluar dari batas Stack."],
    ["<code class='inline'>ClipRRect</code>", "Memotong sudut gambar agar mengikuti radius kartu."],
    ["<code class='inline'>Image.asset(..., fit: BoxFit.cover)</code>", "Gambar memenuhi area, boleh terpotong."],
    ["<code class='inline'>errorBuilder</code>", "Fallback jika aset gambar gagal dimuat."],
]))

add(h3("7.3 tes_akhir/main.dart &mdash; header darurat + banner + menu + footer"))
add(code(r"""
Widget buildHeaderDarurat() {
  return Container(
    width: double.infinity,
    padding: EdgeInsets.all(20),
    decoration: BoxDecoration(
      borderRadius: BorderRadius.circular(16),
      gradient: LinearGradient(
        begin: Alignment.topLeft,
        end: Alignment.bottomRight,
        colors: [Colors.red.shade900, Colors.red.shade600],
      ),
      boxShadow: [
        BoxShadow(color: Colors.black26, blurRadius: 8, offset: Offset(0, 4)),
      ],
    ),
    child: Row(
      children: [
        Icon(Icons.emergency, color: Colors.white, size: 44),
        SizedBox(width: 16),
        Expanded(
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Text('CALL CENTER SIAGA 112',
                  style: TextStyle(
                      color: Colors.white,
                      fontSize: 18,
                      fontWeight: FontWeight.bold)),
              SizedBox(height: 4),
              Text('Siaga 24 Jam Nonstop Kota Bandung',
                  style: TextStyle(color: Colors.white70, fontSize: 12)),
            ],
          ),
        ),
      ],
    ),
  );
}

Widget buildBannerStatusKota() {
  return Stack(
    clipBehavior: Clip.none,
    children: [
      Container(
        width: double.infinity,
        padding: EdgeInsets.all(16),
        decoration: BoxDecoration(
          color: Colors.amber.shade100,
          borderRadius: BorderRadius.circular(12),
        ),
        child: Row(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Icon(Icons.warning_amber_rounded,
                color: Colors.deepOrange, size: 28),
            SizedBox(width: 12),
            Expanded(
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text('Peringatan Cuaca Ekstrem',
                      style: TextStyle(
                          fontWeight: FontWeight.bold,
                          color: Colors.brown.shade800)),
                  SizedBox(height: 4),
                  Text('Potensi hujan lebat disertai petir di Bandung Raya '
                      'sampai pukul 20.00 WIB.'),
                ],
              ),
            ),
          ],
        ),
      ),
      Positioned(
        top: -10,
        right: 12,
        child: Container(
          padding: EdgeInsets.symmetric(horizontal: 10, vertical: 4),
          decoration: BoxDecoration(
            color: Colors.red.shade700,
            borderRadius: BorderRadius.circular(8),
          ),
          child: Text('SIAGA 1',
              style: TextStyle(
                  color: Colors.white,
                  fontSize: 10,
                  fontWeight: FontWeight.bold)),
        ),
      ),
    ],
  );
}
""", "Header darurat + banner status"))
add(code(r"""
Widget buildMenuLayanan() {
  return Column(
    crossAxisAlignment: CrossAxisAlignment.start,
    children: [
      Text('Layanan Utama Kedauratan',
          style: TextStyle(
              fontWeight: FontWeight.bold, color: Colors.blueGrey[800])),
      SizedBox(height: 12),
      Row(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Expanded(
            child: _kartuLayanan(
              icon: Icons.medical_services,
              judul: 'Ambulans 119',
              deskripsi: 'Medis Darurat',
              warna: Colors.teal,
            ),
          ),
          SizedBox(width: 12),
          Expanded(
            child: _kartuLayanan(
              icon: Icons.fire_truck,
              judul: 'Damkar 113',
              deskripsi: 'Evakuasi Bencana',
              warna: Colors.orange,
            ),
          ),
        ],
      ),
    ],
  );
}

Widget _kartuLayanan({
  required IconData icon,
  required String judul,
  required String deskripsi,
  required Color warna,
}) {
  return Container(
    padding: EdgeInsets.all(14),
    decoration: BoxDecoration(
      color: Colors.white,
      borderRadius: BorderRadius.circular(12),
      border: Border.all(color: warna.withValues(alpha: 0.4)),
      boxShadow: [
        BoxShadow(color: Colors.black12, blurRadius: 4, offset: Offset(0, 2)),
      ],
    ),
    child: Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        Icon(icon, color: warna, size: 28),
        SizedBox(height: 10),
        Text(judul,
            style: TextStyle(fontWeight: FontWeight.bold, fontSize: 13)),
        SizedBox(height: 2),
        Text(deskripsi,
            style: TextStyle(fontSize: 11, color: Colors.grey[700])),
      ],
    ),
  );
}
""", "Menu 2 kolom + kartu layanan"))
add(code(r"""
Widget buildFooterPosko() {
  return Container(
    width: double.infinity,
    padding: EdgeInsets.all(14),
    decoration: BoxDecoration(
      color: Colors.white,
      borderRadius: BorderRadius.circular(12),
      boxShadow: [
        BoxShadow(color: Colors.black12, blurRadius: 4, offset: Offset(0, 2)),
      ],
    ),
    child: Row(
      children: [
        Icon(Icons.location_on, color: Colors.red.shade700),
        SizedBox(width: 10),
        Expanded(
          child: Text('Posko: Command Center Balai Kota Bandung',
              style: TextStyle(fontSize: 12, color: Colors.blueGrey[800])),
        ),
        SizedBox(width: 8),
        ElevatedButton(
          onPressed: () {
            debugPrint('Warga memanggil call center 112');
          },
          style: ElevatedButton.styleFrom(
            backgroundColor: Colors.red.shade700,
            foregroundColor: Colors.white,
          ),
          child: Text('PANGGIL 112'),
        ),
      ],
    ),
  );
}
""", "Footer anti-overflow"))
add(table(["Widget / properti", "Fungsi"], [
    ["<code class='inline'>Expanded</code> di dalam Row", "Membuat teks mengisi sisa ruang dan mencegah tombol terdorong keluar."],
    ["<code class='inline'>Positioned(top: -10)</code>", "Badge naik keluar dari kartu; butuh <code class='inline'>Clip.none</code>."],
    ["<code class='inline'>_kartuLayanan({required ...})</code>", "Fungsi pembuat widget dengan parameter bernama; bisa dipakai berulang."],
    ["<code class='inline'>warna.withValues(alpha: 0.4)</code>", "Warna transparan untuk border."],
    ["<code class='inline'>debugPrint()</code>", "Cetak pesan debug tanpa mengganggu UI."],
]))
add(note("Saat diminta &ldquo;buat 2 kartu sejajar&rdquo;, jawabannya <b>Row + dua Expanded</b>. Saat diminta &ldquo;badge menimpa gambar&rdquo;, jawabannya <b>Stack + Positioned</b>. Saat diminta &ldquo;halaman bisa discroll&rdquo;, jawabannya <b>SingleChildScrollView</b>.", "key", "Rumus cepat"))

add(h3("Pola wajib hafal Modul 7"))
add(table(["Kebutuhan", "Bentuk kode"], [
    ["Kartu berwarna", "<code class='inline'>Container(padding: ..., decoration: BoxDecoration(...), child: ...)</code>"],
    ["Sudut bulat", "<code class='inline'>BorderRadius.circular(12)</code>"],
    ["Gradasi", "<code class='inline'>LinearGradient(colors: [warna1, warna2])</code>"],
    ["Bayangan", "<code class='inline'>BoxShadow(color: ..., blurRadius: ..., offset: ...)</code>"],
    ["Dua kolom sejajar", "<code class='inline'>Row(children: [Expanded(...), Expanded(...)])</code>"],
    ["Proporsi", "<code class='inline'>Expanded(flex: 3)</code> + <code class='inline'>Expanded(flex: 2)</code>"],
    ["Badge overlay", "<code class='inline'>Stack(clipBehavior: Clip.none, children: [..., Positioned(...)])</code>"],
    ["Gambar bulat", "<code class='inline'>ClipRRect(borderRadius: ..., child: Image.asset(...))</code>"],
    ["Scroll", "<code class='inline'>SingleChildScrollView(child: Column(...))</code>"],
]))
add("</section>")

# ============================ MODUL 8 ============================
add(r"""
<section class="module">
<div class="module-head">
  <div class="kicker">Modul 08</div>
  <h2>List, Grid &amp; Model</h2>
  <div class="desc">Menampilkan banyak data dari model: ListView.builder, GridView.builder, ListTile, dan ListView.separated.</div>
  <div class="tags"><span class="tag">model</span><span class="tag">mock data</span><span class="tag">ListView.builder</span><span class="tag">GridView.builder</span><span class="tag">ListTile</span><span class="tag">separated</span></div>
</div>
""")
add(h3("Urutan pembuatan Modul 8"))
add(r"""
<ol class="steps">
<li>Buat <b>model</b>: class dengan field <code class="inline">final</code> + constructor <code class="inline">required</code>.</li>
<li>Buat <b>data dummy</b>: <code class="inline">List&lt;Model&gt;</code> berisi beberapa object.</li>
<li>Buat <code class="inline">main.dart</code> + <code class="inline">MaterialApp</code> + tema.</li>
<li>Buat halaman utama dengan <code class="inline">Scaffold</code> + <code class="inline">SingleChildScrollView</code>.</li>
<li>Pecah halaman menjadi beberapa method: pencarian, grid menu, direktori, kontak.</li>
<li>Gunakan <code class="inline">ListView.builder</code> / <code class="inline">GridView.builder</code> untuk data berulang.</li>
<li>Bungkus item dengan <code class="inline">Card</code> + <code class="inline">ListTile</code> agar rapi.</li>
<li>Panggil semua method dari <code class="inline">build()</code> di dalam <code class="inline">Column</code>.</li>
</ol>
""")

add(h3("8.1 models/hospital_model.dart &mdash; model data"))
add(code(r"""
class HospitalModel {
  final String name;
  final String address;
  final int availableBeds;
  final bool isIgdOpen;
  final String emergencyPhone;

  HospitalModel({
    required this.name,
    required this.address,
    required this.availableBeds,
    required this.isIgdOpen,
    required this.emergencyPhone,
  });
}
""", "hospital_model.dart"))
add(table(["Bagian", "Fungsi"], [
    ["<code class='inline'>final</code>", "Nilai tidak diubah setelah object dibuat (immutable)."],
    ["<code class='inline'>required</code>", "Semua field wajib diisi saat membuat object."],
    ["<code class='inline'>bool isIgdOpen</code>", "Status boolean untuk menentukan warna dan badge."],
]))
add(note("Model = cetak biru data. Di Flutter, model tidak perlu method jika hanya menampung data. Jika butuh format tambahan, tambahkan getter (contoh: <code class='inline'>String get status =&gt; isIgdOpen ? 'BUKA' : 'TUTUP';</code>).", "tip", "Pola"))

add(h3("8.2 data/hospital_data.dart &mdash; mock data"))
add(code(r"""
import '../models/hospital_model.dart';

final List<HospitalModel> mockHospitals = [
  HospitalModel(
    name: 'RSUD Kota Bandung',
    address: 'Jl. Rumah Sakit No. 22',
    availableBeds: 14,
    isIgdOpen: true,
    emergencyPhone: '022-7811794',
  ),
  HospitalModel(
    name: 'RS Hasan Sadikin Bandung',
    address: 'Jl. Pasteur No. 38',
    availableBeds: 5,
    isIgdOpen: true,
    emergencyPhone: '022-2034953',
  ),
  HospitalModel(
    name: 'Puskesmas Pasirkaliki',
    address: 'Jl. Pasirkaliki No. 120',
    availableBeds: 0,
    isIgdOpen: false,
    emergencyPhone: '022-4203451',
  ),
  // ... 3 data lainnya mengikuti pola yang sama
];
""", "hospital_data.dart (diringkas)"))
add(table(["Bagian", "Fungsi"], [
    ["<code class='inline'>final List&lt;HospitalModel&gt; mockHospitals</code>", "List global yang bisa diakses dari halaman mana pun."],
    ["<code class='inline'>HospitalModel(...)</code>", "Membuat object data satu per satu."],
    ["<code class='inline'>import '../models/...'</code>", "Path relatif: keluar dari folder <code class='inline'>data</code>, masuk <code class='inline'>models</code>."],
]))
add(note("Urutan import penting: <b>model dulu, baru data</b>. Data tidak boleh mendefinisikan ulang class model. Jika terjadi error &ldquo;undefined class&rdquo;, cek path import relatifnya.", "warn", "Sering error"))

add(h3("8.3 main.dart &mdash; tema aplikasi"))
add(code(r"""
import 'package:flutter/material.dart';
import 'halaman_utama.dart';

void main() {
  runApp(MyApp());
}

class MyApp extends StatelessWidget {
  const MyApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Kesehatan Siaga Kota Bandung',
      debugShowCheckedModeBanner: false,
      theme: ThemeData(
        useMaterial3: true,
        fontFamily: 'Roboto',
        colorScheme: ColorScheme.fromSeed(
          seedColor: Colors.blue,
          brightness: Brightness.light,
        ),
      ),
      home: HalamanUtama(),
    );
  }
}
""", "main.dart"))
add(table(["Bagian", "Fungsi"], [
    ["<code class='inline'>useMaterial3: true</code>", "Mengaktifkan gaya Material 3."],
    ["<code class='inline'>ColorScheme.fromSeed(seedColor: Colors.blue)</code>", "Membuat palet warna turunan dari satu warna utama."],
    ["<code class='inline'>fontFamily: 'Roboto'</code>", "Mengatur font global (aset font harus ada di pubspec)."],
    ["<code class='inline'>home: HalamanUtama()</code>", "Halaman pertama yang ditampilkan."],
]))

add(h3("8.4 halaman_utama.dart &mdash; pencarian + kategori horizontal"))
add(code(r"""
Widget buildSearchAndCategoryBar() {
  final List<String> kategorilist = [
    'semua', 'RSUD Siaga', 'puskesmas', 'Klinik 24 jam', 'Apotek', 'Ambulance',
  ];

  return Column(
    crossAxisAlignment: CrossAxisAlignment.start,
    children: [
      Container(
        padding: EdgeInsets.symmetric(horizontal: 14),
        decoration: BoxDecoration(
          color: Colors.grey.shade100,
          borderRadius: BorderRadius.circular(12),
          border: Border.all(color: Colors.grey.shade300),
        ),
        child: Row(
          children: [
            Icon(Icons.search, color: Colors.grey.shade600),
            SizedBox(width: 10),
            Expanded(
              child: TextField(
                decoration: InputDecoration(
                  hintText: 'Cari fasilitas kesehatan di kota bandung',
                  border: InputBorder.none,
                ),
              ),
            ),
          ],
        ),
      ),
      SizedBox(height: 12),
      SizedBox(
        height: 38,
        child: ListView.builder(
          scrollDirection: Axis.horizontal,
          itemCount: kategorilist.length,
          itemBuilder: (BuildContext context, int index) {
            final bool isSelected = index == 0;
            return Container(
              margin: EdgeInsets.only(right: 8),
              padding: EdgeInsets.symmetric(horizontal: 16, vertical: 8),
              decoration: BoxDecoration(
                color: isSelected ? Colors.blue : Colors.white,
                borderRadius: BorderRadius.circular(20),
                border: Border.all(
                  color: isSelected ? Colors.blue : Colors.grey.shade300,
                ),
              ),
              child: Center(
                child: Text(
                  kategorilist[index],
                  style: TextStyle(
                    fontSize: 12,
                    fontWeight: isSelected ? FontWeight.bold : FontWeight.normal,
                    color: isSelected ? Colors.white : Colors.black,
                  ),
                ),
              ),
            );
          },
        ),
      ),
    ],
  );
}
""", "Bagian 1 &mdash; search + chip kategori"))
add(table(["Properti", "Fungsi"], [
    ["<code class='inline'>TextField</code>", "Input teks pencarian."],
    ["<code class='inline'>InputBorder.none</code>", "Menghilangkan garis bawah TextField."],
    ["<code class='inline'>scrollDirection: Axis.horizontal</code>", "ListView bergeser ke samping."],
    ["<code class='inline'>SizedBox(height: 38)</code>", "Membatasi tinggi area chip."],
    ["<code class='inline'>isSelected = index == 0</code>", "Chip pertama dianggap aktif."],
    ["<code class='inline'>Container</code> + <code class='inline'>BoxDecoration</code>", "Membentuk chip bulat dengan border."],
]))

add(h3("8.5 halaman_utama.dart &mdash; GridView menu aksi cepat"))
add(code(r"""
Widget buildQuickActionGrid() {
  final List<Map<String, dynamic>> menuAksi = [
    {'title': 'Ambulans 119', 'icon': Icons.medical_services, 'color': Colors.red},
    {'title': 'IGD 24 jam', 'icon': Icons.local_hospital, 'color': Colors.orange},
    {'title': 'Donor darah PMI', 'icon': Icons.bloodtype, 'color': Colors.red.shade700},
    {'title': 'Halo dinkes', 'icon': Icons.phone_in_talk, 'color': Colors.green},
    {'title': 'Dokter Siaga', 'icon': Icons.phone_in_talk, 'color': Colors.amber},
  ];

  return Column(
    crossAxisAlignment: CrossAxisAlignment.start,
    children: [
      Text('Layanan Tanggap Darurat Kota Bandung',
          style: TextStyle(fontSize: 16, fontWeight: FontWeight.bold)),
      SizedBox(height: 10),
      GridView.builder(
        physics: NeverScrollableScrollPhysics(),
        shrinkWrap: true,
        itemCount: menuAksi.length,
        gridDelegate: SliverGridDelegateWithFixedCrossAxisCount(
          crossAxisCount: 2,
          crossAxisSpacing: 10,
          mainAxisSpacing: 10,
          childAspectRatio: 1.25,
        ),
        itemBuilder: (BuildContext context, int index) {
          final item = menuAksi[index];
          return Card(
            elevation: 1.5,
            shape: RoundedRectangleBorder(
              borderRadius: BorderRadius.circular(12),
            ),
            child: Padding(
              padding: EdgeInsets.all(12),
              child: Column(
                mainAxisAlignment: MainAxisAlignment.center,
                children: [
                  CircleAvatar(
                    backgroundColor: item['color'].withOpacity(0.12),
                    radius: 22,
                    child: Icon(item['icon'], color: item['color'], size: 24),
                  ),
                  SizedBox(height: 8),
                  Text(item['title'],
                      style: TextStyle(
                          fontWeight: FontWeight.bold, fontSize: 13),
                      textAlign: TextAlign.center),
                ],
              ),
            ),
          );
        },
      ),
    ],
  );
}
""", "Bagian 2 &mdash; GridView 2 kolom"))
add(table(["Properti", "Fungsi"], [
    ["<code class='inline'>GridView.builder</code>", "Membuat grid dari list data."],
    ["<code class='inline'>crossAxisCount: 2</code>", "Dua kolom."],
    ["<code class='inline'>crossAxisSpacing / mainAxisSpacing</code>", "Jarak antar kolom / antar baris."],
    ["<code class='inline'>childAspectRatio: 1.25</code>", "Perbandingan lebar:tinggi tiap sel."],
    ["<code class='inline'>shrinkWrap: true</code>", "Grid mengikuti tinggi konten, bukan memenuhi layar."],
    ["<code class='inline'>NeverScrollableScrollPhysics()</code>", "Scroll diserahkan ke halaman induk."],
    ["<code class='inline'>Map&lt;String, dynamic&gt;</code>", "Menyimpan campuran String, IconData, dan Color."],
]))
add(note("Jika <code class='inline'>GridView</code> berada di dalam <code class='inline'>SingleChildScrollView</code>, wajib pakai <code class='inline'>shrinkWrap: true</code> + <code class='inline'>NeverScrollableScrollPhysics()</code>. Tanpa itu, muncul error tinggi tak terbatas / overflow.", "warn", "Wajib"))

add(h3("8.6 halaman_utama.dart &mdash; ListView direktori + ListTile"))
add(code(r"""
Widget buildHospitalDirectory() {
  return Column(
    crossAxisAlignment: CrossAxisAlignment.start,
    children: [
      Text('Fasilitas Kesehatan Rujukan Siaga',
          style: TextStyle(fontSize: 16, fontWeight: FontWeight.bold)),
      SizedBox(height: 10),
      ListView.builder(
        physics: NeverScrollableScrollPhysics(),
        shrinkWrap: true,
        itemCount: mockHospitals.length,
        itemBuilder: (BuildContext context, int index) {
          final hospital = mockHospitals[index];
          return Card(
            elevation: 2,
            margin: EdgeInsets.only(bottom: 10),
            shape: RoundedRectangleBorder(
              borderRadius: BorderRadius.circular(12),
            ),
            child: ListTile(
              leading: CircleAvatar(
                backgroundColor: hospital.isIgdOpen
                    ? Colors.blue.shade50
                    : Colors.red.shade50,
                child: Icon(Icons.local_hospital,
                    color: hospital.isIgdOpen ? Colors.blue : Colors.red),
              ),
              title: Text(hospital.name,
                  style: TextStyle(fontWeight: FontWeight.bold, fontSize: 14)),
              subtitle: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  SizedBox(height: 4),
                  Text(hospital.address, style: TextStyle(fontSize: 12)),
                  SizedBox(height: 2),
                  Text('Sisa Tempat Tidur: ${hospital.availableBeds}',
                      style: TextStyle(
                          fontSize: 11, color: Colors.grey.shade700)),
                ],
              ),
              trailing: Container(
                padding: EdgeInsets.symmetric(horizontal: 10, vertical: 5),
                decoration: BoxDecoration(
                  color: hospital.isIgdOpen
                      ? Colors.green.shade100
                      : Colors.red.shade100,
                  borderRadius: BorderRadius.circular(8),
                ),
                child: Text(
                  hospital.isIgdOpen ? 'IGD BUKA' : 'IGD TUTUP',
                  style: TextStyle(
                    fontSize: 10,
                    fontWeight: FontWeight.bold,
                    color: hospital.isIgdOpen
                        ? Colors.green.shade800
                        : Colors.red.shade800,
                  ),
                ),
              ),
            ),
          );
        },
      ),
    ],
  );
}
""", "Bagian 3 &mdash; direktori faskes"))
add(table(["Properti", "Fungsi"], [
    ["<code class='inline'>ListTile</code>", "Baris siap pakai: leading, title, subtitle, trailing."],
    ["<code class='inline'>leading</code>", "Widget kiri (biasanya ikon / avatar)."],
    ["<code class='inline'>trailing</code>", "Widget kanan (badge / tombol)."],
    ["<code class='inline'>hospital.isIgdOpen ? ... : ...</code>", "Warna dan teks berubah sesuai data boolean."],
    ["<code class='inline'>subtitle: Column</code>", "Subtitle bisa berisi lebih dari satu baris."],
]))

add(h3("8.7 halaman_utama.dart &mdash; ListView.separated + tombol"))
add(code(r"""
Widget buildEmergencySeparated() {
  final List<Map<String, String>> kontakDarurat = [
    {'nama': 'PSC 119 Kota Bandung', 'nomor': '119 / 022-119'},
    {'nama': 'Command Center Bandung', 'nomor': '112'},
    {'nama': 'Posko PMI Kota Bandung', 'nomor': '022-4207019'},
    {'nama': 'Dinas Kesehatan Siaga', 'nomor': '022-4203752'},
  ];

  return Column(
    crossAxisAlignment: CrossAxisAlignment.start,
    children: [
      Text('Nomor Penting Kedaruratan Kota Bandung',
          style: TextStyle(fontSize: 16, fontWeight: FontWeight.bold)),
      Card(
        elevation: 2,
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(12),
        ),
        child: ListView.separated(
          physics: NeverScrollableScrollPhysics(),
          shrinkWrap: true,
          itemCount: kontakDarurat.length,
          separatorBuilder: (BuildContext context, int index) {
            return Divider(height: 1, color: Colors.grey.shade300);
          },
          itemBuilder: (BuildContext context, int index) {
            final item = kontakDarurat[index];
            return ListTile(
              leading: Icon(Icons.emergency, color: Colors.red),
              title: Text(item['nama']!,
                  style: TextStyle(
                      fontSize: 13, fontWeight: FontWeight.bold)),
              subtitle: Text(item['nomor']!,
                  style: TextStyle(fontSize: 12, color: Colors.blue.shade800)),
              trailing: IconButton(
                icon: Icon(Icons.phone, color: Colors.green),
                onPressed: () {
                  print('Menghubungi ${item['nama']}');
                },
              ),
            );
          },
        ),
      ),
    ],
  );
}
""", "Bagian 4 &mdash; kontak darurat"))
add(table(["Properti", "Fungsi"], [
    ["<code class='inline'>ListView.separated</code>", "Seperti builder, tetapi punya garis pemisah otomatis."],
    ["<code class='inline'>separatorBuilder</code>", "Widget pemisah antar item."],
    ["<code class='inline'>item['nama']!</code>", "Tanda <code class='inline'>!</code> karena value Map bertipe <code class='inline'>String?</code>."],
    ["<code class='inline'>IconButton</code>", "Tombol ikon dengan <code class='inline'>onPressed</code>."],
]))

add(h3("8.8 build() &mdash; menyatukan semua bagian"))
add(code(r"""
@override
Widget build(BuildContext context) {
  return Scaffold(
    appBar: AppBar(
      title: Text('Kesehatan Siaga Kota Bandung'),
      backgroundColor: Colors.blue,
      foregroundColor: Colors.white,
    ),
    body: SingleChildScrollView(
      padding: EdgeInsets.all(16.0),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          buildSearchAndCategoryBar(),
          buildQuickActionGrid(),
          buildHospitalDirectory(),
          buildEmergencySeparated(),
        ],
      ),
    ),
  );
}
""", "build() halaman utama"))
add(note("Pola <b>satu halaman, banyak method bagian</b> membuat kode mudah dibaca dan diedit saat live coding. Jika diminta menambah section, cukup buat method baru lalu panggil di dalam Column.", "tip", "Strategi"))

add(h3("Pola wajib hafal Modul 8"))
add(table(["Kebutuhan", "Bentuk kode"], [
    ["Model", "<code class='inline'>class X { final String a; X({required this.a}); }</code>"],
    ["Data dummy", "<code class='inline'>final List&lt;X&gt; data = [X(a: '...')];</code>"],
    ["List vertikal", "<code class='inline'>ListView.builder(itemCount: data.length, itemBuilder: ...)</code>"],
    ["Grid", "<code class='inline'>GridView.builder(gridDelegate: SliverGridDelegateWithFixedCrossAxisCount(crossAxisCount: 2), ...)</code>"],
    ["Baris info", "<code class='inline'>ListTile(leading: ..., title: ..., subtitle: ..., trailing: ...)</code>"],
    ["Pemisah", "<code class='inline'>ListView.separated(separatorBuilder: ...)</code>"],
    ["Agar tidak overflow", "<code class='inline'>shrinkWrap: true</code> + <code class='inline'>NeverScrollableScrollPhysics()</code>"],
]))
add("</section>")

# ============================ MODUL 9 ============================
add(r"""
<section class="module">
<div class="module-head">
  <div class="kicker">Modul 09</div>
  <h2>Navigasi &amp; Event Handling</h2>
  <div class="desc">Perpindahan halaman, kirim data lewat constructor, balikkan data lewat pop, dan tab navigation.</div>
  <div class="tags"><span class="tag">Navigator.push</span><span class="tag">Navigator.pop</span><span class="tag">pushReplacement</span><span class="tag">pushNamed</span><span class="tag">await</span><span class="tag">BottomNavigationBar</span></div>
</div>
""")
add(h3("Urutan pembuatan Modul 9"))
add(r"""
<ol class="steps">
<li>Buat model data (contoh: <code class="inline">ItemPenjualan</code>).</li>
<li>Buat halaman login / halaman awal.</li>
<li>Buat halaman induk (dashboard) yang menyimpan state.</li>
<li>Buat halaman detail yang menerima data lewat constructor.</li>
<li>Buat tab-tab (katalog, riwayat, profil) sebagai widget terpisah.</li>
<li>Hubungkan: login &rarr; dashboard &rarr; detail &rarr; kembali.</li>
<li>Gunakan <code class="inline">Navigator.push</code> untuk maju, <code class="inline">pop</code> untuk kembali, <code class="inline">pushReplacement</code> untuk login/logout.</li>
<li>Untuk data balikan: <code class="inline">await Navigator.push(...)</code> lalu <code class="inline">setState()</code>.</li>
</ol>
""")
add(table(["Method", "Fungsi", "Kapan dipakai"], [
    ["<code class='inline'>Navigator.push()</code>", "Menambah halaman baru di atas tumpukan.", "Maju ke detail / form."],
    ["<code class='inline'>Navigator.pop()</code>", "Menutup halaman teratas.", "Tombol kembali / setelah simpan."],
    ["<code class='inline'>Navigator.pushReplacement()</code>", "Mengganti halaman teratas.", "Login &rarr; dashboard, logout &rarr; login."],
    ["<code class='inline'>Navigator.pushNamed()</code>", "Membuka rute berdasarkan nama.", "Rute global di <code class='inline'>routes</code>."],
    ["<code class='inline'>Navigator.pop(context, data)</code>", "Menutup halaman sambil mengirim data.", "Mengembalikan hasil form."],
    ["<code class='inline'>await Navigator.push(...)</code>", "Menunggu hasil halaman berikutnya.", "Menangkap data balikan."],
]))

add(h3("9.1 halaman_login.dart &mdash; event handling + kirim data"))
add(code(r"""
class _HalamanLoginState extends State<HalamanLogin> {
  final TextEditingController namaController = TextEditingController(
    text: 'Budi',
  );

  void prosesLogin() {
    String nama = namaController.text.trim();

    if (nama.isEmpty) {
      nama = 'Kasir Bandung';
    }

    Navigator.push(
      context,
      MaterialPageRoute(
        builder: (context) {
          return HalamanDashboard(namaPengguna: nama);
        },
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: Text('Login Kasir Toko'), centerTitle: true),
      body: Center(
        child: SingleChildScrollView(
          padding: EdgeInsets.all(24.0),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              Icon(Icons.storefront, size: 80, color: Colors.indigo),
              SizedBox(height: 16),
              Text('Selamat Datang',
                  textAlign: TextAlign.center,
                  style: TextStyle(fontSize: 22, fontWeight: FontWeight.bold)),
              SizedBox(height: 32),
              TextField(
                controller: namaController,
                decoration: InputDecoration(
                  labelText: 'Nama Kasir / Pengguna',
                  border: OutlineInputBorder(),
                  prefixIcon: Icon(Icons.person),
                ),
              ),
              SizedBox(height: 20),
              ElevatedButton.icon(
                onPressed: prosesLogin,
                icon: Icon(Icons.login),
                label: Text('Masuk ke Dashboard'),
              ),
            ],
          ),
        ),
      ),
    );
  }
}
""", "halaman_login.dart"))
add(table(["Bagian", "Fungsi"], [
    ["<code class='inline'>TextEditingController</code>", "Mengontrol dan membaca isi TextField."],
    ["<code class='inline'>namaController.text.trim()</code>", "Mengambil teks dan menghapus spasi awal/akhir."],
    ["<code class='inline'>if (nama.isEmpty)</code>", "Validasi: jika kosong, pakai nilai default."],
    ["<code class='inline'>Navigator.push(...)</code>", "Membuka halaman dashboard."],
    ["<code class='inline'>HalamanDashboard(namaPengguna: nama)</code>", "Forward passing: data dikirim lewat constructor."],
    ["<code class='inline'>onPressed: prosesLogin</code>", "Event listener tombol."],
]))
add(note("Untuk login, secara teori lebih tepat <code class='inline'>Navigator.pushReplacement()</code> agar halaman login tidak bisa dibuka lagi dengan tombol back. File ini memakai <code class='inline'>push</code>; saat ujian, sebutkan perbedaannya.", "warn", "Catatan"))

add(h3("9.2 halaman_dashboard.dart &mdash; state + tab + kirim/balik data"))
add(code(r"""
class _HalamanDashboardState extends State<HalamanDashboard> {
  int indexNavigasi = 0;
  List<String> riwayatTransaksi = [];

  final List<ItemPenjualan> daftarItem = [
    ItemPenjualan(
      nama: 'Kopi Preanger',
      kategori: 'Minuman',
      harga: 35000,
      stok: 12,
      deskripsi: 'Biji kopi arabika Priangan Bandung.',
      foto: 'assets/images/kopi.png',
    ),
    // ... 7 item lainnya
  ];

  Future<dynamic> navigasiKeDetail(ItemPenjualan item) {
    return Navigator.push(
      context,
      MaterialPageRoute(
        builder: (context) {
          return HalamanDetailItem(item: item);
        },
      ),
    );
  }

  void tangkapHasilTransaksi(ItemPenjualan item) async {
    final hasil = await navigasiKeDetail(item);

    if (hasil != null) {
      setState(() {
        riwayatTransaksi.insert(0, hasil.toString());
      });
    }
  }

  void logout() {
    Navigator.pushReplacement(
      context,
      MaterialPageRoute(builder: (context) => HalamanLogin()),
    );
  }

  @override
  Widget build(BuildContext context) {
    List<Widget> halamanTab = [
      TabKatalog(daftarItem: daftarItem, onPilihItem: tangkapHasilTransaksi),
      TabRiwayat(riwayatTransaksi: riwayatTransaksi),
      TabProfil(
        namaPengguna: widget.namaPengguna,
        jumlahProduk: daftarItem.length,
        totalTransaksi: riwayatTransaksi.length,
        onLogout: logout,
      ),
    ];

    List<String> judulTab = [
      'Katalog Produk UMKM',
      'Riwayat Transaksi',
      'Profil Kasir',
    ];

    return Scaffold(
      appBar: AppBar(title: Text(judulTab[indexNavigasi])),
      body: halamanTab[indexNavigasi],
      bottomNavigationBar: BottomNavigationBar(
        currentIndex: indexNavigasi,
        onTap: (index) {
          setState(() {
            indexNavigasi = index;
          });
        },
        items: [
          BottomNavigationBarItem(
              icon: Icon(Icons.storefront), label: 'Katalog'),
          BottomNavigationBarItem(
              icon: Icon(Icons.receipt_long), label: 'Riwayat'),
          BottomNavigationBarItem(icon: Icon(Icons.person), label: 'Profil'),
        ],
      ),
    );
  }
}
""", "halaman_dashboard.dart (diringkas)"))
add(table(["Bagian", "Fungsi"], [
    ["<code class='inline'>int indexNavigasi = 0;</code>", "Menentukan tab aktif."],
    ["<code class='inline'>List&lt;String&gt; riwayatTransaksi = [];</code>", "Menyimpan hasil transaksi."],
    ["<code class='inline'>Future&lt;dynamic&gt; navigasiKeDetail(...)</code>", "Membuka detail dan mengembalikan Future berisi hasil."],
    ["<code class='inline'>await navigasiKeDetail(item)</code>", "Menunggu sampai halaman detail ditutup."],
    ["<code class='inline'>if (hasil != null)</code>", "Membedakan transaksi berhasil vs tombol back."],
    ["<code class='inline'>riwayatTransaksi.insert(0, ...)</code>", "Menaruh transaksi terbaru di paling atas."],
    ["<code class='inline'>halamanTab[indexNavigasi]</code>", "Memilih widget tab sesuai indeks."],
    ["<code class='inline'>BottomNavigationBar</code> + <code class='inline'>onTap</code>", "Navigasi horizontal antar tab."],
    ["<code class='inline'>pushReplacement</code> pada logout", "Menghapus dashboard dari tumpukan."],
]))
add(note("Alur data dua arah: <b>maju</b> pakai constructor (<code class='inline'>HalamanDetailItem(item: item)</code>), <b>kembali</b> pakai <code class='inline'>Navigator.pop(context, hasil)</code> yang ditangkap <code class='inline'>await</code>. Ini pola yang paling sering diuji.", "key", "Inti Modul 9"))

add(h3("9.3 halaman_detail_item.dart &mdash; gambar, stok, pop dengan data"))
add(code(r"""
class _HalamanDetailItemState extends State<HalamanDetailItem> {
  Widget buildProductBanner(String foto) {
    return Container(
      height: 180,
      width: double.infinity,
      padding: EdgeInsets.all(12),
      decoration: BoxDecoration(
        color: Colors.indigo.shade50,
        borderRadius: BorderRadius.circular(12),
      ),
      child: Image.asset(
        foto,
        fit: BoxFit.contain,
        errorBuilder: (context, error, stackTrace) {
          return Center(
            child: Icon(Icons.image_outlined, size: 64, color: Colors.indigo),
          );
        },
      ),
    );
  }

  void navigasiKembali() {
    Navigator.pop(context);
  }

  void prosesPenjualan() {
    if (widget.item.stok > 0) {
      setState(() {
        widget.item.stok -= 1;
      });
      Navigator.pop(
        context,
        'Terjual 1 unit ${widget.item.nama} (Rp ${widget.item.harga})',
      );
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: Text('Detail Produk Penjualan')),
      body: Padding(
        padding: EdgeInsets.all(20.0),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            buildProductBanner(widget.item.foto),
            SizedBox(height: 16),
            Text(widget.item.nama,
                style: TextStyle(fontSize: 20, fontWeight: FontWeight.bold)),
            Text('Rp ${widget.item.harga}'),
            Text('Stok: ${widget.item.stok} unit'),
            Spacer(),
            Row(
              children: [
                Expanded(
                  child: OutlinedButton(
                    onPressed: navigasiKembali,
                    child: Text('Kembali'),
                  ),
                ),
                SizedBox(width: 12),
                Expanded(
                  child: ElevatedButton(
                    onPressed: widget.item.stok > 0 ? prosesPenjualan : null,
                    child: Text(widget.item.stok > 0
                        ? 'Catat Penjualan'
                        : 'Stok Habis'),
                  ),
                ),
              ],
            ),
          ],
        ),
      ),
    );
  }
}
""", "halaman_detail_item.dart (diringkas)"))
add(table(["Bagian", "Fungsi"], [
    ["<code class='inline'>widget.item</code>", "Mengakses data yang dikirim dari dashboard."],
    ["<code class='inline'>Image.asset(foto, fit: BoxFit.contain)</code>", "Gambar utuh tanpa terpotong."],
    ["<code class='inline'>errorBuilder</code>", "Fallback jika gambar gagal dimuat."],
    ["<code class='inline'>Navigator.pop(context)</code>", "Kembali tanpa data."],
    ["<code class='inline'>widget.item.stok -= 1</code>", "Mengurangi stok di dalam setState."],
    ["<code class='inline'>Navigator.pop(context, 'Terjual ...')</code>", "Kembali sambil mengirim bukti transaksi."],
    ["<code class='inline'>onPressed: ... ? prosesPenjualan : null</code>", "Tombol otomatis disabled jika stok habis."],
]))

add(h3("9.4 tab_katalog.dart &mdash; GridView + callback"))
add(code(r"""
class TabKatalog extends StatelessWidget {
  final List<ItemPenjualan> daftarItem;
  final Function(ItemPenjualan) onPilihItem;

  TabKatalog({required this.daftarItem, required this.onPilihItem});

  Widget buildProductCard(ItemPenjualan item) {
    return Card(
      clipBehavior: Clip.antiAlias,
      elevation: 2,
      child: InkWell(
        onTap: () {
          onPilihItem(item);
        },
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Expanded(
              child: Container(
                padding: EdgeInsets.all(8),
                color: Colors.indigo.shade50,
                width: double.infinity,
                child: Image.asset(item.foto, fit: BoxFit.contain),
              ),
            ),
            Padding(
              padding: EdgeInsets.all(10),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(item.nama,
                      style: TextStyle(fontWeight: FontWeight.bold)),
                  SizedBox(height: 4),
                  Text('Rp ${item.harga}',
                      style: TextStyle(color: Colors.green.shade700)),
                ],
              ),
            ),
          ],
        ),
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    return GridView.builder(
      padding: EdgeInsets.all(12),
      gridDelegate: SliverGridDelegateWithFixedCrossAxisCount(
        crossAxisCount: 2,
        crossAxisSpacing: 12,
        mainAxisSpacing: 12,
        childAspectRatio: 0.72,
      ),
      itemCount: daftarItem.length,
      itemBuilder: (context, index) {
        return buildProductCard(daftarItem[index]);
      },
    );
  }
}
""", "tab_katalog.dart"))
add(table(["Bagian", "Fungsi"], [
    ["<code class='inline'>Function(ItemPenjualan) onPilihItem</code>", "Callback: fungsi yang dikirim dari induk."],
    ["<code class='inline'>InkWell(onTap: ...)</code>", "Membuat Card bisa ditekan dengan efek ripple."],
    ["<code class='inline'>onPilihItem(item)</code>", "Meneruskan object ke induk; anak tidak tahu navigasinya."],
    ["<code class='inline'>Expanded</code> di dalam Column kartu", "Gambar mengisi sisa tinggi kartu."],
    ["<code class='inline'>childAspectRatio: 0.72</code>", "Kartu lebih tinggi daripada lebar."],
]))
add(note("Callback injection = anak menerima fungsi dari induk. Ini membuat widget <b>reusable</b>: kartu yang sama bisa dipakai untuk katalog, favorit, atau pencarian, tergantung fungsi yang dikirim.", "key", "Pola penting"))

add(h3("9.5 tab_riwayat.dart &mdash; empty state + list"))
add(code(r"""
class TabRiwayat extends StatelessWidget {
  final List<String> riwayatTransaksi;

  TabRiwayat({required this.riwayatTransaksi});

  Widget buildRiwayatItem(String dataTransaksi, int noUrut) {
    return Card(
      margin: EdgeInsets.symmetric(vertical: 4, horizontal: 8),
      child: ListTile(
        leading: CircleAvatar(
          backgroundColor: Colors.green.shade100,
          foregroundColor: Colors.green.shade800,
          child: Icon(Icons.check),
        ),
        title: Text(dataTransaksi),
        subtitle: Text('Transaksi #$noUrut'),
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    if (riwayatTransaksi.isEmpty) {
      return Center(
        child: Column(
          mainAxisAlignment: MainAxisAlignment.center,
          children: [
            Icon(Icons.receipt_long_outlined, size: 72,
                color: Colors.grey.shade400),
            SizedBox(height: 16),
            Text('Belum Ada Riwayat Transaksi',
                style: TextStyle(fontSize: 16, fontWeight: FontWeight.bold)),
            Text('Pilih produk dari tab Katalog untuk mencatat penjualan.'),
          ],
        ),
      );
    }

    return ListView.builder(
      padding: EdgeInsets.all(12),
      itemCount: riwayatTransaksi.length,
      itemBuilder: (context, index) {
        return buildRiwayatItem(
          riwayatTransaksi[index],
          riwayatTransaksi.length - index,
        );
      },
    );
  }
}
""", "tab_riwayat.dart"))
add(table(["Bagian", "Fungsi"], [
    ["<code class='inline'>if (riwayatTransaksi.isEmpty)</code>", "Empty state: tampilan saat data kosong."],
    ["<code class='inline'>ListView.builder</code>", "Menampilkan riwayat."],
    ["<code class='inline'>length - index</code>", "Nomor urut terbaru lebih besar."],
    ["<code class='inline'>ListTile + CircleAvatar</code>", "Baris riwayat dengan ikon centang."],
]))
add(note("Empty state bukan hiasan; ia mencegah layar kosong yang membingungkan. Saat live coding, jika diminta daftar, selalu siapkan dua kondisi: <b>kosong</b> dan <b>ada isi</b>.", "tip", "Kebiasaan bagus"))

add(h3("9.6 tab_profil.dart &mdash; Stateless + parameter + logout"))
add(code(r"""
class TabProfil extends StatelessWidget {
  final String namaPengguna;
  final int jumlahProduk;
  final int totalTransaksi;
  final VoidCallback onLogout;

  TabProfil({
    required this.namaPengguna,
    required this.jumlahProduk,
    required this.totalTransaksi,
    required this.onLogout,
  });

  @override
  Widget build(BuildContext context) {
    return SingleChildScrollView(
      padding: EdgeInsets.all(20.0),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          CircleAvatar(
            radius: 45,
            child: Icon(Icons.person, size: 50),
          ),
          SizedBox(height: 12),
          Text(namaPengguna,
              textAlign: TextAlign.center,
              style: TextStyle(fontSize: 20, fontWeight: FontWeight.bold)),
          Card(
            child: Padding(
              padding: EdgeInsets.all(16.0),
              child: Column(
                children: [
                  Row(
                    mainAxisAlignment: MainAxisAlignment.spaceBetween,
                    children: [
                      Text('Jumlah Produk'),
                      Text('$jumlahProduk Item'),
                    ],
                  ),
                  Divider(),
                  Row(
                    mainAxisAlignment: MainAxisAlignment.spaceBetween,
                    children: [
                      Text('Total Transaksi'),
                      Text('$totalTransaksi Penjualan'),
                    ],
                  ),
                ],
              ),
            ),
          ),
          SizedBox(height: 24),
          ElevatedButton.icon(
            onPressed: onLogout,
            icon: Icon(Icons.logout),
            label: Text('Keluar dari Akun'),
          ),
        ],
      ),
    );
  }
}
""", "tab_profil.dart (diringkas)"))
add(table(["Bagian", "Fungsi"], [
    ["<code class='inline'>final VoidCallback onLogout;</code>", "Fungsi tanpa parameter dan tanpa return, dikirim induk."],
    ["<code class='inline'>MainAxisAlignment.spaceBetween</code>", "Label kiri, nilai kanan."],
    ["<code class='inline'>onPressed: onLogout</code>", "Menjalankan logout dari induk."],
]))

add(h3("9.7 TA SILAYAR &mdash; pola lanjutan yang diuji"))
add(h4("A. Rute bernama + arguments"))
add(code(r"""
// main.dart
routes: {
  HalamanDetailPengajuan.rute: (context) {
    final argumen = ModalRoute.of(context)!.settings.arguments;
    return HalamanDetailPengajuan(pengajuan: argumen as Pengajuan);
  },
},

// halaman_detail_pengajuan.dart
static const String rute = '/detail-pengajuan';

// pemanggil
Navigator.pushNamed(
  context,
  HalamanDetailPengajuan.rute,
  arguments: pengajuan,
);
""", "pushNamed + arguments"))
add(table(["Bagian", "Fungsi"], [
    ["<code class='inline'>static const String rute</code>", "Nama rute yang dipakai ulang, menghindari typo."],
    ["<code class='inline'>routes: { ... }</code>", "Tabel rute global di MaterialApp."],
    ["<code class='inline'>ModalRoute.of(context)!.settings.arguments</code>", "Mengambil data yang dikirim."],
    ["<code class='inline'>argumen as Pengajuan</code>", "Cast ke tipe yang benar."],
]))

add(h4("B. Form validasi + dialog konfirmasi"))
add(code(r"""
final _formKey = GlobalKey<FormState>();
final _nama = TextEditingController();
final _nik = TextEditingController();

@override
void dispose() {
  _nama.dispose();
  _nik.dispose();
  super.dispose();
}

Future<void> _kirimPengajuan() async {
  FocusScope.of(context).unfocus();

  if (!(_formKey.currentState?.validate() ?? false)) return;

  final dikonfirmasi = await showDialog<bool>(
    context: context,
    builder: (dialogContext) {
      return AlertDialog(
        title: const Text('Kirim pengajuan?'),
        actions: [
          TextButton(
            onPressed: () => Navigator.pop(dialogContext, false),
            child: const Text('Periksa Lagi'),
          ),
          FilledButton(
            onPressed: () => Navigator.pop(dialogContext, true),
            child: const Text('Kirim'),
          ),
        ],
      );
    },
  );

  if (!mounted || dikonfirmasi != true) return;

  final pengajuan = Pengajuan(
    nomor: Pengajuan.buatNomor(DateTime.now()),
    namaPemohon: _nama.text.trim(),
    nik: _nik.text.trim(),
  );

  Navigator.pop(context, pengajuan);
}
""", "Form + dialog + returning data"))
add(table(["Bagian", "Fungsi"], [
    ["<code class='inline'>GlobalKey&lt;FormState&gt;</code>", "Kunci untuk memanggil validasi form."],
    ["<code class='inline'>TextEditingController</code>", "Membaca isi tiap field."],
    ["<code class='inline'>dispose()</code>", "Membebaskan controller agar tidak memory leak."],
    ["<code class='inline'>FocusScope.of(context).unfocus()</code>", "Menutup keyboard."],
    ["<code class='inline'>_formKey.currentState?.validate()</code>", "Menjalankan semua validator."],
    ["<code class='inline'>showDialog&lt;bool&gt;</code>", "Dialog yang mengembalikan true/false."],
    ["<code class='inline'>if (!mounted)</code>", "Mencegah setState setelah widget dibuang."],
    ["<code class='inline'>Navigator.pop(context, pengajuan)</code>", "Mengembalikan object ke halaman induk."],
]))
add(h4("C. TextFormField + validator + input formatter"))
add(code(r"""
TextFormField(
  controller: _nik,
  keyboardType: TextInputType.number,
  inputFormatters: [
    FilteringTextInputFormatter.digitsOnly,
    LengthLimitingTextInputFormatter(16),
  ],
  maxLength: 16,
  decoration: const InputDecoration(
    labelText: 'NIK',
    hintText: '16 digit angka',
    counterText: '',
  ),
  validator: (nilai) {
    final teks = nilai?.trim() ?? '';
    if (teks.isEmpty) return 'NIK wajib diisi.';
    if (teks.length != 16) return 'NIK harus terdiri dari 16 digit.';
    return null;
  },
),
""", "Validasi NIK"))
add(table(["Bagian", "Fungsi"], [
    ["<code class='inline'>FilteringTextInputFormatter.digitsOnly</code>", "Hanya menerima angka."],
    ["<code class='inline'>LengthLimitingTextInputFormatter(16)</code>", "Membatasi 16 karakter."],
    ["<code class='inline'>validator</code>", "Mengembalikan pesan error, atau null jika valid."],
    ["<code class='inline'>counterText: ''</code>", "Menyembunyikan penghitung karakter bawaan."],
]))
add(h4("D. IndexedStack + BottomNavigationBar"))
add(code(r"""
body: IndexedStack(
  index: _indexTab,
  children: halaman,
),
bottomNavigationBar: BottomNavigationBar(
  currentIndex: _indexTab,
  onTap: (index) {
    setState(() {
      _indexTab = index;
    });
  },
  items: const [
    BottomNavigationBarItem(icon: Icon(Icons.home_outlined), label: 'Beranda'),
    BottomNavigationBarItem(icon: Icon(Icons.receipt_long_outlined), label: 'Riwayat'),
    BottomNavigationBarItem(icon: Icon(Icons.person_outline), label: 'Profil'),
  ],
),
""", "IndexedStack: tab tetap hidup"))
add(note("<b>IndexedStack</b> menyimpan semua tab di memori dan hanya menampilkan satu. Bedanya dengan <code class='inline'>halamanTab[index]</code>: IndexedStack mempertahankan state tiap tab (misalnya posisi scroll), sedangkan mengganti child akan membuang state tab lain.", "key", "Perbedaan penting"))
add(h4("E. Pencarian dengan filter"))
add(code(r"""
List<JenisLayanan> get _layananTampil {
  final kunci = _kataKunci.trim().toLowerCase();
  if (kunci.isEmpty) return widget.daftarLayanan;

  return widget.daftarLayanan.where((layanan) {
    return layanan.nama.toLowerCase().contains(kunci) ||
        layanan.deskripsi.toLowerCase().contains(kunci);
  }).toList();
}
""", "Filter pencarian"))
add(table(["Bagian", "Fungsi"], [
    ["<code class='inline'>toLowerCase()</code>", "Pencarian tidak membedakan huruf besar/kecil."],
    ["<code class='inline'>where(...)</code>", "Menyaring list sesuai kondisi."],
    ["<code class='inline'>contains(kunci)</code>", "Mengecek apakah teks mengandung kata kunci."],
    ["<code class='inline'>.toList()</code>", "Mengubah hasil filter menjadi List."],
]))
add(h4("F. Model dengan method statis + getter format"))
add(code(r"""
class Pengajuan {
  final String nomor;
  final DateTime tanggal;
  final String status;

  const Pengajuan({
    required this.nomor,
    required this.tanggal,
    this.status = 'Menunggu Verifikasi',
  });

  String get tanggalTeks =>
      '${tanggal.day} ${_namaBulan[tanggal.month - 1]} ${tanggal.year}';

  static String buatNomor(DateTime waktu) {
    String dua(int angka) => angka.toString().padLeft(2, '0');
    final tanggal = '${waktu.year}${dua(waktu.month)}${dua(waktu.day)}';
    final jam = '${dua(waktu.hour)}${dua(waktu.minute)}${dua(waktu.second)}';
    return 'PJG-$tanggal-$jam';
  }
}
""", "Model + getter + static method"))
add(table(["Bagian", "Fungsi"], [
    ["<code class='inline'>this.status = 'Menunggu Verifikasi'</code>", "Nilai default jika tidak diisi."],
    ["<code class='inline'>String get tanggalTeks</code>", "Getter untuk format tanggal Indonesia."],
    ["<code class='inline'>static String buatNomor(...)</code>", "Method milik class, dipanggil tanpa object."],
    ["<code class='inline'>padLeft(2, '0')</code>", "Menambah nol di depan agar dua digit."],
]))

add(h3("Pola wajib hafal Modul 9"))
add(table(["Kebutuhan", "Bentuk kode"], [
    ["Maju + kirim data", "<code class='inline'>Navigator.push(context, MaterialPageRoute(builder: (_) =&gt; Detail(data: x)))</code>"],
    ["Kembali", "<code class='inline'>Navigator.pop(context);</code>"],
    ["Kembali + data", "<code class='inline'>Navigator.pop(context, hasil);</code>"],
    ["Tangkap data", "<code class='inline'>final hasil = await Navigator.push(...);</code>"],
    ["Ganti halaman", "<code class='inline'>Navigator.pushReplacement(...);</code>"],
    ["Rute bernama", "<code class='inline'>Navigator.pushNamed(context, '/detail', arguments: data);</code>"],
    ["Baca arguments", "<code class='inline'>ModalRoute.of(context)!.settings.arguments as Tipe;</code>"],
    ["Tab", "<code class='inline'>BottomNavigationBar(currentIndex: i, onTap: (v) =&gt; setState(...))</code>"],
]))
add("</section>")

# ============================ MODUL 10 ============================
add(r"""
<section class="module">
<div class="module-head">
  <div class="kicker">Modul 10</div>
  <h2>Dialog, Date Picker &amp; SnackBar</h2>
  <div class="desc">Mengambil pilihan dari pengguna lewat bottom sheet, dialog konfirmasi, date picker, dan memberi umpan balik.</div>
  <div class="tags"><span class="tag">showModalBottomSheet</span><span class="tag">showDatePicker</span><span class="tag">showDialog</span><span class="tag">SnackBar</span><span class="tag">NavigationBar</span></div>
</div>
""")
add(h3("Urutan pembuatan Modul 10"))
add(r"""
<ol class="steps">
<li>Siapkan state: pilihan poli, tanggal, dan list riwayat.</li>
<li>Buat tombol &ldquo;pilih&rdquo; yang memanggil fungsi async.</li>
<li>Untuk pilihan banyak: <code class="inline">showModalBottomSheet</code>.</li>
<li>Untuk tanggal: <code class="inline">showDatePicker</code>.</li>
<li>Untuk konfirmasi: <code class="inline">showDialog&lt;bool&gt;</code>.</li>
<li>Setelah berhasil: <code class="inline">setState</code> + <code class="inline">SnackBar</code>.</li>
<li>Untuk feedback yang bisa dibatalkan: <code class="inline">SnackBarAction</code>.</li>
<li>Susun tab dengan <code class="inline">NavigationBar</code> / <code class="inline">IndexedStack</code>.</li>
</ol>
""")
add(table(["API", "Fungsi", "Return"], [
    ["<code class='inline'>showModalBottomSheet&lt;T&gt;</code>", "Panel dari bawah untuk memilih item.", "<code class='inline'>Future&lt;T?&gt;</code>"],
    ["<code class='inline'>showDatePicker</code>", "Kalender untuk memilih tanggal.", "<code class='inline'>Future&lt;DateTime?&gt;</code>"],
    ["<code class='inline'>showDialog&lt;bool&gt;</code>", "Dialog konfirmasi.", "<code class='inline'>Future&lt;bool?&gt;</code>"],
    ["<code class='inline'>SnackBar</code>", "Pesan singkat di bawah layar.", "Tidak ada"],
    ["<code class='inline'>ScaffoldMessenger</code>", "Pengelola SnackBar.", "—"],
    ["<code class='inline'>NavigationBar</code>", "Tab navigation gaya Material 3.", "—"],
]))

add(h3("10.1 halaman_layanan.dart &mdash; state utama"))
add(code(r"""
class _HalamanLayananState extends State<HalamanLayanan> {
  int _currentIndex = 0;
  String? _poliDipilih;
  DateTime? _tanggalKunjungan;
  final List<TiketAntrean> _daftarRiwayat = [];

  String _buatNomorAntrean(String poli) {
    String prefix = 'A';
    if (poli.contains('Gigi')) {
      prefix = 'B';
    } else if (poli.contains('KIA')) {
      prefix = 'C';
    } else if (poli.contains('Lansia')) {
      prefix = 'D';
    }
    int urutan = _daftarRiwayat.length + 1;
    String nomorUrut = urutan.toString().padLeft(3, '0');
    return '$prefix-$nomorUrut';
  }
""", "State + generator nomor antrean"))
add(table(["Bagian", "Fungsi"], [
    ["<code class='inline'>String? _poliDipilih</code>", "Null berarti belum dipilih."],
    ["<code class='inline'>DateTime? _tanggalKunjungan</code>", "Null berarti belum dipilih."],
    ["<code class='inline'>List&lt;TiketAntrean&gt; _daftarRiwayat</code>", "Menyimpan tiket yang sudah dibuat."],
    ["<code class='inline'>poli.contains('Gigi')</code>", "Menentukan prefix berdasarkan nama poli."],
    ["<code class='inline'>padLeft(3, '0')</code>", "Nomor urut menjadi 001, 002, dst."],
]))

add(h3("10.2 Bottom sheet pilihan poli"))
add(code(r"""
Future<void> _bukaPilihanPoli() async {
  final pilihan = await showModalBottomSheet<String>(
    context: context,
    showDragHandle: true,
    builder: (context) {
      return Container(
        padding: EdgeInsets.symmetric(horizontal: 16, vertical: 8),
        child: Column(
          mainAxisSize: MainAxisSize.min,
          children: [
            Text('Pilih Poli Medis',
                style: TextStyle(fontWeight: FontWeight.bold)),
            ListTile(
              leading: Icon(Icons.medical_services, color: Color(0xFF0F766E)),
              title: Text('Poli Umum'),
              onTap: () {
                Navigator.pop(context, 'Poli Umum');
              },
            ),
            ListTile(
              leading: Icon(Icons.sentiment_satisfied_alt, color: Colors.blue),
              title: Text('Poli Gigi & Mulut'),
              onTap: () {
                Navigator.pop(context, 'Poli Gigi & Mulut');
              },
            ),
            ListTile(
              leading: Icon(Icons.family_restroom, color: Colors.pink),
              title: Text('Poli KIA & Imunisasi'),
              onTap: () {
                Navigator.pop(context, 'Poli KIA & Imunisasi');
              },
            ),
            ListTile(
              leading: Icon(Icons.elderly, color: Colors.orange),
              title: Text('Poli Lansia & PTM'),
              onTap: () {
                Navigator.pop(context, 'Poli Lansia & PTM');
              },
            ),
          ],
        ),
      );
    },
  );

  if (pilihan != null) {
    setState(() {
      _poliDipilih = pilihan;
    });
  }
}
""", "_bukaPilihanPoli()"))
add(table(["Bagian", "Fungsi"], [
    ["<code class='inline'>showModalBottomSheet&lt;String&gt;</code>", "Panel bawah yang mengembalikan String."],
    ["<code class='inline'>showDragHandle: true</code>", "Menampilkan garis pegangan di atas panel."],
    ["<code class='inline'>mainAxisSize: MainAxisSize.min</code>", "Tinggi panel mengikuti isi, tidak memenuhi layar."],
    ["<code class='inline'>Navigator.pop(context, 'Poli Umum')</code>", "Menutup panel sambil mengirim pilihan."],
    ["<code class='inline'>if (pilihan != null)</code>", "Abaikan jika pengguna menutup panel tanpa memilih."],
]))

add(h3("10.3 Date picker"))
add(code(r"""
Future<void> _pilihTanggalKunjungan() async {
  final sekarang = DateTime.now();
  final awalHariIni = DateTime(sekarang.year, sekarang.month, sekarang.day);

  final hasilPilihan = await showDatePicker(
    context: context,
    initialDate: awalHariIni.add(Duration(days: 1)),
    firstDate: awalHariIni,
    lastDate: awalHariIni.add(Duration(days: 14)),
    helpText: 'Pilih Tanggal Kunjungan Berobat',
    confirmText: 'Pilih',
    cancelText: 'Batal',
  );

  if (hasilPilihan != null) {
    setState(() {
      _tanggalKunjungan = hasilPilihan;
    });
  }
}
""", "_pilihTanggalKunjungan()"))
add(table(["Parameter", "Fungsi"], [
    ["<code class='inline'>initialDate</code>", "Tanggal yang terpilih saat kalender dibuka (besok)."],
    ["<code class='inline'>firstDate</code>", "Batas paling awal (hari ini)."],
    ["<code class='inline'>lastDate</code>", "Batas paling akhir (14 hari ke depan)."],
    ["<code class='inline'>helpText</code>", "Judul di atas kalender."],
    ["<code class='inline'>confirmText / cancelText</code>", "Label tombol konfirmasi / batal."],
    ["<code class='inline'>DateTime(y, m, d)</code>", "Menghilangkan jam agar perbandingan tanggal bersih."],
]))
add(note("<code class='inline'>initialDate</code> wajib berada di antara <code class='inline'>firstDate</code> dan <code class='inline'>lastDate</code>. Jika tidak, Flutter melempar assertion error. Ini jebakan yang sering muncul saat live coding.", "warn", "Jebakan"))

add(h3("10.4 Dialog konfirmasi"))
add(code(r"""
Future<bool?> _tampilkanDialogKonfirmasi(String tanggalStr) {
  return showDialog<bool>(
    context: context,
    barrierDismissible: false,
    builder: (context) {
      return AlertDialog(
        icon: Icon(Icons.medical_information,
            size: 48, color: Color(0xFF0F766E)),
        title: Text('Konfirmasi Pendaftaran Antrean'),
        content: Text('Poli: $_poliDipilih\nJadwal: $tanggalStr'),
        actions: [
          TextButton(
            child: Text('Periksa Kembali'),
            onPressed: () {
              Navigator.pop(context, false);
            },
          ),
          ElevatedButton(
            child: Text('Ya daftar antrean'),
            onPressed: () {
              Navigator.pop(context, true);
            },
          ),
        ],
      );
    },
  );
}
""", "_tampilkanDialogKonfirmasi()"))
add(table(["Bagian", "Fungsi"], [
    ["<code class='inline'>showDialog&lt;bool&gt;</code>", "Dialog yang mengembalikan boolean."],
    ["<code class='inline'>barrierDismissible: false</code>", "Dialog tidak bisa ditutup dengan tap di luar."],
    ["<code class='inline'>Navigator.pop(context, false)</code>", "Tombol batal mengembalikan false."],
    ["<code class='inline'>Navigator.pop(context, true)</code>", "Tombol setuju mengembalikan true."],
]))

add(h3("10.5 SnackBar + aksi batal"))
add(code(r"""
void _tampilkanSnackBarSukses(TiketAntrean tiket) {
  ScaffoldMessenger.of(context).hideCurrentSnackBar();

  ScaffoldMessenger.of(context).showSnackBar(
    SnackBar(
      content: Text('Nomor antrean ${tiket.nomor} berhasil terbit!'),
      behavior: SnackBarBehavior.floating,
      duration: Duration(seconds: 5),
      persist: false,
      action: SnackBarAction(
        label: 'Batalkan',
        textColor: Colors.amberAccent,
        onPressed: () {
          setState(() {
            tiket.isAktif = false;
          });
          ScaffoldMessenger.of(context).hideCurrentSnackBar();
        },
      ),
    ),
  );
}
""", "_tampilkanSnackBarSukses()"))
add(table(["Bagian", "Fungsi"], [
    ["<code class='inline'>hideCurrentSnackBar()</code>", "Menghapus SnackBar sebelumnya agar tidak menumpuk."],
    ["<code class='inline'>behavior: SnackBarBehavior.floating</code>", "SnackBar melayang, tidak menempel bawah."],
    ["<code class='inline'>duration: Duration(seconds: 5)</code>", "Lama tampil 5 detik."],
    ["<code class='inline'>persist: false</code>", "Tidak menetap; otomatis hilang."],
    ["<code class='inline'>SnackBarAction</code>", "Tombol aksi di dalam SnackBar."],
    ["<code class='inline'>tiket.isAktif = false</code>", "Membatalkan tiket dari dalam SnackBar."],
]))

add(h3("10.6 Proses pendaftaran &amp; pembatalan"))
add(code(r"""
Future<void> _prosesPendaftaran() async {
  if (_poliDipilih == null || _tanggalKunjungan == null) return;

  final disetujui = await _tampilkanDialogKonfirmasi(
    '${_tanggalKunjungan!.year}',
  );

  if (disetujui == true) {
    final nomorBaru = _buatNomorAntrean(_poliDipilih!);
    final tiketBaru = TiketAntrean(
      nomor: nomorBaru,
      poli: _poliDipilih!,
      tanggal: _tanggalKunjungan!,
    );

    setState(() {
      _daftarRiwayat.insert(0, tiketBaru);
      _poliDipilih = null;
      _tanggalKunjungan = null;
      _currentIndex = 1;
    });

    _tampilkanSnackBarSukses(tiketBaru);
  }
}

Future<void> _konfirmasiBatalTiket(TiketAntrean tiket) async {
  final disetujui = await showDialog<bool>(
    context: context,
    barrierDismissible: false,
    builder: (context) {
      return AlertDialog(
        icon: Icon(Icons.warning_amber_rounded, size: 48, color: Colors.red),
        title: Text('Batalkan antrean ${tiket.nomor}?'),
        actions: [
          TextButton(
            child: Text('Tidak'),
            onPressed: () => Navigator.pop(context, false),
          ),
          ElevatedButton(
            child: Text('Ya, Batalkan'),
            onPressed: () => Navigator.pop(context, true),
          ),
        ],
      );
    },
  );

  if (disetujui == true) {
    setState(() {
      tiket.isAktif = false;
    });
  }
}
""", "_prosesPendaftaran + _konfirmasiBatalTiket"))
add(table(["Bagian", "Fungsi"], [
    ["<code class='inline'>if (_poliDipilih == null || ...) return;</code>", "Guard clause: hentikan jika data belum lengkap."],
    ["<code class='inline'>await _tampilkanDialogKonfirmasi(...)</code>", "Menunggu jawaban pengguna."],
    ["<code class='inline'>_daftarRiwayat.insert(0, tiketBaru)</code>", "Tiket baru di paling atas."],
    ["<code class='inline'>_currentIndex = 1</code>", "Pindah otomatis ke tab Riwayat."],
    ["<code class='inline'>tiket.isAktif = false</code>", "Menandai tiket dibatalkan."],
]))

add(h3("10.7 Tab beranda &amp; tab riwayat"))
add(code(r"""
class TabBeranda extends StatelessWidget {
  final String? poliDipilih;
  final DateTime? tanggalKunjungan;
  final VoidCallback onPilihPoli;
  final VoidCallback onPilihTanggal;
  final VoidCallback onSubmit;

  // ... constructor required ...

  @override
  Widget build(BuildContext context) {
    final tanggalStr = tanggalKunjungan != null
        ? '${tanggalKunjungan!.day}/${tanggalKunjungan!.month}/${tanggalKunjungan!.year}'
        : 'Belum ditentukan';

    return ListView(
      padding: EdgeInsets.all(16),
      children: [
        // kartu info puskesmas
        Card(
          child: Padding(
            padding: EdgeInsets.all(16),
            child: Column(
              children: [
                ListTile(
                  title: Text('Poli Tujuan'),
                  subtitle: Text(poliDipilih ?? 'Belum dipilih'),
                  trailing: OutlinedButton(
                    child: Text('Pilih'),
                    onPressed: onPilihPoli,
                  ),
                ),
                Divider(),
                ListTile(
                  title: Text('Tanggal Kunjungan'),
                  subtitle: Text(tanggalStr),
                  trailing: OutlinedButton(
                    child: Text('Pilih'),
                    onPressed: onPilihTanggal,
                  ),
                ),
                ElevatedButton.icon(
                  onPressed: onSubmit,
                  icon: Icon(Icons.confirmation_number),
                  label: Text('Ambil Nomor Antrean Poli'),
                ),
              ],
            ),
          ),
        ),
      ],
    );
  }
}
""", "tab_beranda.dart (diringkas)"))
add(code(r"""
class TabRiwayat extends StatelessWidget {
  final List<TiketAntrean> daftarRiwayat;
  final void Function(TiketAntrean) onBatalTiket;

  @override
  Widget build(BuildContext context) {
    if (daftarRiwayat.isEmpty) {
      return Center(child: Text('Belum Ada Riwayat Antrean'));
    }

    return ListView.builder(
      padding: EdgeInsets.all(16),
      itemCount: daftarRiwayat.length,
      itemBuilder: (context, index) {
        final tiket = daftarRiwayat[index];
        return Card(
          child: ListTile(
            leading: Text(tiket.nomor,
                style: TextStyle(fontSize: 20, fontWeight: FontWeight.bold)),
            title: Text(tiket.poli),
            subtitle: Text(
              'Jadwal: ${tiket.tanggal.day}/${tiket.tanggal.month}/${tiket.tanggal.year}',
            ),
            trailing: tiket.isAktif
                ? OutlinedButton(
                    child: Text('Batalkan'),
                    onPressed: () => onBatalTiket(tiket),
                  )
                : Text('Dibatalkan', style: TextStyle(color: Colors.red)),
          ),
        );
      },
    );
  }
}
""", "tab_riwayat.dart"))
add(note("Perhatikan pola <b>trailing kondisional</b>: jika tiket aktif tampilkan tombol Batalkan, jika tidak tampilkan teks 'Dibatalkan'. Ini cara paling ringkas menangani status di UI.", "tip", "Pola"))

add(h3("10.8 TA SILAPJU &mdash; variasi yang lebih lengkap"))
add(h4("A. Bottom sheet dengan DraggableScrollableSheet"))
add(code(r"""
final pilihan = await showModalBottomSheet<String>(
  context: context,
  isScrollControlled: true,
  showDragHandle: true,
  backgroundColor: Colors.white,
  shape: const RoundedRectangleBorder(
    borderRadius: BorderRadius.vertical(top: Radius.circular(24)),
  ),
  builder: (context) {
    return DraggableScrollableSheet(
      expand: false,
      initialChildSize: 0.62,
      minChildSize: 0.4,
      maxChildSize: 0.92,
      builder: (context, scrollController) {
        return ListView(
          controller: scrollController,
          padding: const EdgeInsets.fromLTRB(20, 0, 20, 24),
          children: [
            // daftar kecamatan...
          ],
        );
      },
    );
  },
);
""", "Bottom sheet yang bisa ditarik"))
add(table(["Bagian", "Fungsi"], [
    ["<code class='inline'>isScrollControlled: true</code>", "Mengizinkan sheet lebih tinggi dari setengah layar."],
    ["<code class='inline'>DraggableScrollableSheet</code>", "Sheet yang bisa digeser naik/turun."],
    ["<code class='inline'>initialChildSize / min / max</code>", "Ukuran awal, minimum, maksimum (0&ndash;1 dari tinggi layar)."],
    ["<code class='inline'>scrollController</code>", "Menghubungkan scroll sheet dengan ListView."],
]))

add(h4("B. Date picker untuk tanggal kejadian (masa lalu)"))
add(code(r"""
final sekarang = DateTime.now();
final hariIni = DateTime(sekarang.year, sekarang.month, sekarang.day);

final hasilPilihan = await showDatePicker(
  context: context,
  initialDate: hariIni,
  firstDate: hariIni.subtract(const Duration(days: 30)),
  lastDate: hariIni,
  helpText: 'PILIH TANGGAL KEJADIAN',
  confirmText: 'PILIH',
  cancelText: 'BATAL',
);
""", "Date picker 30 hari ke belakang"))
add(note("Bedakan arah tanggal: <b>pendaftaran</b> biasanya ke depan (<code class='inline'>firstDate: hari ini</code>, <code class='inline'>lastDate: +14 hari</code>); <b>laporan kejadian</b> biasanya ke belakang (<code class='inline'>firstDate: -30 hari</code>, <code class='inline'>lastDate: hari ini</code>).", "key", "Sering ditanya"))

add(h4("C. Validasi manual sebelum dialog"))
add(code(r"""
Future<void> _kirimAduan() async {
  FocusScope.of(context).unfocus();

  if (_alamatController.text.trim().isEmpty) {
    _tampilkanPesan('Alamat lokasi wajib diisi');
    return;
  }
  if (_kecamatanDipilih == null) {
    _tampilkanPesan('Pilih kecamatan lokasi lampu padam');
    return;
  }
  if (_tanggalKejadian == null) {
    _tampilkanPesan('Pilih tanggal kejadian lampu padam');
    return;
  }

  final disetujui = await _tampilkanKonfirmasi();
  if (disetujui != true || !mounted) return;

  final aduanBaru = AduanPju(
    nomor: _buatNomorAduan(),
    alamat: _alamatController.text.trim(),
    kecamatan: _kecamatanDipilih!,
    tanggalKejadian: _tanggalKejadian!,
  );

  setState(() {
    _daftarAduan.insert(0, aduanBaru);
    _alamatController.clear();
    _kecamatanDipilih = null;
    _tanggalKejadian = null;
    _currentIndex = 1;
  });

  _tampilkanSnackBarSukses(aduanBaru);
}
""", "_kirimAduan()"))
add(table(["Bagian", "Fungsi"], [
    ["<code class='inline'>FocusScope.of(context).unfocus()</code>", "Menutup keyboard sebelum memproses."],
    ["<code class='inline'>if (...isEmpty) { pesan; return; }</code>", "Validasi berurutan dengan guard clause."],
    ["<code class='inline'>!mounted</code>", "Mencegah akses context setelah widget hilang."],
    ["<code class='inline'>_alamatController.clear()</code>", "Mengosongkan input setelah berhasil."],
    ["<code class='inline'>_currentIndex = 1</code>", "Pindah ke tab riwayat."],
]))

add(h4("D. Badge pada NavigationBar"))
add(code(r"""
NavigationDestination(
  icon: Badge.count(
    count: _daftarAduan.length,
    isLabelVisible: _daftarAduan.isNotEmpty,
    child: const Icon(Icons.history_outlined),
  ),
  selectedIcon: Badge.count(
    count: _daftarAduan.length,
    isLabelVisible: _daftarAduan.isNotEmpty,
    child: const Icon(Icons.history),
  ),
  label: 'Riwayat',
),
""", "Badge jumlah laporan"))
add(table(["Bagian", "Fungsi"], [
    ["<code class='inline'>Badge.count</code>", "Menampilkan angka kecil di atas ikon."],
    ["<code class='inline'>isLabelVisible</code>", "Menyembunyikan badge saat kosong."],
]))

add(h3("Pola wajib hafal Modul 10"))
add(table(["Kebutuhan", "Bentuk kode"], [
    ["Pilih dari daftar", "<code class='inline'>await showModalBottomSheet&lt;String&gt;(...)</code>"],
    ["Pilih tanggal", "<code class='inline'>await showDatePicker(context: ..., initialDate: ..., firstDate: ..., lastDate: ...)</code>"],
    ["Konfirmasi", "<code class='inline'>await showDialog&lt;bool&gt;(...)</code>"],
    ["Pesan sukses", "<code class='inline'>ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text('...')))</code>"],
    ["Aksi di SnackBar", "<code class='inline'>SnackBarAction(label: '...', onPressed: ...)</code>"],
    ["Tab Material 3", "<code class='inline'>NavigationBar(selectedIndex: ..., onDestinationSelected: ..., destinations: [...])</code>"],
    ["Tangkap pilihan", "<code class='inline'>if (hasil != null) setState(() =&gt; nilai = hasil);</code>"],
]))
add("</section>")

# ============================ MODUL 11 ============================
add(r"""
<section class="module">
<div class="module-head">
  <div class="kicker">Modul 11</div>
  <h2>Audio &amp; Video</h2>
  <div class="desc">Memutar audio lokal dan video lokal/streaming, lengkap dengan lifecycle, slider, dan penanganan error.</div>
  <div class="tags"><span class="tag">audioplayers</span><span class="tag">video_player</span><span class="tag">initState</span><span class="tag">dispose</span><span class="tag">stream</span><span class="tag">seek</span></div>
</div>
""")
add(h3("Urutan pembuatan Modul 11"))
add(r"""
<ol class="steps">
<li>Tambahkan dependency di <code class="inline">pubspec.yaml</code>: <code class="inline">audioplayers</code> dan/atau <code class="inline">video_player</code>.</li>
<li>Daftarkan aset audio/video di bagian <code class="inline">flutter: assets:</code>.</li>
<li>Buat model data (judul, keterangan, path, isStreaming).</li>
<li>Buat halaman audio / video sebagai <code class="inline">StatefulWidget</code>.</li>
<li>Inisialisasi player di <code class="inline">initState()</code>.</li>
<li>Pasang listener durasi, posisi, dan selesai.</li>
<li>Buat tombol play / pause / stop / mute / seek.</li>
<li>Bebaskan player di <code class="inline">dispose()</code>.</li>
<li>Susun daftar media + kontrol dalam <code class="inline">Column</code>.</li>
</ol>
""")
add(note("Aturan emas media player: <b>inisialisasi di initState, bebaskan di dispose</b>. Jika lupa dispose, terjadi memory leak; jika memanggil setState setelah widget dibuang, muncul error &ldquo;setState() called after dispose()&rdquo;.", "key", "Wajib"))

add(h3("11.1 Model audio &amp; video"))
add(code(r"""
class JadwalBel {
  final String namaBel;
  final String waktu;
  final String pathAudio;

  JadwalBel({
    required this.namaBel,
    required this.waktu,
    required this.pathAudio,
  });
}

List<JadwalBel> daftarJadwalBel = [
  JadwalBel(
    namaBel: 'Jam Istirahat Pertama',
    waktu: '09:30 WIB',
    pathAudio: 'audio/istirahat_pertama.mp3',
  ),
  // ...
];

class VideoSekolah {
  final String judul;
  final String keterangan;
  final String sumber;
  final bool isStreaming;

  VideoSekolah({
    required this.judul,
    required this.keterangan,
    required this.sumber,
    required this.isStreaming,
  });
}

List<VideoSekolah> daftarVideoSekolah = [
  VideoSekolah(
    judul: 'Lagu Kebangsaan Indonesia Raya',
    keterangan: 'Video Lokal Sekolah',
    sumber: 'assets/video/indonesia_raya.mp4',
    isStreaming: false,
  ),
  VideoSekolah(
    judul: 'Video Pendidikan 1',
    keterangan: 'Streaming Online',
    sumber: 'https://.../bee.mp4',
    isStreaming: true,
  ),
];
""", "models/jadwal_bel.dart & models/video_sekolah.dart"))
add(table(["Field", "Fungsi"], [
    ["<code class='inline'>pathAudio</code>", "Path relatif di dalam folder assets (tanpa 'assets/')."],
    ["<code class='inline'>sumber</code>", "Bisa path aset atau URL, tergantung <code class='inline'>isStreaming</code>."],
    ["<code class='inline'>isStreaming</code>", "Penentu apakah memakai <code class='inline'>asset()</code> atau <code class='inline'>networkUrl()</code>."],
]))
add(note("Untuk <code class='inline'>audioplayers</code>, <code class='inline'>AssetSource('audio/x.mp3')</code> mengacu ke <code class='inline'>assets/audio/x.mp3</code> yang terdaftar di pubspec. Untuk <code class='inline'>video_player</code>, tulis path lengkap <code class='inline'>'assets/video/x.mp4'</code>. Perbedaan ini sering bikin bingung.", "warn", "Path"))

add(h3("11.2 tab_audio_page.dart &mdash; AudioPlayer lifecycle"))
add(code(r"""
import 'package:audioplayers/audioplayers.dart';

class _TabAudioPageState extends State<TabAudioPage> {
  late final AudioPlayer audioPlayer = AudioPlayer();

  bool isPlaying = false;
  bool isMuted = false;
  Duration totalDuration = Duration.zero;
  Duration currentPosition = Duration.zero;
  int selectedIndex = 0;

  @override
  void initState() {
    super.initState();

    audioPlayer.onDurationChanged.listen((durasi) {
      safeSetState(() {
        totalDuration = durasi;
      });
    });

    audioPlayer.onPositionChanged.listen((posisi) {
      safeSetState(() {
        currentPosition = posisi;
      });
    });

    audioPlayer.onPlayerComplete.listen((event) {
      safeSetState(() {
        isPlaying = false;
        currentPosition = Duration.zero;
      });
    });
  }

  void safeSetState(VoidCallback aksi) {
    if (mounted) {
      setState(aksi);
    }
  }

  @override
  void dispose() {
    audioPlayer.dispose();
    super.dispose();
  }

  Future<void> playBel(String pathAudio) async {
    await audioPlayer.play(AssetSource(pathAudio));
    setState(() {
      isPlaying = true;
    });
  }

  Future<void> pauseBel() async {
    await audioPlayer.pause();
    setState(() {
      isPlaying = false;
    });
  }

  Future<void> stopBel() async {
    await audioPlayer.stop();
    setState(() {
      isPlaying = false;
      currentPosition = Duration.zero;
    });
  }

  Future<void> toggleMute() async {
    if (isMuted) {
      await audioPlayer.setVolume(1.0);
    } else {
      await audioPlayer.setVolume(0.0);
    }
    setState(() {
      isMuted = !isMuted;
    });
  }
}
""", "State audio: init, play, pause, stop, mute, dispose"))
add(table(["Bagian", "Fungsi"], [
    ["<code class='inline'>late final AudioPlayer audioPlayer</code>", "Instance player; dibuat sekali."],
    ["<code class='inline'>onDurationChanged</code>", "Stream durasi total audio."],
    ["<code class='inline'>onPositionChanged</code>", "Stream posisi pemutaran (untuk slider)."],
    ["<code class='inline'>onPlayerComplete</code>", "Dipanggil saat audio selesai."],
    ["<code class='inline'>safeSetState</code>", "Cek <code class='inline'>mounted</code> sebelum setState."],
    ["<code class='inline'>audioPlayer.dispose()</code>", "Membebaskan resource."],
    ["<code class='inline'>play(AssetSource(path))</code>", "Memutar audio dari aset."],
    ["<code class='inline'>pause() / stop()</code>", "Jeda / hentikan dan reset posisi."],
    ["<code class='inline'>setVolume(0/1)</code>", "Mute / unmute."],
]))

add(h3("11.3 Slider durasi + seek"))
add(code(r"""
Widget buildDurationSlider() {
  double maksDetik = totalDuration.inSeconds.toDouble();
  double posisiDetik = currentPosition.inSeconds.toDouble();
  if (posisiDetik > maksDetik) {
    posisiDetik = maksDetik;
  }

  return Slider(
    min: 0,
    max: maksDetik > 0 ? maksDetik : 1,
    value: posisiDetik,
    onChanged: (nilaiBaru) async {
      await audioPlayer.seek(Duration(seconds: nilaiBaru.toInt()));
    },
  );
}

String formatDuration(Duration d) {
  String menit = d.inMinutes.remainder(60).toString().padLeft(2, '0');
  String detik = d.inSeconds.remainder(60).toString().padLeft(2, '0');
  return '$menit:$detik';
}
""", "Slider + format waktu"))
add(table(["Bagian", "Fungsi"], [
    ["<code class='inline'>totalDuration.inSeconds</code>", "Durasi total dalam detik."],
    ["<code class='inline'>max: maksDetik &gt; 0 ? maksDetik : 1</code>", "Mencegah max 0 (Slider error)."],
    ["<code class='inline'>audioPlayer.seek(...)</code>", "Melompat ke posisi tertentu."],
    ["<code class='inline'>remainder(60)</code>", "Mengambil sisa detik setelah menit."],
    ["<code class='inline'>padLeft(2, '0')</code>", "Format 2 digit: 05:03."],
]))
add(note("Jika <code class='inline'>max</code> Slider bernilai 0, Flutter error karena nilai <code class='inline'>value</code> harus di antara min dan max. Selalu beri fallback <code class='inline'>max: 1</code> saat durasi belum terbaca.", "warn", "Jebakan"))

add(h3("11.4 tab_video_page.dart &mdash; VideoPlayer lifecycle"))
add(code(r"""
import 'package:video_player/video_player.dart';

class _TabVideoPageState extends State<TabVideoPage> {
  VideoPlayerController? videoController;
  bool isReady = false;
  int selectedIndex = 0;

  @override
  void initState() {
    super.initState();
    loadVideo(daftarVideoSekolah[selectedIndex]);
  }

  void loadVideo(VideoSekolah video) {
    if (video.isStreaming) {
      videoController = VideoPlayerController.networkUrl(
        Uri.parse(video.sumber),
      );
    } else {
      videoController = VideoPlayerController.asset(video.sumber);
    }

    videoController?.initialize().then((_) {
      if (mounted) {
        setState(() {
          isReady = true;
        });
      }
    });
  }

  void selectVideo(int index) {
    videoController?.dispose();
    setState(() {
      selectedIndex = index;
    });
    loadVideo(daftarVideoSekolah[index]);
  }

  @override
  void dispose() {
    videoController?.dispose();
    super.dispose();
  }
}
""", "Inisialisasi & pemilihan video"))
add(table(["Bagian", "Fungsi"], [
    ["<code class='inline'>VideoPlayerController? videoController</code>", "Null sampai video dimuat."],
    ["<code class='inline'>VideoPlayerController.asset(...)</code>", "Video dari aset lokal."],
    ["<code class='inline'>VideoPlayerController.networkUrl(Uri.parse(...))</code>", "Video dari internet."],
    ["<code class='inline'>initialize().then(...)</code>", "Menunggu video siap, lalu set isReady."],
    ["<code class='inline'>if (mounted)</code>", "Mencegah setState setelah widget hilang."],
    ["<code class='inline'>dispose()</code>", "Membebaskan controller lama saat ganti video / keluar."],
]))

add(h3("11.5 Tampilan video + kontrol"))
add(code(r"""
Widget buildVideoPlayer() {
  if (!isReady || videoController == null) {
    return SizedBox(
      height: 180,
      child: Center(child: CircularProgressIndicator()),
    );
  }
  return ClipRRect(
    borderRadius: BorderRadius.circular(10),
    child: AspectRatio(
      aspectRatio: videoController!.value.aspectRatio,
      child: VideoPlayer(videoController!),
    ),
  );
}

Widget buildBufferingIndicator() {
  if (videoController?.value.isBuffering ?? false) {
    return Padding(
      padding: EdgeInsets.only(top: 8),
      child: Text('Memuat streaming video...'),
    );
  }
  return SizedBox.shrink();
}

Widget buildVideoProgress() {
  if (!isReady || videoController == null) {
    return SizedBox.shrink();
  }
  return VideoProgressIndicator(videoController!, allowScrubbing: true);
}

void togglePlayPause() {
  if (!isReady || videoController == null) return;
  setState(() {
    if (videoController!.value.isPlaying) {
      videoController!.pause();
    } else {
      videoController!.play();
    }
  });
}

Future<void> seekSeconds(int offsetSeconds) async {
  if (!isReady || videoController == null) return;
  Duration currentPosition = videoController!.value.position;
  Duration targetPosition = currentPosition + Duration(seconds: offsetSeconds);
  if (targetPosition < Duration.zero) {
    targetPosition = Duration.zero;
  } else if (targetPosition > videoController!.value.duration) {
    targetPosition = videoController!.value.duration;
  }
  await videoController!.seekTo(targetPosition);
}
""", "Player, progress, play/pause, seek"))
add(table(["Bagian", "Fungsi"], [
    ["<code class='inline'>AspectRatio</code>", "Menjaga rasio video agar tidak gepeng."],
    ["<code class='inline'>VideoPlayer(controller)</code>", "Menampilkan frame video."],
    ["<code class='inline'>value.isBuffering</code>", "Indikator loading streaming."],
    ["<code class='inline'>VideoProgressIndicator</code>", "Progress bar video."],
    ["<code class='inline'>allowScrubbing: true</code>", "Bisa digeser untuk seek."],
    ["<code class='inline'>value.isPlaying</code>", "Status play/pause."],
    ["<code class='inline'>pause() / play()</code>", "Kontrol pemutaran."],
    ["<code class='inline'>seekTo(target)</code>", "Lompat ke durasi target."],
    ["<code class='inline'>clamp</code> manual", "Mencegah seek ke luar durasi."],
]))
add(note("Untuk video, <b>selalu cek <code class='inline'>isReady</code></b> sebelum menampilkan <code class='inline'>VideoPlayer</code> atau memanggil play/seek. Tanpa cek ini, aplikasi bisa crash karena controller belum siap.", "warn", "Wajib"))

add(h3("11.6 TA Transjakarta &mdash; penyempurnaan"))
add(table(["Aspek", "Template", "TA Transjakarta"], [
    ["Tab audio/video", "<code class='inline'>BottomNavigationBar</code> + <code class='inline'>body: indeks == 0 ? ... : ...</code>", "<code class='inline'>IndexedStack</code> + tab lazy (baru dibuat saat dibuka)."],
    ["Audio", "play, pause, stop, mute", "Tambah <code class='inline'>resume()</code>, state <code class='inline'>sedangDijeda</code>, dan <code class='inline'>sedangMenggeser</code> agar slider tidak lompat."],
    ["Video", "play/pause, seek 5 detik", "Tambah listener <code class='inline'>addListener(perbaruiTampilan)</code>, error handling <code class='inline'>try-catch</code>, dan tombol coba lagi."],
    ["Video error", "Belum ada", "Tampilkan pesan + <code class='inline'>Icons.wifi_off</code> + tombol retry."],
    ["Video progress", "<code class='inline'>VideoProgressIndicator</code>", "Ditambah warna kustom dan padding."],
]))
add(code(r"""
// Potongan penting TA: listener + error handling
Future<void> muatVideo(VideoLayanan video) async {
  VideoPlayerController? kontrolLama = kontrolVideo;
  kontrolVideo = null;
  videoSiap = false;
  pesanError = null;
  kontrolLama?.removeListener(perbaruiTampilan);
  kontrolLama?.dispose();

  VideoPlayerController kontrolBaru;
  if (video.isStreaming) {
    kontrolBaru = VideoPlayerController.networkUrl(Uri.parse(video.sumber));
  } else {
    kontrolBaru = VideoPlayerController.asset(video.sumber);
  }
  kontrolVideo = kontrolBaru;
  kontrolBaru.addListener(perbaruiTampilan);

  try {
    await kontrolBaru.initialize();
    if (!mounted || !identical(kontrolVideo, kontrolBaru)) return;
    setState(() {
      videoSiap = true;
    });
  } catch (error) {
    if (!mounted || !identical(kontrolVideo, kontrolBaru)) return;
    setState(() {
      pesanError = 'Video gagal dimuat. Periksa koneksi internet lalu coba lagi.';
    });
  }
}
""", "TA: muatVideo dengan error handling"))
add(table(["Bagian", "Fungsi"], [
    ["<code class='inline'>kontrolLama?.removeListener(...)</code>", "Melepas listener lama sebelum dibuang."],
    ["<code class='inline'>kontrolLama?.dispose()</code>", "Membebaskan controller lama."],
    ["<code class='inline'>addListener(perbaruiTampilan)</code>", "Memperbarui UI saat posisi/status video berubah."],
    ["<code class='inline'>try-catch</code>", "Menangani video gagal dimuat."],
    ["<code class='inline'>identical(kontrolVideo, kontrolBaru)</code>", "Memastikan controller yang selesai init masih yang aktif."],
]))
add(note("Pola <b>identical</b> mencegah race condition: jika pengguna cepat mengganti video, hasil initialize video lama tidak boleh menimpa state video baru. Ini nilai plus saat ujian.", "tip", "Nilai plus"))

add(h3("Pola wajib hafal Modul 11"))
add(table(["Kebutuhan", "Bentuk kode"], [
    ["Buat player", "<code class='inline'>late final AudioPlayer player = AudioPlayer();</code>"],
    ["Putar aset", "<code class='inline'>player.play(AssetSource('audio/x.mp3'));</code>"],
    ["Jeda", "<code class='inline'>player.pause();</code>"],
    ["Stop", "<code class='inline'>player.stop();</code>"],
    ["Seek", "<code class='inline'>player.seek(Duration(seconds: x));</code>"],
    ["Mute", "<code class='inline'>player.setVolume(0);</code>"],
    ["Video aset", "<code class='inline'>VideoPlayerController.asset('assets/video/x.mp4');</code>"],
    ["Video network", "<code class='inline'>VideoPlayerController.networkUrl(Uri.parse(url));</code>"],
    ["Inisialisasi", "<code class='inline'>await controller.initialize();</code>"],
    ["Tampilkan", "<code class='inline'>AspectRatio(aspectRatio: c.value.aspectRatio, child: VideoPlayer(c))</code>"],
    ["Bebaskan", "<code class='inline'>controller.dispose();</code>"],
]))
add("</section>")

# ============================ LAMPIRAN ============================
add(r"""
<section class="module">
<div class="module-head">
  <div class="kicker">Lampiran A</div>
  <h2>Live Coding Kit</h2>
  <div class="desc">Urutan universal, snippet siap tempel, error umum, dan checklist sebelum ujian.</div>
  <div class="tags"><span class="tag">urutan universal</span><span class="tag">snippet</span><span class="tag">error</span><span class="tag">checklist</span></div>
</div>
""")

add(h3("A.1 Urutan universal membuat aplikasi Flutter"))
add(r"""
<ol class="steps">
<li><b>Buat proyek:</b> <code class="inline">flutter create nama_project</code> lalu masuk folder.</li>
<li><b>Atur pubspec:</b> tambahkan dependency dan aset (perhatikan indentasi YAML).</li>
<li><b>Ambil dependency:</b> <code class="inline">flutter pub get</code>.</li>
<li><b>Model:</b> buat <code class="inline">lib/models/</code> berisi class data.</li>
<li><b>Data dummy:</b> buat <code class="inline">lib/data/</code> berisi <code class="inline">List&lt;Model&gt;</code>.</li>
<li><b>Entry point:</b> <code class="inline">main.dart</code> + <code class="inline">MaterialApp</code> + tema + <code class="inline">home</code>.</li>
<li><b>Halaman:</b> buat <code class="inline">Scaffold</code> + <code class="inline">AppBar</code> + <code class="inline">body</code>.</li>
<li><b>Komponen:</b> pecah bagian besar menjadi method / widget terpisah.</li>
<li><b>State &amp; event:</b> tambahkan <code class="inline">StatefulWidget</code>, <code class="inline">setState</code>, dan handler tombol.</li>
<li><b>Navigasi:</b> hubungkan halaman dengan <code class="inline">push</code> / <code class="inline">pop</code> / tab.</li>
<li><b>Feedback:</b> tambahkan dialog, SnackBar, dan validasi.</li>
<li><b>Uji:</b> jalankan <code class="inline">flutter run</code>, cek overflow dan tombol.</li>
</ol>
""")

add(h3("A.2 Snippet siap tempel"))
add(h4("1. Halaman dasar"))
add(code(r"""
class HalamanSaya extends StatelessWidget {
  const HalamanSaya({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Judul')),
      body: SingleChildScrollView(
        padding: const EdgeInsets.all(16),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            const Text('Isi halaman'),
          ],
        ),
      ),
    );
  }
}
""", "Scaffold + scroll + column"))
add(h4("2. ListView.builder"))
add(code(r"""
ListView.builder(
  itemCount: data.length,
  itemBuilder: (context, index) {
    final item = data[index];
    return Card(
      child: ListTile(
        title: Text(item.nama),
        subtitle: Text(item.keterangan),
        trailing: const Icon(Icons.chevron_right),
      ),
    );
  },
)
""", "Daftar data"))
add(h4("3. GridView.builder"))
add(code(r"""
GridView.builder(
  physics: const NeverScrollableScrollPhysics(),
  shrinkWrap: true,
  itemCount: data.length,
  gridDelegate: const SliverGridDelegateWithFixedCrossAxisCount(
    crossAxisCount: 2,
    crossAxisSpacing: 12,
    mainAxisSpacing: 12,
    childAspectRatio: 1,
  ),
  itemBuilder: (context, index) {
    return Card(child: Center(child: Text(data[index].nama)));
  },
)
""", "Grid 2 kolom"))
add(h4("4. Navigasi + kirim &amp; balik data"))
add(code(r"""
// kirim
final hasil = await Navigator.push(
  context,
  MaterialPageRoute(builder: (_) => HalamanDetail(data: item)),
);

// terima
if (hasil != null) {
  setState(() {
    daftar.insert(0, hasil);
  });
}

// di halaman detail, kembalikan data
Navigator.pop(context, 'hasil transaksi');
""", "Push + await + pop"))
add(h4("5. Dialog konfirmasi"))
add(code(r"""
final ya = await showDialog<bool>(
  context: context,
  barrierDismissible: false,
  builder: (context) => AlertDialog(
    title: const Text('Konfirmasi'),
    content: const Text('Yakin ingin melanjutkan?'),
    actions: [
      TextButton(
        onPressed: () => Navigator.pop(context, false),
        child: const Text('Batal'),
      ),
      FilledButton(
        onPressed: () => Navigator.pop(context, true),
        child: const Text('Ya'),
      ),
    ],
  ),
);

if (ya == true) {
  // lanjutkan
}
""", "showDialog&lt;bool&gt;"))
add(h4("6. SnackBar"))
add(code(r"""
ScaffoldMessenger.of(context)
  ..hideCurrentSnackBar()
  ..showSnackBar(
    SnackBar(
      content: const Text('Berhasil disimpan'),
      behavior: SnackBarBehavior.floating,
      duration: const Duration(seconds: 3),
    ),
  );
""", "Pesan singkat"))
add(h4("7. Form + validator"))
add(code(r"""
final _formKey = GlobalKey<FormState>();
final _nama = TextEditingController();

@override
void dispose() {
  _nama.dispose();
  super.dispose();
}

Form(
  key: _formKey,
  child: Column(
    children: [
      TextFormField(
        controller: _nama,
        decoration: const InputDecoration(labelText: 'Nama'),
        validator: (v) {
          if (v == null || v.trim().isEmpty) return 'Nama wajib diisi';
          return null;
        },
      ),
      ElevatedButton(
        onPressed: () {
          if (_formKey.currentState?.validate() ?? false) {
            // kirim
          }
        },
        child: const Text('Simpan'),
      ),
    ],
  ),
)
""", "Form validasi"))
add(h4("8. Audio player"))
add(code(r"""
late final AudioPlayer player = AudioPlayer();

@override
void initState() {
  super.initState();
  player.onDurationChanged.listen((d) => setState(() => total = d));
  player.onPositionChanged.listen((p) => setState(() => posisi = p));
}

@override
void dispose() {
  player.dispose();
  super.dispose();
}

Future<void> putar() async {
  await player.play(AssetSource('audio/bel.mp3'));
  setState(() => isPlaying = true);
}
""", "Audio minimal"))
add(h4("9. Video player"))
add(code(r"""
VideoPlayerController? controller;
bool siap = false;

@override
void initState() {
  super.initState();
  controller = VideoPlayerController.asset('assets/video/video.mp4');
  controller!.initialize().then((_) {
    if (mounted) setState(() => siap = true);
  });
}

@override
void dispose() {
  controller?.dispose();
  super.dispose();
}

// tampilan
if (!siap) return const CircularProgressIndicator();
return AspectRatio(
  aspectRatio: controller!.value.aspectRatio,
  child: VideoPlayer(controller!),
);
""", "Video minimal"))

add(h3("A.3 Error umum &amp; solusi"))
add(table(["Gejala / pesan error", "Penyebab", "Solusi"], [
    ["RenderFlex overflowed by ... pixels", "Column/Row terlalu penuh.", "Bungkus dengan <code class='inline'>Expanded</code>, <code class='inline'>SingleChildScrollView</code>, atau perkecil padding."],
    ["Vertical viewport was given unbounded height", "ListView/GridView di dalam Column tanpa batas.", "Pakai <code class='inline'>shrinkWrap: true</code> + <code class='inline'>NeverScrollableScrollPhysics()</code>."],
    ["setState() called after dispose()", "Async selesai setelah halaman ditutup.", "Cek <code class='inline'>if (mounted)</code> sebelum setState."],
    ["Unable to load asset", "Path aset salah / belum terdaftar.", "Cek pubspec <code class='inline'>assets:</code> dan path (huruf besar/kecil)."],
    ["Undefined name / class", "Import kurang atau path salah.", "Tambahkan import relatif yang benar."],
    ["The argument type ... can't be assigned", "Tipe data tidak cocok.", "Cek tipe field, cast, atau parsing."],
    ["Required named parameter not provided", "Lupa mengisi parameter <code class='inline'>required</code>.", "Isi semua parameter wajib."],
    ["Null check operator used on a null value", "Memakai <code class='inline'>!</code> pada data null.", "Cek null dulu atau beri nilai default."],
    ["initialDate must be on or after firstDate", "Tanggal awal di luar rentang.", "Samakan rentang <code class='inline'>firstDate</code> / <code class='inline'>lastDate</code>."],
    ["Video player not initialized", "Play/seek sebelum <code class='inline'>initialize()</code>.", "Cek <code class='inline'>isReady</code> dulu."],
    ["Slider value out of range", "<code class='inline'>max</code> 0 atau value &gt; max.", "Fallback <code class='inline'>max: 1</code> dan clamp value."],
    ["YAML parse error", "Indentasi pubspec salah.", "Gunakan spasi konsisten, jangan tab."],
]))

add(h3("A.4 Checklist 10 menit sebelum live coding"))
add(r"""
<div class="two-col">
<div>
<h4 class="mini">Struktur</h4>
<ul>
<li>Model sudah punya constructor <code class="inline">required</code>.</li>
<li>Data dummy berupa <code class="inline">List&lt;Model&gt;</code>.</li>
<li>Halaman pertama terpasang di <code class="inline">home</code>.</li>
<li>Setiap halaman punya <code class="inline">Scaffold</code>.</li>
<li>Bagian besar dipecah jadi method.</li>
</ul>
<h4 class="mini">State &amp; event</h4>
<ul>
<li>Data yang berubah disimpan di <code class="inline">State</code>.</li>
<li>Semua perubahan dibungkus <code class="inline">setState</code>.</li>
<li>Tombol punya <code class="inline">onPressed</code>.</li>
<li>Input memakai <code class="inline">TextEditingController</code> + <code class="inline">dispose</code>.</li>
<li>Form memakai <code class="inline">GlobalKey&lt;FormState&gt;</code>.</li>
</ul>
</div>
<div>
<h4 class="mini">Navigasi</h4>
<ul>
<li><code class="inline">push</code> untuk maju, <code class="inline">pop</code> untuk kembali.</li>
<li>Data dikirim lewat constructor.</li>
<li>Data balikan ditangkap <code class="inline">await</code>.</li>
<li>Login/logout memakai <code class="inline">pushReplacement</code>.</li>
<li>Tab memakai <code class="inline">BottomNavigationBar</code> / <code class="inline">NavigationBar</code>.</li>
</ul>
<h4 class="mini">Media &amp; kualitas</h4>
<ul>
<li>Player diinisialisasi di <code class="inline">initState</code>.</li>
<li>Player dibebaskan di <code class="inline">dispose</code>.</li>
<li>Cek <code class="inline">mounted</code> sebelum setState async.</li>
<li>Tidak ada overflow (cek layar kecil).</li>
<li>Ada empty state dan pesan error.</li>
</ul>
</div>
</div>
""")

add(h3("A.5 Jika diminta ... jawab dengan ..."))
add(table(["Perintah soal", "Jawaban pola"], [
    ["Buat class/model", "Field + constructor <code class='inline'>required</code> + (opsional) getter."],
    ["Tampilkan banyak data", "<code class='inline'>ListView.builder</code> + <code class='inline'>ListTile</code> / <code class='inline'>Card</code>."],
    ["Tampilkan grid 2 kolom", "<code class='inline'>GridView.builder</code> + <code class='inline'>crossAxisCount: 2</code>."],
    ["Pindah halaman", "<code class='inline'>Navigator.push(MaterialPageRoute(...))</code>."],
    ["Kembali + kirim hasil", "<code class='inline'>Navigator.pop(context, hasil)</code> + <code class='inline'>await</code>."],
    ["Pilih dari daftar", "<code class='inline'>showModalBottomSheet&lt;String&gt;</code> + <code class='inline'>Navigator.pop(context, nilai)</code>."],
    ["Pilih tanggal", "<code class='inline'>showDatePicker</code> + <code class='inline'>setState</code>."],
    ["Konfirmasi", "<code class='inline'>showDialog&lt;bool&gt;</code> + <code class='inline'>pop(true/false)</code>."],
    ["Pesan sukses", "<code class='inline'>SnackBar</code> lewat <code class='inline'>ScaffoldMessenger</code>."],
    ["Input teks", "<code class='inline'>TextEditingController</code> + <code class='inline'>TextField</code>."],
    ["Validasi form", "<code class='inline'>Form</code> + <code class='inline'>GlobalKey&lt;FormState&gt;</code> + <code class='inline'>validator</code>."],
    ["Putar audio", "<code class='inline'>AudioPlayer.play(AssetSource(...))</code> + <code class='inline'>dispose</code>."],
    ["Putar video", "<code class='inline'>VideoPlayerController.asset/networkUrl</code> + <code class='inline'>initialize</code> + <code class='inline'>AspectRatio</code>."],
    ["Tab navigation", "<code class='inline'>BottomNavigationBar</code> / <code class='inline'>NavigationBar</code> + <code class='inline'>IndexedStack</code>."],
    ["Halaman bisa scroll", "<code class='inline'>SingleChildScrollView</code> / <code class='inline'>ListView</code>."],
    ["Dua kartu sejajar", "<code class='inline'>Row(children: [Expanded(...), Expanded(...)])</code>."],
    ["Badge menimpa gambar", "<code class='inline'>Stack(clipBehavior: Clip.none, children: [..., Positioned(...)])</code>."],
    ["Filter pencarian", "<code class='inline'>data.where((e) =&gt; e.nama.toLowerCase().contains(kunci)).toList()</code>."],
]))

add(h3("A.6 Rumus menghitung cepat saat ujian"))
add(table(["Yang ditanya", "Cara cepat"], [
    ["Jumlah data", "<code class='inline'>list.length</code>"],
    ["Data unik", "<code class='inline'>list.toSet().length</code>"],
    ["Data terbaru di atas", "<code class='inline'>list.insert(0, item)</code>"],
    ["Hapus data", "<code class='inline'>list.remove(item)</code> / <code class='inline'>removeAt(index)</code>"],
    ["Cari data", "<code class='inline'>list.where((e) =&gt; kondisi).toList()</code>"],
    ["Cek kosong", "<code class='inline'>list.isEmpty</code> / <code class='inline'>list.isNotEmpty</code>"],
    ["Format 2 digit", "<code class='inline'>nilai.toString().padLeft(2, '0')</code>"],
    ["String ke int", "<code class='inline'>int.parse(teks)</code>"],
    ["String ke double", "<code class='inline'>double.parse(teks)</code>"],
    ["Angka ke String", "<code class='inline'>nilai.toString()</code>"],
    ["Tanggal hari ini", "<code class='inline'>DateTime.now()</code>"],
    ["Selisih hari", "<code class='inline'>tanggal2.difference(tanggal1).inDays</code>"],
]))

add(r"""
<div class="note key" style="margin-top:16px;">
  <b>Pesan terakhir:</b> saat live coding, kamu tidak dinilai karena menghafal semua baris.
  Kamu dinilai karena tahu <b>urutan</b>, bisa memilih <b>widget/method yang tepat</b>, dan mampu
  menjelaskan <b>mengapa</b> kode itu ditulis. Kuasai pola di halaman ini, lalu latih menulis
  satu aplikasi kecil dari nol tanpa melihat contekan.
</div>
<div class="footer-note">
  Cheat Sheet DPPB Modul 1&ndash;11 &middot; disusun dari seluruh file <i>.dart</i> pada folder praktikum.
  Gunakan sebagai ringkasan belajar; tetap utamakan memahami alur kode.
</div>
</section>
""")

# @@CONTENT@@

render()
