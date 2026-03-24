class Classroom {
  final String id;
  final String name;
  final String building;
  final int capacity;
  final bool hasNfcReader;
  final String? location;

  Classroom({
    required this.id,
    required this.name,
    required this.building,
    required this.capacity,
    required this.hasNfcReader,
    this.location,
  });

  factory Classroom.fromJson(Map<String, dynamic> json) => Classroom(
        id: json['id'],
        name: json['name'],
        building: json['building'],
        capacity: json['capacity'],
        hasNfcReader: json['has_nfc_reader'],
        location: json['location'],
      );
}
