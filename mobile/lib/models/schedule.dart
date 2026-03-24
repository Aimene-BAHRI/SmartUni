class ScheduleItem {
  final String id;
  final String courseId;
  final String classroomId;
  final DateTime startTime;
  final DateTime endTime;

  ScheduleItem({required this.id, required this.courseId, required this.classroomId, required this.startTime, required this.endTime});

  factory ScheduleItem.fromJson(Map<String, dynamic> json) => ScheduleItem(
        id: json['id'],
        courseId: json['course_id'],
        classroomId: json['classroom_id'],
        startTime: DateTime.parse(json['start_time']),
        endTime: DateTime.parse(json['end_time']),
      );
}
