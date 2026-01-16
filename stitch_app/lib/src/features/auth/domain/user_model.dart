class UserModel {
  final String uid;
  final String displayName;
  final String? photoURL;
  final DateTime createdAt;
  final DateTime lastActiveAt;

  UserModel({
    required this.uid,
    required this.displayName,
    this.photoURL,
    required this.createdAt,
    required this.lastActiveAt,
  });

  factory UserModel.fromJson(Map<String, dynamic> json) {
    return UserModel(
      uid: json['uid'] ?? '',
      displayName: json['displayName'] ?? '사용자',
      photoURL: json['photoURL'],
      createdAt: DateTime.tryParse(json['createdAt'] ?? '') ?? DateTime.now(),
      lastActiveAt: DateTime.tryParse(json['lastActiveAt'] ?? '') ?? DateTime.now(),
    );
  }

  Map<String, dynamic> toJson() => {
    'uid': uid,
    'displayName': displayName,
    'photoURL': photoURL,
    'createdAt': createdAt.toIso8601String(),
    'lastActiveAt': lastActiveAt.toIso8601String(),
  };
}
