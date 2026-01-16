import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:dio/dio.dart';
import '../../data/chat_repository.dart';
import '../../domain/message_model.dart';
import '../../../../core/constants/api_endpoints.dart';

final messagesProvider = StreamProvider.family<List<Message>, String>((ref, roomId) {
  final repository = ref.watch(chatRepositoryProvider);
  return repository.watchMessages(roomId);
});

final typingStatusProvider = StreamProvider.family<Map<String, bool>, String>((ref, roomId) {
  final repository = ref.watch(chatRepositoryProvider);
  return repository.watchTypingStatus(roomId);
});

final chatRepositoryProvider = Provider((ref) => ChatRepository());

class ChatNotifier extends StateNotifier<AsyncValue<void>> {
  final Dio _dio;
  final ChatRepository _repository;

  ChatNotifier(this._dio, this._repository) : super(const AsyncValue.data(null));

  Future<void> sendMessageWithAIResponse({
    required String roomId,
    required String userId,
    required String content,
  }) async {
    state = const AsyncValue.loading();
    try {
      await _repository.sendMessage(
        roomId: roomId,
        userId: userId,
        userName: '나',
        content: content,
      );

      await _dio.post(
        ApiEndpoints.chatSend,
        data: {
          'room_id': roomId,
          'user_id': userId,
          'content': content,
        },
      );

      state = const AsyncValue.data(null);
    } catch (e, st) {
      state = AsyncValue.error(e, st);
    }
  }
}

final chatNotifierProvider = StateNotifierProvider<ChatNotifier, AsyncValue<void>>((ref) {
  final dio = Dio();
  final repository = ref.watch(chatRepositoryProvider);
  return ChatNotifier(dio, repository);
});
