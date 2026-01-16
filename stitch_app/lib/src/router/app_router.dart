import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';
import '../features/auth/presentation/screens/splash_screen.dart';
import '../features/chat/presentation/screens/chat_list_screen.dart';
import '../features/chat/presentation/screens/chat_room_screen.dart';
import '../features/agents/presentation/screens/agents_list_screen.dart';
import '../features/meeting_room/presentation/screens/create_meeting_modal.dart';
import '../features/settings/presentation/screens/settings_screen.dart';

final appRouter = GoRouter(
  initialLocation: '/',
  routes: [
    GoRoute(
      path: '/',
      builder: (context, state) => const SplashScreen(),
    ),
    GoRoute(
      path: '/chats',
      builder: (context, state) => const ChatListScreen(),
    ),
    GoRoute(
      path: '/chat/:roomId',
      builder: (context, state) {
        final roomId = state.pathParameters['roomId']!;
        final extra = state.extra as Map<String, dynamic>?;
        return ChatRoomScreen(
          roomId: roomId,
          roomName: extra?['roomName'] ?? '채팅',
          roomType: extra?['roomType'] ?? 'direct',
        );
      },
    ),
    GoRoute(
      path: '/agents',
      builder: (context, state) => const AgentsListScreen(),
    ),
    GoRoute(
      path: '/create-meeting',
      builder: (context, state) => const CreateMeetingModal(),
    ),
    GoRoute(
      path: '/settings',
      builder: (context, state) => const SettingsScreen(),
    ),
  ],
);
