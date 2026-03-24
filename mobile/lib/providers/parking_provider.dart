import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:dio/dio.dart';
import '../models/parking_spot.dart';
import '../services/api_client.dart';
import 'api_provider.dart';

// Provider for parking spots
final parkingSpotsProvider = FutureProvider<List<ParkingSpot>>((ref) async {
  final apiClient = ref.watch(apiClientProvider);
  try {
    final response = await apiClient.getParkingSpots();
    final data = response.data as List<dynamic>;
    return data.map((json) => ParkingSpot.fromJson(json)).toList();
  } catch (e) {
    throw Exception('Failed to load parking spots: $e');
  }
});
