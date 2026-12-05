import 'package:flutter/material.dart';

import 'item_sampah.dart';
import 'tab_katalog.dart';
import 'tab_riwayat.dart';
import 'tab_profil.dart';
import 'halaman_detail_item.dart';
import 'LoginPetugasPage.dart';

class HalamanDashboard extends StatefulWidget {
  final String namaPengguna;

  HalamanDashboard({required this.namaPengguna});

  @override
  State<HalamanDashboard> createState() {
    return _HalamanDashboardState();
  }
}

class _HalamanDashboardState extends State<HalamanDashboard> {
  int indexNavigasi = 0;
  List<String> riwayatTransaksi = [];

  final List<ItemSampah> daftarItem = [
    ItemSampah(
      nama: 'Botol Plastik',
      kategori: 'Plastik',
      harga: 4000,
      foto: 'assets/images/botol_plastik.png',
    ),
    ItemSampah(
      nama: 'Kardus Bekas',
      kategori: 'Kertas',
      harga: 2500,
      foto: 'assets/images/kardus_bekas.png',
    ),
    ItemSampah(
      nama: 'Plastik Samah',
      kategori: 'Plastik',
      harga: 1500,
      foto: 'assets/images/plastik_samah.png',
    ),
    ItemSampah(
      nama: 'Kertas Bekas',
      kategori: 'Kertas',
      harga: 500,
      foto: 'assets/images/kertas_bekas.png',
    ),
    ItemSampah(
      nama: 'Kaleng Botol',
      kategori: 'Alumunium',
      harga: 4500,
      foto: 'assets/images/kaleng_botol.png',
    ),
  ];

  Future<dynamic> navigasiKeDetail(ItemSampah item) {
    return Navigator.push(
      context,
      MaterialPageRoute(
        builder: (context) {
          return HalamanDetailItem(item: item);
        },
      ),
    );
  }

  void tangkapHasilTransaksi(ItemSampah item) async {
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
      MaterialPageRoute(
        builder: (context) {
          return HalamanLogin();
        },
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    List<Widget> halamanTab = [
      TabKatalog(daftarItem: daftarItem, onPilihItem: tangkapHasilTransaksi),
      TabRiwayat(riwayatTransaksi: riwayatTransaksi),
      TabProfil(
        namaPengguna: widget.namaPengguna,
        jumlahSampah: daftarItem.length,
        totalTransaksi: riwayatTransaksi.length,
        onLogout: logout,
      ),
    ];

    List<String> judulTab = [
      'Halaman Dashboard',
      'Riwayat Transaksi',
      'Profil Petugas',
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
          BottomNavigationBarItem(icon: Icon(Icons.storefront), label: 'Tarif'),
          BottomNavigationBarItem(
            icon: Icon(Icons.receipt_long),
            label: 'Setoran',
          ),
          BottomNavigationBarItem(icon: Icon(Icons.person), label: 'Beranda'),
        ],
      ),
    );
  }
}
