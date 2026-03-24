import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:dio/dio.dart';
import '../models/schedule.dart';
import '../services/api_client.dart';
import 'api_provider.dart';

// Provider for schedule data
final scheduleProvider = FutureProvider<List<ScheduleItem>>((ref) async {
  final apiClient = ref.watch(apiClientProvider);
  try {
    final response = await apiClient.getSchedule();
    final data = response.data as List<dynamic>;
    return data.map((json) => ScheduleItem.fromJson(json)).toList();
  } catch (e) {
    throw Exception('Failed to load schedule: $e');
  }
});
