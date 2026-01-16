import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import '../providers/chat_room_provider.dart';
import '../widgets/message_bubble.dart';
import '../widgets/typing_indicator.dart';
import '../widgets/chat_input_panel.dart';
import '../../domain/message_model.dart';
import '../../../../core/constants/app_colors.dart';

class ChatRoomScreen extends ConsumerStatefulWidget {
  final String roomId;
  final String roomName;
  final String roomType;

  const ChatRoomScreen({
    super.key,
    required this.roomId,
    required this.roomName,
    required this.roomType,
  });

  @override
  ConsumerState<ChatRoomScreen> createState() => _ChatRoomScreenState();
}

class _ChatRoomScreenState extends ConsumerState<ChatRoomScreen> {
  final TextEditingController _controller = TextEditingController();
  final ScrollController _scrollController = ScrollController();

  @override
  Widget build(BuildContext context) {
    final messagesAsync = ref.watch(messagesProvider(widget.roomId));
    final typingStatus = ref.watch(typingStatusProvider(widget.roomId));
    const currentUserId = 'user_123'; // TODO: 실제 유저 ID

    return Scaffold(
      backgroundColor: const Color(0xFFFAFAFC),
      appBar: _buildAppBar(),
      body: Column(
        children: [
          Expanded(
            child: messagesAsync.when(
              data: (messages) => _buildMessageList(messages, typingStatus, currentUserId),
              loading: () => const Center(child: CircularProgressIndicator()),
              error: (e, st) => Center(child: Text('오류: $e')),
            ),
          ),
          _buildInputArea(currentUserId),
        ],
      ),
    );
  }

  PreferredSizeWidget _buildAppBar() {
    return AppBar(
      backgroundColor: Colors.white,
      elevation: 0,
      leading: IconButton(
        icon: const Icon(Icons.arrow_back_ios, color: Colors.black87),
        onPressed: () => Navigator.pop(context),
      ),
      title: Row(
        mainAxisSize: MainAxisSize.min,
        children: [
          Text(
            widget.roomName,
            style: const TextStyle(
              color: Colors.black87,
              fontWeight: FontWeight.bold,
              fontSize: 18,
            ),
          ),
          if (widget.roomType == 'ai_meeting') ...[
            const SizedBox(width: 6),
            Container(
              width: 8,
              height: 8,
              decoration: const BoxDecoration(
                color: Colors.green,
                shape: BoxShape.circle,
              ),
            ),
          ],
        ],
      ),
      centerTitle: true,
    );
  }

  Widget _buildMessageList(
    List<Message> messages,
    AsyncValue<Map<String, bool>> typingStatus,
    String currentUserId,
  ) {
    final hasTyping = typingStatus.value?.values.any((v) => v) ?? false;

    return ListView.builder(
      controller: _scrollController,
      padding: const EdgeInsets.only(top: 16, bottom: 8),
      itemCount: messages.length + (hasTyping ? 1 : 0),
      itemBuilder: (context, index) {
        if (index == messages.length && hasTyping) {
          final typing = typingStatus.value!;
          final typingAgent = typing.entries.firstWhere(
            (e) => e.value == true,
            orElse: () => const MapEntry('', false),
          );
          if (typingAgent.value) {
            return TypingIndicator(
              agentId: typingAgent.key,
              agentName: _getAgentName(typingAgent.key),
            );
          }
          return const SizedBox.shrink();
        }

        final message = messages[index];
        final isMe = message.senderId == currentUserId;
        final isAgent = message.senderType == SenderType.agent;

        return MessageBubble(
          message: message,
          isMe: isMe,
          isAgent: isAgent,
        );
      },
    );
  }

  Widget _buildInputArea(String currentUserId) {
    if (widget.roomType == 'ai_meeting') {
      return _buildMeetingControls(currentUserId);
    }
    return ChatInputPanel(
      controller: _controller,
      onSend: () => _sendMessage(currentUserId),
    );
  }

  Widget _buildMeetingControls(String currentUserId) {
    return Container(
      padding: const EdgeInsets.all(16),
      decoration: BoxDecoration(
        color: Colors.white,
        boxShadow: [
          BoxShadow(
            color: Colors.black.withValues(alpha: 0.05),
            blurRadius: 10,
            offset: const Offset(0, -2),
          ),
        ],
      ),
      child: SafeArea(
        child: Row(
          children: [
            Expanded(
              child: OutlinedButton.icon(
                onPressed: () => _showInterjectDialog(currentUserId),
                icon: const Icon(Icons.pan_tool),
                label: const Text('끼어들기'),
                style: OutlinedButton.styleFrom(
                  padding: const EdgeInsets.symmetric(vertical: 14),
                  shape: RoundedRectangleBorder(
                    borderRadius: BorderRadius.circular(12),
                  ),
                ),
              ),
            ),
            const SizedBox(width: 12),
            Expanded(
              child: ElevatedButton.icon(
                onPressed: _triggerNextTurn,
                icon: const Icon(Icons.skip_next),
                label: const Text('다음 발언'),
                style: ElevatedButton.styleFrom(
                  backgroundColor: AppColors.primary,
                  foregroundColor: Colors.white,
                  padding: const EdgeInsets.symmetric(vertical: 14),
                  shape: RoundedRectangleBorder(
                    borderRadius: BorderRadius.circular(12),
                  ),
                ),
              ),
            ),
          ],
        ),
      ),
    );
  }

  void _sendMessage(String userId) {
    if (_controller.text.trim().isEmpty) return;

    ref.read(chatNotifierProvider.notifier).sendMessageWithAIResponse(
      roomId: widget.roomId,
      userId: userId,
      content: _controller.text.trim(),
    );

    _controller.clear();
    _scrollToBottom();
  }

  void _triggerNextTurn() {
    // TODO: API 호출
  }

  void _showInterjectDialog(String userId) {
    // TODO: 난입 다이얼로그
  }

  void _scrollToBottom() {
    Future.delayed(const Duration(milliseconds: 100), () {
      if (_scrollController.hasClients) {
        _scrollController.animateTo(
          _scrollController.position.maxScrollExtent,
          duration: const Duration(milliseconds: 300),
          curve: Curves.easeOut,
        );
      }
    });
  }

  String _getAgentName(String agentId) {
    switch (agentId) {
      case 'minsu':
        return '민수';
      case 'jieun':
        return '지은';
      case 'harry':
        return '해리';
      default:
        return 'AI';
    }
  }
}
