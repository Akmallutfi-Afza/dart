import 'package:flutter/material.dart';

import 'LoginPetugasPage.dart';

void main() {
  runApp(AplikasiBandungEcoBank());
}

class AplikasiBandungEcoBank extends StatelessWidget {
  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Bandung EcoBank',
      debugShowCheckedModeBanner: false,
      theme: ThemeData(
        useMaterial3: true,
        fontFamily: 'Roboto',
        colorScheme: ColorScheme.fromSeed(seedColor: Colors.indigo),
      ),
      home: HalamanLogin(),
    );
  }
}
