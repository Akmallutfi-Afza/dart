import 'package:flutter/material.dart';

import 'tab_audio_page.dart';
import 'tab_video_page.dart';

class MediaPage extends StatefulWidget {
  final int tabAwal;
  final int videoAwal;

  const MediaPage({super.key, this.tabAwal = 0, this.videoAwal = 0});

  @override
  State<MediaPage> createState() {
    return _MediaPageState();
  }
}

class _MediaPageState extends State<MediaPage> {
  late int indeksTab;
  final Set<int> tabSudahDibuka = {0};

  @override
  void initState() {
    super.initState();
    indeksTab = widget.tabAwal;
    tabSudahDibuka.add(indeksTab);
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: Text(indeksTab == 0 ? 'Pengumuman Halte' : 'Panduan Video'),
        backgroundColor: Color(0xFF00539F),
        foregroundColor: Colors.white,
      ),
      body: IndexedStack(
        index: indeksTab,
        children: [
          TabAudioPage(),
          tabSudahDibuka.contains(1)
              ? TabVideoPage(indeksAwal: widget.videoAwal)
              : SizedBox.shrink(),
        ],
      ),
      bottomNavigationBar: BottomNavigationBar(
        currentIndex: indeksTab,
        selectedItemColor: Color(0xFF00539F),
        onTap: (indeksBaru) {
          setState(() {
            indeksTab = indeksBaru;
            tabSudahDibuka.add(indeksBaru);
          });
        },
        items: [
          BottomNavigationBarItem(icon: Icon(Icons.volume_up), label: 'Audio'),
          BottomNavigationBarItem(
            icon: Icon(Icons.ondemand_video),
            label: 'Video',
          ),
        ],
      ),
    );
  }
}
