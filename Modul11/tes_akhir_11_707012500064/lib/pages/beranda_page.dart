import 'package:flutter/material.dart';

import 'info_layanan_page.dart';
import 'media_page.dart';

class BerandaPage extends StatelessWidget {
  const BerandaPage({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: Text('Layanan Penumpang'),
        backgroundColor: Color(0xFF00539F),
        foregroundColor: Colors.white,
      ),
      body: ListView(
        padding: EdgeInsets.all(16),
        children: [
          Container(
            padding: EdgeInsets.all(20),
            decoration: BoxDecoration(
              gradient: LinearGradient(
                colors: [Color(0xFF00539F), Color(0xFF0A7BC2)],
                begin: Alignment.topLeft,
                end: Alignment.bottomRight,
              ),
              borderRadius: BorderRadius.circular(16),
            ),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Row(
                  children: [
                    Icon(Icons.directions_bus, color: Colors.white, size: 30),
                    SizedBox(width: 10),
                    Text(
                      'Transjakarta',
                      style: TextStyle(
                        color: Colors.white,
                        fontSize: 24,
                        fontWeight: FontWeight.bold,
                      ),
                    ),
                  ],
                ),
                SizedBox(height: 10),
                Text(
                  'Koridor 1  •  Blok M - Kota',
                  style: TextStyle(
                    color: Colors.white,
                    fontSize: 15,
                    fontWeight: FontWeight.w600,
                  ),
                ),
                SizedBox(height: 4),
                Text(
                  'Informasi halte, panduan tap kartu, dan kondisi jalur dalam satu aplikasi.',
                  style: TextStyle(color: Colors.white70, fontSize: 13),
                ),
              ],
            ),
          ),
          SizedBox(height: 20),
          Text(
            'Menu Layanan',
            style: TextStyle(fontSize: 16, fontWeight: FontWeight.bold),
          ),
          SizedBox(height: 8),
          MenuLayanan(
            ikon: Icons.volume_up,
            judul: 'Pengumuman Halte',
            keterangan: 'Audio kedatangan bus di 4 halte Koridor 1',
            warna: Color(0xFF00539F),
            onTap: () {
              bukaMedia(context, 0, 0);
            },
          ),
          MenuLayanan(
            ikon: Icons.credit_card,
            judul: 'Panduan Tap Kartu',
            keterangan: 'Video lokal tata cara tap kartu di halte',
            warna: Color(0xFFB78103),
            onTap: () {
              bukaMedia(context, 1, 0);
            },
          ),
          MenuLayanan(
            ikon: Icons.videocam,
            judul: 'Kondisi Jalur Koridor',
            keterangan: 'Pantauan halte dan jalur koridor secara streaming',
            warna: Color(0xFFCE1126),
            onTap: () {
              bukaMedia(context, 1, 1);
            },
          ),
          MenuLayanan(
            ikon: Icons.info_outline,
            judul: 'Info Layanan',
            keterangan: 'Tarif, jam operasional, dan daftar halte',
            warna: Color(0xFF2E7D32),
            onTap: () {
              Navigator.push(
                context,
                MaterialPageRoute(
                  builder: (context) {
                    return InfoLayananPage();
                  },
                ),
              );
            },
          ),
        ],
      ),
    );
  }

  void bukaMedia(BuildContext context, int tabAwal, int videoAwal) {
    Navigator.push(
      context,
      MaterialPageRoute(
        builder: (context) {
          return MediaPage(tabAwal: tabAwal, videoAwal: videoAwal);
        },
      ),
    );
  }
}

class MenuLayanan extends StatelessWidget {
  final IconData ikon;
  final String judul;
  final String keterangan;
  final Color warna;
  final VoidCallback onTap;

  const MenuLayanan({
    super.key,
    required this.ikon,
    required this.judul,
    required this.keterangan,
    required this.warna,
    required this.onTap,
  });

  @override
  Widget build(BuildContext context) {
    return Card(
      margin: EdgeInsets.only(bottom: 12),
      child: ListTile(
        contentPadding: EdgeInsets.symmetric(horizontal: 16, vertical: 8),
        leading: Container(
          width: 48,
          height: 48,
          decoration: BoxDecoration(
            color: warna.withValues(alpha: 0.12),
            borderRadius: BorderRadius.circular(12),
          ),
          child: Icon(ikon, color: warna),
        ),
        title: Text(judul, style: TextStyle(fontWeight: FontWeight.w600)),
        subtitle: Text(keterangan, style: TextStyle(fontSize: 12)),
        trailing: Icon(Icons.chevron_right),
        onTap: onTap,
      ),
    );
  }
}
