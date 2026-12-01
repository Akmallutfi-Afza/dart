import 'package:flutter_test/flutter_test.dart';
import 'package:tes_akhir_11_707012500064/main.dart';

void main() {
  testWidgets('Menampilkan beranda Layanan Penumpang Transjakarta', (
    WidgetTester tester,
  ) async {
    await tester.pumpWidget(AplikasiTransjakarta());
    expect(find.text('Layanan Penumpang'), findsOneWidget);
    expect(find.text('Menu Layanan'), findsOneWidget);
  });
}
