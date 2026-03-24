class AppNotification {
  final String id;
  final String title;
  final String content;
  final String status;
  final int priority;

  AppNotification({required this.id, required this.title, required this.content, required this.status, required this.priority});

  factory AppNotification.fromJson(Map<String, dynamic> json) {
    return AppNotification(
      id: json['id'],
      title: json['title'],
      content: json['content'],
      status: json['status'],
      priority: json['priority'],
    );
  }
}
