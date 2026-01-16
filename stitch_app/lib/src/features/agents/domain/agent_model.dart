class AgentModel {
  final String id;
  final String name;
  final String nameEn;
  final String description;
  final String personality;
  final String iconName;
  final String iconColor;
  final List<String> tags;
  final bool isActive;
  final int order;

  AgentModel({
    required this.id,
    required this.name,
    required this.nameEn,
    required this.description,
    required this.personality,
    required this.iconName,
    required this.iconColor,
    required this.tags,
    required this.isActive,
    required this.order,
  });

  factory AgentModel.fromJson(Map<String, dynamic> json) {
    return AgentModel(
      id: json['id'] ?? '',
      name: json['name'] ?? '',
      nameEn: json['nameEn'] ?? '',
      description: json['description'] ?? '',
      personality: json['personality'] ?? 'neutral',
      iconName: json['iconName'] ?? 'person',
      iconColor: json['iconColor'] ?? '#3182F6',
      tags: List<String>.from(json['tags'] ?? []),
      isActive: json['isActive'] ?? true,
      order: json['order'] ?? 0,
    );
  }
}
