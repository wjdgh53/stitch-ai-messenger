import 'package:cloud_firestore/cloud_firestore.dart';

enum SenderType { user, agent, system }

class Message {
  final String id;
  final String roomId;
  final String senderId;
  final SenderType senderType;
  final String senderName;
  final String content;
  final String type;
  final DateTime timestamp;
  final Map<String, dynamic>? metadata;

  Message({
    required this.id,
    required this.roomId,
    required this.senderId,
    required this.senderType,
    required this.senderName,
    required this.content,
    required this.type,
    required this.timestamp,
    this.metadata,
  });

  factory Message.fromFirestore(DocumentSnapshot doc) {
    final data = doc.data() as Map<String, dynamic>;
    return Message(
      id: doc.id,
      roomId: data['roomId'] ?? '',
      senderId: data['senderId'] ?? '',
      senderType: _parseSenderType(data['senderType']),
      senderName: data['senderName'] ?? '',
      content: data['content'] ?? '',
      type: data['type'] ?? 'text',
      timestamp: (data['timestamp'] as Timestamp?)?.toDate() ?? DateTime.now(),
      metadata: data['metadata'],
    );
  }

  static SenderType _parseSenderType(String? value) {
    switch (value) {
      case 'user':
        return SenderType.user;
      case 'agent':
        return SenderType.agent;
      case 'system':
        return SenderType.system;
      default:
        return SenderType.user;
    }
  }
}
