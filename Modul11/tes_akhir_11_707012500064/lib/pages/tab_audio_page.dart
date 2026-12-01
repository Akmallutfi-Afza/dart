import 'package:audioplayers/audioplayers.dart';
import 'package:flutter/material.dart';

import '../models/pengumuman_halte.dart';

class TabAudioPage extends StatefulWidget {
  const TabAudioPage({super.key});

  @override
  State<TabAudioPage> createState() {
    return _TabAudioPageState();
  }
}

class _TabAudioPageState extends State<TabAudioPage> {
  final AudioPlayer pemutarAudio = AudioPlayer();

  bool sedangMemutar = false;
  bool sedangDijeda = false;
  bool suaraDibisukan = false;
  bool sedangMenggeser = false;
  Duration totalDurasi = Duration.zero;
  Duration posisiSaatIni = Duration.zero;
  int indeksTerpilih = 0;

  @override
  void initState() {
    super.initState();
    pemutarAudio.onDurationChanged.listen((durasi) {
      if (mounted) {
        setState(() {
          totalDurasi = durasi;
        });
      }
    });
    pemutarAudio.onPositionChanged.listen((posisi) {
      if (mounted && !sedangMenggeser) {
        setState(() {
          posisiSaatIni = posisi;
        });
      }
    });
    pemutarAudio.onPlayerComplete.listen((event) {
      if (mounted) {
        setState(() {
          sedangMemutar = false;
          sedangDijeda = false;
          posisiSaatIni = Duration.zero;
        });
      }
    });
  }

  @override
  void dispose() {
    pemutarAudio.dispose();
    super.dispose();
  }

  Future<void> putarPengumuman(String pathAudio) async {
    await pemutarAudio.play(AssetSource(pathAudio));
    if (suaraDibisukan) {
      await pemutarAudio.setVolume(0);
    }
    if (mounted) {
      setState(() {
        sedangMemutar = true;
        sedangDijeda = false;
      });
    }
  }

  Future<void> jedaPengumuman() async {
    await pemutarAudio.pause();
    if (mounted) {
      setState(() {
        sedangMemutar = false;
        sedangDijeda = true;
      });
    }
  }

  Future<void> lanjutkanPengumuman() async {
    await pemutarAudio.resume();
    if (mounted) {
      setState(() {
        sedangMemutar = true;
        sedangDijeda = false;
      });
    }
  }

  Future<void> hentikanPengumuman() async {
    await pemutarAudio.stop();
    if (mounted) {
      setState(() {
        sedangMemutar = false;
        sedangDijeda = false;
        posisiSaatIni = Duration.zero;
      });
    }
  }

  Future<void> ubahBisukan() async {
    if (suaraDibisukan) {
      await pemutarAudio.setVolume(1);
    } else {
      await pemutarAudio.setVolume(0);
    }
    if (mounted) {
      setState(() {
        suaraDibisukan = !suaraDibisukan;
      });
    }
  }

  void pilihHalte(int index) {
    setState(() {
      indeksTerpilih = index;
      posisiSaatIni = Duration.zero;
      totalDurasi = Duration.zero;
    });
    putarPengumuman(daftarPengumumanHalte[index].pathAudio);
  }

  void geserPosisi(double nilaiBaru) {
    setState(() {
      sedangMenggeser = true;
      posisiSaatIni = Duration(seconds: nilaiBaru.toInt());
    });
  }

  void selesaiGeser(double nilaiBaru) {
    pemutarAudio.seek(Duration(seconds: nilaiBaru.toInt()));
    setState(() {
      sedangMenggeser = false;
    });
  }

  String formatDurasi(Duration durasi) {
    String menit = durasi.inMinutes.remainder(60).toString().padLeft(2, '0');
    String detik = durasi.inSeconds.remainder(60).toString().padLeft(2, '0');
    return '$menit:$detik';
  }

  @override
  Widget build(BuildContext context) {
    PengumumanHalte halteAktif = daftarPengumumanHalte[indeksTerpilih];
    double maksDetik = totalDurasi.inSeconds.toDouble();
    double posisiDetik = posisiSaatIni.inSeconds.toDouble();
    if (posisiDetik > maksDetik) {
      posisiDetik = maksDetik;
    }

    return Padding(
      padding: EdgeInsets.all(16),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text(
            'Daftar Halte Koridor 1',
            style: TextStyle(fontSize: 16, fontWeight: FontWeight.bold),
          ),
          SizedBox(height: 4),
          Text(
            'Pilih halte untuk mendengarkan pengumuman kedatangan bus.',
            style: TextStyle(fontSize: 12, color: Colors.black54),
          ),
          SizedBox(height: 10),
          Expanded(
            child: ListView.builder(
              itemCount: daftarPengumumanHalte.length,
              itemBuilder: (context, index) {
                PengumumanHalte item = daftarPengumumanHalte[index];
                bool aktif = index == indeksTerpilih;
                return Card(
                  margin: EdgeInsets.only(bottom: 8),
                  child: ListTile(
                    leading: CircleAvatar(
                      backgroundColor: aktif
                          ? Color(0xFF00539F)
                          : Color(0xFFE3EAF3),
                      child: Icon(
                        Icons.directions_bus,
                        color: aktif ? Colors.white : Color(0xFF00539F),
                        size: 20,
                      ),
                    ),
                    title: Text(
                      item.namaHalte,
                      style: TextStyle(
                        fontWeight: aktif ? FontWeight.bold : FontWeight.normal,
                      ),
                    ),
                    subtitle: Text(
                      item.keterangan,
                      style: TextStyle(fontSize: 12),
                    ),
                    trailing: Icon(
                      aktif && sedangMemutar
                          ? Icons.graphic_eq
                          : Icons.play_circle_outline,
                      color: aktif ? Color(0xFF00539F) : Colors.grey,
                    ),
                    selected: aktif,
                    onTap: () {
                      pilihHalte(index);
                    },
                  ),
                );
              },
            ),
          ),
          SizedBox(height: 8),
          Card(
            elevation: 3,
            child: Padding(
              padding: EdgeInsets.all(16),
              child: Column(
                children: [
                  Row(
                    children: [
                      Icon(Icons.volume_up, color: Color(0xFF00539F)),
                      SizedBox(width: 8),
                      Expanded(
                        child: Column(
                          crossAxisAlignment: CrossAxisAlignment.start,
                          children: [
                            Text(
                              halteAktif.namaHalte,
                              style: TextStyle(
                                fontSize: 15,
                                fontWeight: FontWeight.bold,
                              ),
                            ),
                            Text(
                              'Pengumuman kedatangan bus',
                              style: TextStyle(
                                fontSize: 12,
                                color: Colors.black54,
                              ),
                            ),
                          ],
                        ),
                      ),
                    ],
                  ),
                  SizedBox(height: 8),
                  Slider(
                    min: 0,
                    max: maksDetik > 0 ? maksDetik : 1,
                    value: posisiDetik,
                    onChangeStart: (nilaiAwal) {
                      setState(() {
                        sedangMenggeser = true;
                      });
                    },
                    onChanged: geserPosisi,
                    onChangeEnd: selesaiGeser,
                  ),
                  Row(
                    mainAxisAlignment: MainAxisAlignment.spaceBetween,
                    children: [
                      Text(
                        formatDurasi(posisiSaatIni),
                        style: TextStyle(fontSize: 12),
                      ),
                      Text(
                        formatDurasi(totalDurasi),
                        style: TextStyle(fontSize: 12),
                      ),
                    ],
                  ),
                  SizedBox(height: 8),
                  Row(
                    mainAxisAlignment: MainAxisAlignment.center,
                    children: [
                      ElevatedButton.icon(
                        onPressed: () {
                          if (sedangMemutar) {
                            jedaPengumuman();
                          } else if (sedangDijeda) {
                            lanjutkanPengumuman();
                          } else {
                            putarPengumuman(halteAktif.pathAudio);
                          }
                        },
                        icon: Icon(
                          sedangMemutar ? Icons.pause : Icons.play_arrow,
                        ),
                        label: Text(sedangMemutar ? 'Pause' : 'Play'),
                      ),
                      SizedBox(width: 8),
                      OutlinedButton.icon(
                        onPressed: hentikanPengumuman,
                        icon: Icon(Icons.stop),
                        label: Text('Stop'),
                      ),
                      SizedBox(width: 4),
                      IconButton(
                        tooltip: suaraDibisukan
                            ? 'Nyalakan suara'
                            : 'Bisukan suara',
                        onPressed: ubahBisukan,
                        icon: Icon(
                          suaraDibisukan ? Icons.volume_off : Icons.volume_up,
                        ),
                      ),
                    ],
                  ),
                ],
              ),
            ),
          ),
        ],
      ),
    );
  }
}
