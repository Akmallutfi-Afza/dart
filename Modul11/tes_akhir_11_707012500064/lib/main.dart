import 'package:flutter/material.dart';

import 'pages/beranda_page.dart';

void main() {
  runApp(AplikasiTransjakarta());
}

class AplikasiTransjakarta extends StatelessWidget {
  const AplikasiTransjakarta({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      title: 'Layanan Penumpang Transjakarta',
      theme: ThemeData(
        colorSchemeSeed: Color(0xFF00539F),
        scaffoldBackgroundColor: Color(0xFFF4F6FA),
        useMaterial3: true,
      ),
      home: BerandaPage(),
    );
  }
}
