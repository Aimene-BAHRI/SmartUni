import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import '../providers/parking_provider.dart';

class ParkingScreen extends ConsumerWidget {
  const ParkingScreen({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final parkingSpotsAsync = ref.watch(parkingSpotsProvider);

    return Scaffold(
      appBar: AppBar(title: const Text('Parking')),
      body: parkingSpotsAsync.when(
        data: (parkingSpots) => parkingSpots.isEmpty
            ? const Center(child: Text('No parking spots available'))
            : ListView.builder(
                itemCount: parkingSpots.length,
                itemBuilder: (context, index) {
                  final spot = parkingSpots[index];
                  return ListTile(
                    title: Text('Spot ${spot.id}'),
                    subtitle: Text(
                      'Location: ${spot.location}\n'
                      'Status: ${spot.status}\n'
                      'Zone: ${spot.zone ?? 'N/A'}, Level: ${spot.level ?? 'N/A'}',
                    ),
                    leading: Icon(
                      spot.status == 'available'
                          ? Icons.local_parking
                          : Icons.block,
                      color: spot.status == 'available'
                          ? Colors.green
                          : Colors.red,
                    ),
                  );
                },
              ),
        loading: () => const Center(child: CircularProgressIndicator()),
        error: (error, stack) => Center(
          child: Text('Error loading parking spots: $error'),
        ),
      ),
    );
  }
}
