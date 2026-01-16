import 'package:firebase_auth/firebase_auth.dart';
import 'package:cloud_firestore/cloud_firestore.dart';
import '../domain/user_model.dart';

class AuthRepository {
  final FirebaseAuth _auth = FirebaseAuth.instance;
  final FirebaseFirestore _firestore = FirebaseFirestore.instance;

  User? get currentUser => _auth.currentUser;

  Stream<User?> get authStateChanges => _auth.authStateChanges();

  Future<UserModel> signInAnonymously() async {
    final credential = await _auth.signInAnonymously();
    final user = credential.user!;

    // Firestore에 사용자 문서 생성/업데이트
    final userDoc = _firestore.collection('users').doc(user.uid);
    final now = DateTime.now();

    final userData = {
      'uid': user.uid,
      'displayName': '익명 사용자',
      'photoURL': null,
      'createdAt': FieldValue.serverTimestamp(),
      'lastActiveAt': FieldValue.serverTimestamp(),
    };

    await userDoc.set(userData, SetOptions(merge: true));

    return UserModel(
      uid: user.uid,
      displayName: '익명 사용자',
      createdAt: now,
      lastActiveAt: now,
    );
  }

  Future<void> signOut() async {
    await _auth.signOut();
  }
}
