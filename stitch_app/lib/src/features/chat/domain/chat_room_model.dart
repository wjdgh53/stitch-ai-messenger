import 'package:cloud_firestore/cloud_firestore.dart';

class Participant {
  final String type;
  final String name;
  final String? photoURL;
  final DateTime joinedAt;

  Participant({
    required this.type,
    required this.name,
    this.photoURL,
    required this.joinedAt,
  });

  factory Participant.fromJson(Map<String, dynamic> json) {
    return Participant(
      type: json['type'] ?? 'user',
      name: json['name'] ?? '',
      photoURL: json['photoURL'],
      joinedAt: (json['joinedAt'] as Timestamp?)?.toDate() ?? DateTime.now(),
    );
  }
}

class LastMessage {
  final String content;
  final String senderId;
  final String senderName;
  final DateTime timestamp;
  final String type;

  LastMessage({
    required this.content,
    required this.senderId,
    required this.senderName,
    required this.timestamp,
    required this.type,
  });

  factory LastMessage.fromJson(Map<String, dynamic> json) {
    return LastMessage(
      content: json['content'] ?? '',
      senderId: json['senderId'] ?? '',
      senderName: json['senderName'] ?? '',
      timestamp: (json['timestamp'] as Timestamp?)?.toDate() ?? DateTime.now(),
      type: json['type'] ?? 'text',
    );
  }
}

class AiState {
  final String topic;
  final String? currentTurn;
  final String conversationStage;
  final int turnCount;
  final int maxTurns;
  final DateTime? startedAt;
  final DateTime? endedAt;

  AiState({
    required this.topic,
    this.currentTurn,
    required this.conversationStage,
    required this.turnCount,
    required this.maxTurns,
    this.startedAt,
    this.endedAt,
  });

  factory AiState.fromJson(Map<String, dynamic> json) {
    return AiState(
      topic: json['topic'] ?? '',
      currentTurn: json['currentTurn'],
      conversationStage: json['conversationStage'] ?? 'waiting',
      turnCount: json['turnCount'] ?? 0,
      maxTurns: json['maxTurns'] ?? 20,
      startedAt: (json['startedAt'] as Timestamp?)?.toDate(),
      endedAt: (json['endedAt'] as Timestamp?)?.toDate(),
    );
  }
}

class ChatRoom {
  final String id;
  final String type;
  final String name;
  final String createdBy;
  final DateTime createdAt;
  final DateTime updatedAt;
  final Map<String, Participant> participants;
  final LastMessage? lastMessage;
  final AiState? aiState;
  final Map<String, int> unreadCount;

  ChatRoom({
    required this.id,
    required this.type,
    required this.name,
    required this.createdBy,
    required this.createdAt,
    required this.updatedAt,
    required this.participants,
    this.lastMessage,
    this.aiState,
    required this.unreadCount,
  });

  factory ChatRoom.fromFirestore(DocumentSnapshot doc) {
    final data = doc.data() as Map<String, dynamic>;
    return ChatRoom(
      id: doc.id,
      type: data['type'] ?? 'direct',
      name: data['name'] ?? '',
      createdBy: data['createdBy'] ?? '',
      createdAt: (data['createdAt'] as Timestamp?)?.toDate() ?? DateTime.now(),
      updatedAt: (data['updatedAt'] as Timestamp?)?.toDate() ?? DateTime.now(),
      participants: (data['participants'] as Map<String, dynamic>?)?.map(
            (key, value) => MapEntry(key, Participant.fromJson(value)),
          ) ?? {},
      lastMessage: data['lastMessage'] != null
          ? LastMessage.fromJson(data['lastMessage'])
          : null,
      aiState: data['aiState'] != null
          ? AiState.fromJson(data['aiState'])
          : null,
      unreadCount: (data['unreadCount'] as Map<String, dynamic>?)?.map(
            (key, value) => MapEntry(key, value as int),
          ) ?? {},
    );
  }
}
