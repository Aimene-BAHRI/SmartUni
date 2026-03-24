import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:flutter_secure_storage/flutter_secure_storage.dart';
import 'api_provider.dart';

const _accessKey = 'access_token';
const _refreshKey = 'refresh_token';

const _storage = FlutterSecureStorage();

// Exposes the current access token (null = not logged in)
final authTokenProvider = StateProvider<String?>((ref) => null);

class AuthNotifier extends AsyncNotifier<bool> {
  @override
  Future<bool> build() async {
    final token = await _storage.read(key: _accessKey);
    if (token != null) {
      ref.read(apiClientProvider).setToken(token);
      ref.read(authTokenProvider.notifier).state = token;
      return true;
    }
    return false;
  }

  Future<void> login(String email, String password) async {
    state = const AsyncLoading();
    state = await AsyncValue.guard(() async {
      final client = ref.read(apiClientProvider);
      final resp = await client.login(email, password);
      final access = resp.data['access_token'] as String;
      final refresh = resp.data['refresh_token'] as String?;

      await _storage.write(key: _accessKey, value: access);
      if (refresh != null) {
        await _storage.write(key: _refreshKey, value: refresh);
      }
      client.setToken(access);
      ref.read(authTokenProvider.notifier).state = access;
      return true;
    });
  }

  Future<void> logout() async {
    await _storage.deleteAll();
    ref.read(authTokenProvider.notifier).state = null;
    state = const AsyncData(false);
  }
}

final authProvider = AsyncNotifierProvider<AuthNotifier, bool>(AuthNotifier.new);
