import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:dio/dio.dart';
import '../models/notification.dart';
import '../services/api_client.dart';
import 'api_provider.dart';

// Provider for notifications
final notificationsProvider =
    FutureProvider<List<AppNotification>>((ref) async {
  final apiClient = ref.watch(apiClientProvider);
  try {
    final response = await apiClient.getNotifications();
    final data = response.data as List<dynamic>;
    return data.map((json) => AppNotification.fromJson(json)).toList();
  } catch (e) {
    throw Exception('Failed to load notifications: $e');
  }
});
