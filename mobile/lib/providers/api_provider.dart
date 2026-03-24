import 'package:flutter_riverpod/flutter_riverpod.dart';
import '../services/api_client.dart';

// Provider for ApiClient
final apiClientProvider = Provider<ApiClient>((ref) {
  // TODO: Get base URL from config or environment
  return ApiClient(
      'http://localhost:8000'); // Assuming backend runs on localhost:8000
});
