import 'package:nfc_manager/nfc_manager.dart';

class NfcService {
  Future<bool> isAvailable() async {
    return await NfcManager.instance.isAvailable();
  }

  Future<String?> readTag() async {
    String? tagId;
    await NfcManager.instance.startSession(onDiscovered: (NfcTag tag) async {
      tagId = tag.data['id']?.toString();
      await NfcManager.instance.stopSession();
    });
    return tagId;
  }
}
