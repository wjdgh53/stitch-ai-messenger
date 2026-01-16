import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:go_router/go_router.dart';
import '../../../../core/constants/app_colors.dart';

class CreateMeetingModal extends ConsumerStatefulWidget {
  const CreateMeetingModal({super.key});

  @override
  ConsumerState<CreateMeetingModal> createState() => _CreateMeetingModalState();
}

class _CreateMeetingModalState extends ConsumerState<CreateMeetingModal> {
  final TextEditingController _topicController = TextEditingController();
  final Set<String> _selectedAgents = {'minsu', 'jieun', 'harry'};

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('AI 미팅룸 만들기'),
        leading: IconButton(
          icon: const Icon(Icons.close),
          onPressed: () => Navigator.pop(context),
        ),
      ),
      body: SingleChildScrollView(
        padding: const EdgeInsets.all(24),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            const Text(
              '토론 주제',
              style: TextStyle(fontSize: 16, fontWeight: FontWeight.bold),
            ),
            const SizedBox(height: 8),
            TextField(
              controller: _topicController,
              decoration: InputDecoration(
                hintText: '예: 탕수육 부먹 vs 찍먹',
                border: OutlineInputBorder(
                  borderRadius: BorderRadius.circular(12),
                ),
                filled: true,
                fillColor: Colors.grey.shade50,
              ),
            ),
            const SizedBox(height: 24),
            const Text(
              '참여 AI 선택',
              style: TextStyle(fontSize: 16, fontWeight: FontWeight.bold),
            ),
            const SizedBox(height: 8),
            _buildAgentCheckbox('minsu', '민수', AppColors.minsuBlue, Icons.psychology),
            _buildAgentCheckbox('jieun', '지은', AppColors.jieunPink, Icons.favorite),
            _buildAgentCheckbox('harry', '해리', AppColors.harryGreen, Icons.smart_toy),
            const SizedBox(height: 32),
            SizedBox(
              width: double.infinity,
              child: ElevatedButton(
                onPressed: _selectedAgents.length >= 2 && _topicController.text.isNotEmpty
                    ? _createMeetingRoom
                    : null,
                style: ElevatedButton.styleFrom(
                  backgroundColor: AppColors.primary,
                  foregroundColor: Colors.white,
                  padding: const EdgeInsets.symmetric(vertical: 16),
                  shape: RoundedRectangleBorder(
                    borderRadius: BorderRadius.circular(12),
                  ),
                ),
                child: const Text('미팅룸 만들기', style: TextStyle(fontSize: 16)),
              ),
            ),
            if (_selectedAgents.length < 2)
              Padding(
                padding: const EdgeInsets.only(top: 8),
                child: Text(
                  '최소 2명의 AI를 선택해주세요',
                  style: TextStyle(color: Colors.red.shade400, fontSize: 12),
                ),
              ),
          ],
        ),
      ),
    );
  }

  Widget _buildAgentCheckbox(String id, String name, Color color, IconData icon) {
    final isSelected = _selectedAgents.contains(id);
    return CheckboxListTile(
      value: isSelected,
      onChanged: (value) {
        setState(() {
          if (value == true) {
            _selectedAgents.add(id);
          } else {
            _selectedAgents.remove(id);
          }
        });
      },
      title: Row(
        children: [
          Container(
            width: 40,
            height: 40,
            decoration: BoxDecoration(
              color: color.withValues(alpha: 0.1),
              borderRadius: BorderRadius.circular(10),
            ),
            child: Icon(icon, color: color),
          ),
          const SizedBox(width: 12),
          Text(name, style: const TextStyle(fontWeight: FontWeight.w600)),
        ],
      ),
      controlAffinity: ListTileControlAffinity.trailing,
      activeColor: color,
    );
  }

  void _createMeetingRoom() {
    // TODO: API 호출하여 미팅룸 생성
    context.pop();
  }
}
