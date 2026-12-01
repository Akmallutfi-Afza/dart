import 'package:flutter/material.dart';
import 'package:video_player/video_player.dart';

import '../models/video_layanan.dart';

class TabVideoPage extends StatefulWidget {
  final int indeksAwal;

  const TabVideoPage({super.key, this.indeksAwal = 0});

  @override
  State<TabVideoPage> createState() {
    return _TabVideoPageState();
  }
}

class _TabVideoPageState extends State<TabVideoPage> {
  VideoPlayerController? kontrolVideo;
  bool videoSiap = false;
  int indeksTerpilih = 0;
  String? pesanError;

  @override
  void initState() {
    super.initState();
    indeksTerpilih = widget.indeksAwal;
    muatVideo(daftarVideoLayanan[indeksTerpilih]);
  }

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
      if (!mounted || !identical(kontrolVideo, kontrolBaru)) {
        return;
      }
      setState(() {
        videoSiap = true;
      });
    } catch (error) {
      if (!mounted || !identical(kontrolVideo, kontrolBaru)) {
        return;
      }
      setState(() {
        pesanError =
            'Video gagal dimuat. Periksa koneksi internet lalu coba lagi.';
      });
    }
  }

  void perbaruiTampilan() {
    if (mounted) {
      setState(() {});
    }
  }

  void pilihVideo(int index) {
    setState(() {
      indeksTerpilih = index;
    });
    muatVideo(daftarVideoLayanan[index]);
  }

  @override
  void dispose() {
    kontrolVideo?.removeListener(perbaruiTampilan);
    kontrolVideo?.dispose();
    super.dispose();
  }

  Widget buildVideoPlayer() {
    if (pesanError != null) {
      return Container(
        height: 210,
        width: double.infinity,
        padding: EdgeInsets.all(16),
        decoration: BoxDecoration(
          color: Colors.black87,
          borderRadius: BorderRadius.circular(10),
        ),
        child: Column(
          mainAxisAlignment: MainAxisAlignment.center,
          children: [
            Icon(Icons.wifi_off, color: Colors.white70, size: 36),
            SizedBox(height: 8),
            Text(
              pesanError!,
              textAlign: TextAlign.center,
              style: TextStyle(color: Colors.white70, fontSize: 12),
            ),
            TextButton(
              onPressed: () {
                pilihVideo(indeksTerpilih);
              },
              child: Text('Coba lagi'),
            ),
          ],
        ),
      );
    }

    if (!videoSiap || kontrolVideo == null) {
      return SizedBox(
        height: 210,
        child: Center(child: CircularProgressIndicator()),
      );
    }

    return AspectRatio(
      aspectRatio: kontrolVideo!.value.aspectRatio,
      child: VideoPlayer(kontrolVideo!),
    );
  }

  Widget buildIndikatorBuffering() {
    bool sedangBuffering = kontrolVideo?.value.isBuffering ?? false;
    if (!videoSiap || !sedangBuffering) {
      return SizedBox.shrink();
    }
    return Padding(
      padding: EdgeInsets.only(top: 8),
      child: Row(
        mainAxisAlignment: MainAxisAlignment.center,
        children: [
          SizedBox(
            width: 14,
            height: 14,
            child: CircularProgressIndicator(strokeWidth: 2),
          ),
          SizedBox(width: 8),
          Text(
            'Memuat video...',
            style: TextStyle(fontSize: 12, color: Colors.black54),
          ),
        ],
      ),
    );
  }

  Widget buildProgresVideo() {
    if (!videoSiap || kontrolVideo == null) {
      return SizedBox.shrink();
    }
    return VideoProgressIndicator(
      kontrolVideo!,
      allowScrubbing: true,
      padding: EdgeInsets.symmetric(vertical: 8),
      colors: VideoProgressColors(
        playedColor: Color(0xFF00539F),
        bufferedColor: Color(0xFFBBD7F0),
        backgroundColor: Colors.grey.shade300,
      ),
    );
  }

  void ubahPutarJeda() {
    if (!videoSiap || kontrolVideo == null) {
      return;
    }
    setState(() {
      if (kontrolVideo!.value.isPlaying) {
        kontrolVideo!.pause();
      } else {
        kontrolVideo!.play();
      }
    });
  }

  Future<void> geserDetik(int offsetDetik) async {
    if (!videoSiap || kontrolVideo == null) {
      return;
    }
    Duration posisiBaru =
        kontrolVideo!.value.position + Duration(seconds: offsetDetik);
    if (posisiBaru < Duration.zero) {
      posisiBaru = Duration.zero;
    } else if (posisiBaru > kontrolVideo!.value.duration) {
      posisiBaru = kontrolVideo!.value.duration;
    }
    await kontrolVideo!.seekTo(posisiBaru);
  }

  String formatDurasi(Duration durasi) {
    String menit = durasi.inMinutes.remainder(60).toString().padLeft(2, '0');
    String detik = durasi.inSeconds.remainder(60).toString().padLeft(2, '0');
    return '$menit:$detik';
  }

  @override
  Widget build(BuildContext context) {
    VideoLayanan videoAktif = daftarVideoLayanan[indeksTerpilih];
    bool sedangMemutar = videoSiap && (kontrolVideo?.value.isPlaying ?? false);
    Duration posisiVideo = kontrolVideo?.value.position ?? Duration.zero;
    Duration durasiVideo = kontrolVideo?.value.duration ?? Duration.zero;

    return Padding(
      padding: EdgeInsets.all(16),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Card(
            elevation: 2,
            child: Padding(
              padding: EdgeInsets.all(12),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  buildVideoPlayer(),
                  buildIndikatorBuffering(),
                  buildProgresVideo(),
                  Row(
                    mainAxisAlignment: MainAxisAlignment.spaceBetween,
                    children: [
                      Text(
                        formatDurasi(posisiVideo),
                        style: TextStyle(fontSize: 12),
                      ),
                      Text(
                        formatDurasi(durasiVideo),
                        style: TextStyle(fontSize: 12),
                      ),
                    ],
                  ),
                  SizedBox(height: 8),
                  Text(
                    videoAktif.judul,
                    style: TextStyle(fontSize: 16, fontWeight: FontWeight.bold),
                  ),
                  Text(
                    videoAktif.keterangan,
                    style: TextStyle(fontSize: 13, color: Colors.black54),
                  ),
                  SizedBox(height: 12),
                  Row(
                    mainAxisAlignment: MainAxisAlignment.center,
                    children: [
                      OutlinedButton.icon(
                        onPressed: () {
                          geserDetik(-5);
                        },
                        icon: Icon(Icons.replay_5),
                        label: Text('-5s'),
                      ),
                      SizedBox(width: 12),
                      ElevatedButton.icon(
                        onPressed: ubahPutarJeda,
                        icon: Icon(
                          sedangMemutar ? Icons.pause : Icons.play_arrow,
                        ),
                        label: Text(sedangMemutar ? 'Pause' : 'Play'),
                      ),
                      SizedBox(width: 12),
                      OutlinedButton.icon(
                        onPressed: () {
                          geserDetik(5);
                        },
                        icon: Icon(Icons.forward_5),
                        label: Text('+5s'),
                      ),
                    ],
                  ),
                ],
              ),
            ),
          ),
          SizedBox(height: 12),
          Text(
            'Daftar Video',
            style: TextStyle(fontSize: 16, fontWeight: FontWeight.bold),
          ),
          SizedBox(height: 8),
          Expanded(
            child: ListView.builder(
              itemCount: daftarVideoLayanan.length,
              itemBuilder: (context, index) {
                VideoLayanan item = daftarVideoLayanan[index];
                bool aktif = index == indeksTerpilih;
                return Card(
                  margin: EdgeInsets.only(bottom: 10),
                  child: ListTile(
                    leading: Container(
                      width: 64,
                      height: 44,
                      decoration: BoxDecoration(
                        color: aktif ? Color(0xFF00539F) : Colors.grey.shade300,
                        borderRadius: BorderRadius.circular(8),
                      ),
                      child: Icon(
                        Icons.play_arrow,
                        color: aktif ? Colors.white : Colors.black54,
                      ),
                    ),
                    title: Text(
                      item.judul,
                      style: TextStyle(fontWeight: FontWeight.w600),
                    ),
                    subtitle: Text(
                      item.keterangan,
                      style: TextStyle(fontSize: 12),
                    ),
                    trailing: Text(
                      item.isStreaming ? 'Streaming' : 'Lokal',
                      style: TextStyle(
                        fontSize: 11,
                        color: item.isStreaming
                            ? Color(0xFFCE1126)
                            : Color(0xFF00539F),
                        fontWeight: FontWeight.w600,
                      ),
                    ),
                    selected: aktif,
                    onTap: () {
                      pilihVideo(index);
                    },
                  ),
                );
              },
            ),
          ),
        ],
      ),
    );
  }
}
