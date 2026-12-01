class VideoSekolah {
  final String judul;
  final String keterangan;
  final String sumber;
  final bool isStreaming;

  // TODO 14: Lengkapi constructor VideoSekolah dengan required parameter
  VideoSekolah({
    required this.judul,
    required this.keterangan,
    required this.sumber,
    required this.isStreaming,
  });
}

// TODO 15: Isi daftarVideoSekolah untuk video lokal dan video streaming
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
    sumber:
        'https://flutter.github.io/assets-for-api-docs/assets/videos/bee.mp4',
    isStreaming: true,
  ),
];

//kesimpulan: Kode ini mendefinisikan model `VideoSekolah` yang merepresentasikan video sekolah dengan atribut judul, keterangan, sumber, dan status streaming. Selain itu, terdapat daftar `daftarVideoSekolah` yang berisi contoh video lokal dan video streaming untuk digunakan dalam aplikasi.