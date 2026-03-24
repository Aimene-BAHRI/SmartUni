import 'dart:convert';

import 'package:web_socket_channel/web_socket_channel.dart';

class WebsocketService {
  final String url;
  WebSocketChannel? _channel;

  WebsocketService({required this.url});

  void connect(String token) {
    final wsUrl = Uri.parse(url).replace(queryParameters: {'token': token}).toString();
    _channel = WebSocketChannel.connect(Uri.parse(wsUrl));
  }

  Stream<dynamic>? get stream => _channel?.stream;

  void send(Map<String, dynamic> message) {
    _channel?.sink.add(jsonEncode(message));
  }

  void disconnect() {
    _channel?.sink.close();
  }
}
