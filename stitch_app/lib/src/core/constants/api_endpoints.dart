import 'package:flutter_dotenv/flutter_dotenv.dart';

class ApiEndpoints {
  static String get baseUrl =>
      dotenv.env['API_BASE_URL'] ?? 'http://localhost:8080/api/v1';

  // Chat
  static String get chatSend => '$baseUrl/chat/send';
  static String get chatCreateRoom => '$baseUrl/chat/rooms';

  // Meeting
  static String get meetingCreate => '$baseUrl/meeting/create';
  static String meetingStart(String roomId) => '$baseUrl/meeting/start/$roomId';
  static String get meetingNextTurn => '$baseUrl/meeting/next-turn';
  static String get meetingInterject => '$baseUrl/meeting/interject';
  static String meetingEnd(String roomId) => '$baseUrl/meeting/end/$roomId';
  static String meetingState(String roomId) => '$baseUrl/meeting/state/$roomId';

  // Agents
  static String get agentsList => '$baseUrl/agents';
}
