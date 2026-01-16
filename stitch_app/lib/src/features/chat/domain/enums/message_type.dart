enum MessageType { text, system, location }

extension MessageTypeExtension on MessageType {
  String get name {
    switch (this) {
      case MessageType.text:
        return 'text';
      case MessageType.system:
        return 'system';
      case MessageType.location:
        return 'location';
    }
  }

  static MessageType fromString(String value) {
    switch (value) {
      case 'text':
        return MessageType.text;
      case 'system':
        return MessageType.system;
      case 'location':
        return MessageType.location;
      default:
        return MessageType.text;
    }
  }
}
