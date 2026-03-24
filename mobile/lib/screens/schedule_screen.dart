import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import '../providers/schedule_provider.dart';

class ScheduleScreen extends ConsumerWidget {
  const ScheduleScreen({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final scheduleAsync = ref.watch(scheduleProvider);

    return Scaffold(
      appBar: AppBar(title: const Text('Schedule')),
      body: scheduleAsync.when(
        data: (scheduleItems) => scheduleItems.isEmpty
            ? const Center(child: Text('No schedule items found'))
            : ListView.builder(
                itemCount: scheduleItems.length,
                itemBuilder: (context, index) {
                  final item = scheduleItems[index];
                  return ListTile(
                    title: Text('Course: ${item.courseId}'),
                    subtitle: Text(
                      'Classroom: ${item.classroomId}\n'
                      'Time: ${item.startTime} - ${item.endTime}',
                    ),
                    leading: const Icon(Icons.event),
                  );
                },
              ),
        loading: () => const Center(child: CircularProgressIndicator()),
        error: (error, stack) => Center(
          child: Text('Error loading schedule: $error'),
        ),
      ),
    );
  }
}
