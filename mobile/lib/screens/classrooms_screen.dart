import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import '../providers/classroom_provider.dart';

class ClassroomsScreen extends ConsumerWidget {
  const ClassroomsScreen({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final classroomsAsync = ref.watch(classroomsProvider);

    return Scaffold(
      appBar: AppBar(title: const Text('Classrooms')),
      body: classroomsAsync.when(
        data: (classrooms) => classrooms.isEmpty
            ? const Center(child: Text('No empty classrooms available'))
            : ListView.builder(
                itemCount: classrooms.length,
                itemBuilder: (context, index) {
                  final classroom = classrooms[index];
                  return ListTile(
                    title: Text('${classroom.name} (${classroom.building})'),
                    subtitle: Text(
                      'Capacity: ${classroom.capacity}\n'
                      'Location: ${classroom.location ?? 'N/A'}\n'
                      'NFC Reader: ${classroom.hasNfcReader ? 'Yes' : 'No'}',
                    ),
                    leading: const Icon(Icons.meeting_room),
                    trailing: classroom.hasNfcReader
                        ? IconButton(
                            icon: const Icon(Icons.nfc),
                            onPressed: () {
                              // TODO: Implement NFC unlock
                              ScaffoldMessenger.of(context).showSnackBar(
                                SnackBar(
                                    content: Text(
                                        'NFC unlock for ${classroom.name}')),
                              );
                            },
                          )
                        : null,
                  );
                },
              ),
        loading: () => const Center(child: CircularProgressIndicator()),
        error: (error, stack) => Center(
          child: Text('Error loading classrooms: $error'),
        ),
      ),
    );
  }
}
