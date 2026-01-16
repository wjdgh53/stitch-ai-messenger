import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:go_router/go_router.dart';
import '../../../../core/constants/app_colors.dart';

class AgentsListScreen extends ConsumerWidget {
  const AgentsListScreen({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('AI 친구 선택'),
        leading: IconButton(
          icon: const Icon(Icons.close),
          onPressed: () => Navigator.pop(context),
        ),
      ),
      body: ListView(
        padding: const EdgeInsets.all(16),
        children: [
          _buildAgentCard(
            context,
            id: 'minsu',
            name: '민수',
            description: '현실파 · 냉철한 조언을 해드릴게요.',
            color: AppColors.minsuBlue,
            icon: Icons.psychology,
            tags: ['#논리', '#데이터'],
          ),
          const SizedBox(height: 12),
          _buildAgentCard(
            context,
            id: 'jieun',
            name: '지은',
            description: '감성파 · 항상 응원해주는 친구예요!',
            color: AppColors.jieunPink,
            icon: Icons.favorite,
            tags: ['#트렌드', '#맛집'],
          ),
          const SizedBox(height: 12),
          _buildAgentCard(
            context,
            id: 'harry',
            name: '해리',
            description: '중립파 · 상황을 깔끔하게 정리해드려요.',
            color: AppColors.harryGreen,
            icon: Icons.smart_toy,
            tags: ['#감성', '#고민상담'],
          ),
        ],
      ),
    );
  }

  Widget _buildAgentCard(
    BuildContext context, {
    required String id,
    required String name,
    required String description,
    required Color color,
    required IconData icon,
    required List<String> tags,
  }) {
    return Card(
      elevation: 0,
      shape: RoundedRectangleBorder(
        borderRadius: BorderRadius.circular(16),
        side: BorderSide(color: Colors.grey.shade200),
      ),
      child: InkWell(
        borderRadius: BorderRadius.circular(16),
        onTap: () {
          // TODO: 채팅방 생성 후 이동
          context.pop();
        },
        child: Padding(
          padding: const EdgeInsets.all(16),
          child: Row(
            children: [
              Container(
                width: 56,
                height: 56,
                decoration: BoxDecoration(
                  color: color.withValues(alpha: 0.1),
                  borderRadius: BorderRadius.circular(16),
                ),
                child: Icon(icon, size: 28, color: color),
              ),
              const SizedBox(width: 16),
              Expanded(
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text(
                      name,
                      style: const TextStyle(
                        fontSize: 18,
                        fontWeight: FontWeight.bold,
                      ),
                    ),
                    const SizedBox(height: 4),
                    Text(
                      description,
                      style: const TextStyle(
                        fontSize: 14,
                        color: AppColors.textSub,
                      ),
                    ),
                    const SizedBox(height: 8),
                    Wrap(
                      spacing: 6,
                      children: tags.map((tag) => Container(
                        padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 4),
                        decoration: BoxDecoration(
                          color: color.withValues(alpha: 0.1),
                          borderRadius: BorderRadius.circular(12),
                        ),
                        child: Text(
                          tag,
                          style: TextStyle(fontSize: 12, color: color),
                        ),
                      )).toList(),
                    ),
                  ],
                ),
              ),
              const Icon(Icons.chevron_right, color: AppColors.textSub),
            ],
          ),
        ),
      ),
    );
  }
}
