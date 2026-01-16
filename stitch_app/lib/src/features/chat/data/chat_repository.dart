import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:firebase_database/firebase_database.dart';
import '../domain/message_model.dart';
import '../domain/chat_room_model.dart';

class ChatRepository {
  final FirebaseFirestore _firestore = FirebaseFirestore.instance;
  final FirebaseDatabase _rtdb = FirebaseDatabase.instance;

  Stream<List<ChatRoom>> watchRooms(String userId) {
    return _firestore
        .collection('rooms')
        .orderBy('updatedAt', descending: true)
        .snapshots()
        .map((snapshot) => snapshot.docs
            .map((doc) => ChatRoom.fromFirestore(doc))
            .where((room) => room.participants.containsKey(userId))
            .toList());
  }

  Stream<List<Message>> watchMessages(String roomId, {int limit = 50}) {
    return _firestore
        .collection('rooms')
        .doc(roomId)
        .collection('messages')
        .orderBy('timestamp', descending: true)
        .limit(limit)
        .snapshots()
        .map((snapshot) => snapshot.docs
            .map((doc) => Message.fromFirestore(doc))
            .toList()
            .reversed
            .toList());
  }

  Stream<Map<String, bool>> watchTypingStatus(String roomId) {
    return _rtdb
        .ref('typing/$roomId')
        .onValue
        .map((event) {
          if (event.snapshot.value == null) return {};
          final data = Map<String, dynamic>.from(event.snapshot.value as Map);
          return data.map((key, value) => MapEntry(key, value as bool));
        });
  }

  Future<void> sendMessage({
    required String roomId,
    required String userId,
    required String userName,
    required String content,
  }) async {
    final messageRef = _firestore
        .collection('rooms')
        .doc(roomId)
        .collection('messages')
        .doc();

    await messageRef.set({
      'id': messageRef.id,
      'roomId': roomId,
      'senderId': userId,
      'senderType': 'user',
      'senderName': userName,
      'content': content,
      'type': 'text',
      'timestamp': FieldValue.serverTimestamp(),
    });
  }
}
