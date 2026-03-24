import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:dio/dio.dart';
import '../models/classroom.dart';
import '../services/api_client.dart';
import 'api_provider.dart';

// Provider for classrooms
final classroomsProvider = FutureProvider<List<Classroom>>((ref) async {
  final apiClient = ref.watch(apiClientProvider);
  try {
    final response = await apiClient.getClassrooms();
    final data = response.data as List<dynamic>;
    return data.map((json) => Classroom.fromJson(json)).toList();
  } catch (e) {
    throw Exception('Failed to load classrooms: $e');
  }
});
