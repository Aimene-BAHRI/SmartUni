class ParkingSpot {
  final String id;
  final String location;
  final String status;
  final int? level;
  final String? zone;

  ParkingSpot({required this.id, required this.location, required this.status, this.level, this.zone});

  factory ParkingSpot.fromJson(Map<String, dynamic> json) {
    return ParkingSpot(
      id: json['id'],
      location: json['location'],
      status: json['status'],
      level: json['level'],
      zone: json['zone'],
    );
  }
}
