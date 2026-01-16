import 'package:flutter_riverpod/flutter_riverpod.dart';
import '../../data/chat_repository.dart';
import '../../domain/chat_room_model.dart';

final chatRepositoryProvider = Provider((ref) => ChatRepository());

final chatRoomsProvider = StreamProvider.family<List<ChatRoom>, String>((ref, userId) {
  final repository = ref.watch(chatRepositoryProvider);
  return repository.watchRooms(userId);
});
