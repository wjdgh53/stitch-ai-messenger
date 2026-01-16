enum RoomType { direct, aiMeeting }

extension RoomTypeExtension on RoomType {
  String get name {
    switch (this) {
      case RoomType.direct:
        return 'direct';
      case RoomType.aiMeeting:
        return 'ai_meeting';
    }
  }

  static RoomType fromString(String value) {
    switch (value) {
      case 'direct':
        return RoomType.direct;
      case 'ai_meeting':
        return RoomType.aiMeeting;
      default:
        return RoomType.direct;
    }
  }
}
