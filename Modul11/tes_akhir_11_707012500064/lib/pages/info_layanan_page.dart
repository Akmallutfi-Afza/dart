import 'package:flutter/material.dart';

class InfoLayananPage extends StatelessWidget {
  const InfoLayananPage({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: Text('Info Layanan'),
        backgroundColor: Color(0xFF00539F),
        foregroundColor: Colors.white,
      ),
      body: ListView(
        padding: EdgeInsets.all(16),
        children: [
          KartuInfo(
            ikon: Icons.payments,
            judul: 'Tarif',
            isi:
                'Rp 3.500 untuk setiap perjalanan, berlaku untuk semua '
                'koridor Transjakarta.',
          ),
          KartuInfo(
            ikon: Icons.schedule,
            judul: 'Jam Operasional',
            isi:
                'Bus beroperasi setiap hari pukul 05.00 - 23.00 WIB. '
                'Waktu kedatangan bus dapat berubah saat jam sibuk.',
          ),
          KartuInfo(
            ikon: Icons.credit_card,
            judul: 'Pembayaran',
            isi:
                'Gunakan TJ Card atau uang elektronik seperti e-Money, '
                'Brizzi, TapCash, dan Flazz. Pastikan saldo minimal Rp 10.000.',
          ),
          KartuInfo(
            ikon: Icons.signpost,
            judul: 'Halte Koridor 1',
            isi:
                'Blok M - Masjid Agung - Bundaran HI - Dukuh Atas - '
                'Monas - Stasiun Kota.',
          ),
          SizedBox(height: 8),
          Card(
            color: Color(0xFFEAF2FB),
            child: Padding(
              padding: EdgeInsets.all(16),
              child: Row(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Icon(Icons.campaign, color: Color(0xFF00539F)),
                  SizedBox(width: 12),
                  Expanded(
                    child: Text(
                      'Dengarkan pengumuman kedatangan bus di menu Audio dan '
                      'ikuti panduan tap kartu di menu Video sebelum masuk halte.',
                      style: TextStyle(fontSize: 13, height: 1.4),
                    ),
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

class KartuInfo extends StatelessWidget {
  final IconData ikon;
  final String judul;
  final String isi;

  const KartuInfo({
    super.key,
    required this.ikon,
    required this.judul,
    required this.isi,
  });

  @override
  Widget build(BuildContext context) {
    return Card(
      margin: EdgeInsets.only(bottom: 12),
      child: Padding(
        padding: EdgeInsets.all(16),
        child: Row(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Icon(ikon, color: Color(0xFF00539F)),
            SizedBox(width: 12),
            Expanded(
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(
                    judul,
                    style: TextStyle(fontSize: 15, fontWeight: FontWeight.bold),
                  ),
                  SizedBox(height: 4),
                  Text(isi, style: TextStyle(fontSize: 13, height: 1.4)),
                ],
              ),
            ),
          ],
        ),
      ),
    );
  }
}
