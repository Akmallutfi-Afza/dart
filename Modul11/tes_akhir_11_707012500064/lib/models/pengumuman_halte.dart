class PengumumanHalte {
  final String namaHalte;
  final String keterangan;
  final String pathAudio;

  PengumumanHalte({
    required this.namaHalte,
    required this.keterangan,
    required this.pathAudio,
  });
}

List<PengumumanHalte> daftarPengumumanHalte = [
  PengumumanHalte(
    namaHalte: 'Halte Blok M',
    keterangan: 'Koridor 1 - titik awal keberangkatan',
    pathAudio: 'audio/pengumuman_blok_m.mp3',
  ),
  PengumumanHalte(
    namaHalte: 'Halte Bundaran HI',
    keterangan: 'Koridor 1 - kawasan Sudirman',
    pathAudio: 'audio/pengumuman_bundaran_hi.mp3',
  ),
  PengumumanHalte(
    namaHalte: 'Halte Dukuh Atas',
    keterangan: 'Koridor 1 - transit LRT dan KRL',
    pathAudio: 'audio/pengumuman_dukuh_atas.mp3',
  ),
  PengumumanHalte(
    namaHalte: 'Halte Monas',
    keterangan: 'Koridor 1 - menuju Stasiun Kota',
    pathAudio: 'audio/pengumuman_monas.mp3',
  ),
];
