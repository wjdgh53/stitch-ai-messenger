import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:go_router/go_router.dart';
import '../providers/chat_list_provider.dart';
import '../../domain/chat_room_model.dart';
import '../../../../core/constants/app_colors.dart';
import '../../../auth/presentation/providers/auth_provider.dart';

class ChatListScreen extends ConsumerWidget {
  const ChatListScreen({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final authState = ref.watch(authStateProvider);
    final userId = authState.value?.uid ?? '';

    return Scaffold(
      appBar: AppBar(
        title: const Text('Stitch'),
        actions: [
          IconButton(
            icon: const Icon(Icons.settings),
            onPressed: () => context.push('/settings'),
          ),
        ],
      ),
      body: userId.isEmpty
          ? const Center(child: CircularProgressIndicator())
          : _buildChatList(ref, userId),
      floatingActionButton: FloatingActionButton(
        onPressed: () => _showNewChatDialog(context),
        backgroundColor: AppColors.primary,
        child: const Icon(Icons.add, color: Colors.white),
      ),
    );
  }

  Widget _buildChatList(WidgetRef ref, String userId) {
    final roomsAsync = ref.watch(chatRoomsProvider(userId));

    return roomsAsync.when(
      data: (rooms) {
        if (rooms.isEmpty) {
          return _buildEmptyState();
        }
        return ListView.builder(
          itemCount: rooms.length,
          itemBuilder: (context, index) {
            final room = rooms[index];
            return _ChatListItem(room: room);
          },
        );
      },
      loading: () => const Center(child: CircularProgressIndicator()),
      error: (e, st) => Center(child: Text('오류: $e')),
    );
  }

  Widget _buildEmptyState() {
    return Center(
      child: Column(
        mainAxisAlignment: MainAxisAlignment.center,
        children: [
          Icon(Icons.chat_bubble_outline, size: 64, color: Colors.grey.shade300),
          const SizedBox(height: 16),
          Text(
            '아직 대화가 없어요',
            style: TextStyle(fontSize: 18, color: Colors.grey.shade600),
          ),
          const SizedBox(height: 8),
          Text(
            '+버튼을 눌러 AI 친구와 대화를 시작해보세요!',
            style: TextStyle(fontSize: 14, color: Colors.grey.shade400),
          ),
        ],
      ),
    );
  }

  void _showNewChatDialog(BuildContext context) {
    showModalBottomSheet(
      context: context,
      isScrollControlled: true,
      backgroundColor: Colors.transparent,
      builder: (context) => Container(
        padding: const EdgeInsets.all(24),
        decoration: const BoxDecoration(
          color: Colors.white,
          borderRadius: BorderRadius.vertical(top: Radius.circular(24)),
        ),
        child: Column(
          mainAxisSize: MainAxisSize.min,
          children: [
            const Text(
              '새로운 대화 시작',
              style: TextStyle(fontSize: 20, fontWeight: FontWeight.bold),
            ),
            const SizedBox(height: 24),
            ListTile(
              leading: const Icon(Icons.person, color: AppColors.primary),
              title: const Text('1:1 AI 채팅'),
              subtitle: const Text('AI 친구와 개인 대화'),
              onTap: () {
                Navigator.pop(context);
                context.push('/agents');
              },
            ),
            ListTile(
              leading: const Icon(Icons.groups, color: AppColors.harryGreen),
              title: const Text('AI 미팅룸'),
              subtitle: const Text('AI들이 토론하는 것을 관전'),
              onTap: () {
                Navigator.pop(context);
                context.push('/create-meeting');
              },
            ),
          ],
        ),
      ),
    );
  }
}

class _ChatListItem extends StatelessWidget {
  final ChatRoom room;

  const _ChatListItem({required this.room});

  @override
  Widget build(BuildContext context) {
    final isAiMeeting = room.type == 'ai_meeting';

    return ListTile(
      leading: Container(
        width: 52,
        height: 52,
        decoration: BoxDecoration(
          color: isAiMeeting ? AppColors.harryGreen.withValues(alpha: 0.1) : AppColors.primary.withValues(alpha: 0.1),
          borderRadius: BorderRadius.circular(16),
        ),
        child: Icon(
          isAiMeeting ? Icons.groups : Icons.chat_bubble,
          color: isAiMeeting ? AppColors.harryGreen : AppColors.primary,
        ),
      ),
      title: Text(
        room.name,
        style: const TextStyle(fontWeight: FontWeight.w600),
        maxLines: 1,
        overflow: TextOverflow.ellipsis,
      ),
      subtitle: Text(
        room.lastMessage?.content ?? '대화를 시작해보세요',
        style: const TextStyle(color: AppColors.textSub),
        maxLines: 1,
        overflow: TextOverflow.ellipsis,
      ),
      trailing: room.lastMessage != null
          ? Text(
              _formatTime(room.lastMessage!.timestamp),
              style: const TextStyle(fontSize: 12, color: AppColors.textSub),
            )
          : null,
      onTap: () {
        context.push('/chat/${room.id}', extra: {
          'roomName': room.name,
          'roomType': room.type,
        });
      },
    );
  }

  String _formatTime(DateTime time) {
    final now = DateTime.now();
    final diff = now.difference(time);
    if (diff.inMinutes < 1) return '방금';
    if (diff.inHours < 1) return '${diff.inMinutes}분 전';
    if (diff.inDays < 1) return '${diff.inHours}시간 전';
    return '${diff.inDays}일 전';
  }
}
