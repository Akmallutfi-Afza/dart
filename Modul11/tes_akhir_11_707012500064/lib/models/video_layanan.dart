class VideoLayanan {
  final String judul;
  final String keterangan;
  final String sumber;
  final bool isStreaming;

  VideoLayanan({
    required this.judul,
    required this.keterangan,
    required this.sumber,
    required this.isStreaming,
  });
}

List<VideoLayanan> daftarVideoLayanan = [
  VideoLayanan(
    judul: 'Panduan Tap Kartu',
    keterangan: 'Video lokal - tata cara tap kartu di halte',
    sumber: 'assets/video/panduan_tap_kartu.mp4',
    isStreaming: false,
  ),
  VideoLayanan(
    judul: 'Kondisi Jalur Koridor 1',
    keterangan: 'Video streaming - pantauan halte dan jalur koridor',
    sumber: 'https://upload.wikimedia.org/wikipedia/commons/transcoded/0/06/Pejuang_Tol_Kebon_Jeruk_-_Part_1_%28T11%29_Poris_Plawad-Bundaran_Senayan_%28short_documentary%29.webm/Pejuang_Tol_Kebon_Jeruk_-_Part_1_%28T11%29_Poris_Plawad-Bundaran_Senayan_%28short_documentary%29.webm.480p.vp9.webm',
    isStreaming: true,
  ),
];
