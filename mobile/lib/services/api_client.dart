import 'package:dio/dio.dart';

class ApiClient {
  final Dio _dio;
  String? _token;

  ApiClient(String baseUrl)
      : _dio = Dio(
          BaseOptions(
              baseUrl: baseUrl,
              connectTimeout: const Duration(milliseconds: 15000),
              receiveTimeout: const Duration(milliseconds: 15000)),
        );

  void setToken(String token) {
    _token = token;
    _dio.options.headers['Authorization'] = 'Bearer $token';
  }

  Future<Response> login(String email, String password) {
    return _dio
        .post('/auth/login', data: {'email': email, 'password': password});
  }

  Future<Response> getSchedule() {
    return _dio.get('/schedules/me');
  }

  Future<Response> getParkingSpots({String? status, String? zone, int? level}) {
    final queryParameters = <String, dynamic>{};
    if (status != null) queryParameters['status'] = status;
    if (zone != null) queryParameters['zone'] = zone;
    if (level != null) queryParameters['level'] = level;
    return _dio.get('/parking/spots', queryParameters: queryParameters);
  }

  Future<Response> getNotifications() {
    return _dio.get('/notifications');
  }

  Future<Response> getClassrooms({
    String? building,
    int? floor,
    int? minCapacity,
    bool? hasNfcReader,
    String? startTime,
    String? endTime,
  }) {
    final queryParameters = <String, dynamic>{};
    if (building != null) queryParameters['building'] = building;
    if (floor != null) queryParameters['floor'] = floor;
    if (minCapacity != null) queryParameters['min_capacity'] = minCapacity;
    if (hasNfcReader != null) queryParameters['has_nfc_reader'] = hasNfcReader;
    if (startTime != null) queryParameters['start_time'] = startTime;
    if (endTime != null) queryParameters['end_time'] = endTime;
    return _dio.get('/classrooms/empty', queryParameters: queryParameters);
  }
}
