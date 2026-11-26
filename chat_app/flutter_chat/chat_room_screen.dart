import 'package:flutter/material.dart';
import '../../core/api/bunnyod_api.dart';
import '../../core/theme/blue_hour_theme.dart';
import '../../data/models.dart';

class ChatRoomScreen extends StatefulWidget {
  const ChatRoomScreen({
    super.key,
    required this.api,
    required this.chatId,
    required this.characterName,
    this.characterImageUrl,
  });

  final BunnyodApi api;
  final String chatId;
  final String characterName;
  final String? characterImageUrl;

  @override
  State<ChatRoomScreen> createState() => _ChatRoomScreenState();
}

class _ChatRoomScreenState extends State<ChatRoomScreen> {
  final TextEditingController _inputController = TextEditingController();
  final ScrollController _scrollController = ScrollController();
  final List<ChatMessageModel> _messages = [];
  bool _loading = true;
  bool _streaming = false;
  String _streamingText = '';

  @override
  void initState() {
    super.initState();
    _loadMessages();
  }

  Future<void> _loadMessages() async {
    try {
      final list = await widget.api.fetchChatMessages(widget.chatId);
      if (!mounted) return;
      setState(() {
        _messages
          ..clear()
          ..addAll(list);
        _loading = false;
      });
      _scrollToBottom();
    } catch (_) {
      if (!mounted) return;
      setState(() => _loading = false);
    }
  }

  void _scrollToBottom() {
    WidgetsBinding.instance.addPostFrameCallback((_) {
      if (_scrollController.hasClients) {
        _scrollController.animateTo(
          _scrollController.position.maxScrollExtent,
          duration: const Duration(milliseconds: 220),
          curve: Curves.easeOut,
        );
      }
    });
  }

  Future<void> _send() async {
    final text = _inputController.text.trim();
    if (text.isEmpty || _streaming) return;
    _inputController.clear();

    setState(() {
      _streaming = true;
      _streamingText = '';
    });

    try {
      await for (final event in widget.api.streamMessage(widget.chatId, text)) {
        if (!mounted) return;
        final type = event['type'] as String?;
        if (type == 'user_message' && event['message'] is Map<String, dynamic>) {
          setState(() => _messages.add(ChatMessageModel.fromJson(event['message'] as Map<String, dynamic>)));
          _scrollToBottom();
        } else if (type == 'delta') {
          setState(() => _streamingText += (event['text'] as String?) ?? '');
          _scrollToBottom();
        } else if (type == 'done' && event['message'] is Map<String, dynamic>) {
          setState(() {
            _messages.add(ChatMessageModel.fromJson(event['message'] as Map<String, dynamic>));
            _streamingText = '';
            _streaming = false;
          });
          _scrollToBottom();
        } else if (type == 'error') {
          setState(() {
            _streamingText = '';
            _streaming = false;
          });
          ScaffoldMessenger.of(context).showSnackBar(
            SnackBar(content: Text('Yanıt alınamadı (${event['code'] ?? 'error'})')),
          );
        }
      }
    } catch (e) {
      if (!mounted) return;
      setState(() {
        _streaming = false;
        _streamingText = '';
      });
      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(content: Text('Mesaj gönderilemedi: $e')),
      );
    }
  }

  @override
  void dispose() {
    _inputController.dispose();
    _scrollController.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final avatarUrl = widget.api.resolveUrl(widget.characterImageUrl);
    return Scaffold(
      backgroundColor: BlueHourColors.bg,
      appBar: AppBar(
        backgroundColor: BlueHourColors.bgRaised,
        surfaceTintColor: Colors.transparent,
        title: Row(
          children: [
            CircleAvatar(
              radius: 17,
              backgroundColor: BlueHourColors.navy,
              backgroundImage: avatarUrl.isNotEmpty ? NetworkImage(avatarUrl) : null,
            ),
            const SizedBox(width: 10),
            Expanded(
              child: Text(
                widget.characterName,
                maxLines: 1,
                overflow: TextOverflow.ellipsis,
                style: const TextStyle(fontSize: 16, fontWeight: FontWeight.w600, color: BlueHourColors.ink),
              ),
            ),
          ],
        ),
      ),
      body: Column(
        children: [
          Expanded(
            child: _loading
                ? const Center(child: CircularProgressIndicator(color: BlueHourColors.accent))
                : ListView.builder(
                    controller: _scrollController,
                    padding: const EdgeInsets.fromLTRB(16, 16, 16, 20),
                    itemCount: _messages.length + (_streamingText.isNotEmpty ? 1 : 0),
                    itemBuilder: (context, index) {
                      final isStreamBubble = index == _messages.length;
                      final isUser = !isStreamBubble && _messages[index].role == 'user';
                      final content = isStreamBubble ? _streamingText : _messages[index].text;
                      return Align(
                        alignment: isUser ? Alignment.centerRight : Alignment.centerLeft,
                        child: Container(
                          margin: const EdgeInsets.only(bottom: 12),
                          padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 12),
                          constraints: BoxConstraints(maxWidth: MediaQuery.of(context).size.width * 0.8),
                          decoration: BoxDecoration(
                            color: isUser
                                ? BlueHourColors.accent.withValues(alpha: 0.24)
                                : BlueHourColors.navy.withValues(alpha: 0.55),
                            borderRadius: BorderRadius.only(
                              topLeft: const Radius.circular(22),
                              topRight: const Radius.circular(22),
                              bottomLeft: Radius.circular(isUser ? 22 : 6),
                              bottomRight: Radius.circular(isUser ? 6 : 22),
                            ),
                          ),
                          child: Text(
                            content,
                            style: const TextStyle(color: BlueHourColors.ink, fontSize: 14.5, height: 1.5),
                          ),
                        ),
                      );
                    },
                  ),
          ),
          SafeArea(
            top: false,
            child: Padding(
              padding: const EdgeInsets.fromLTRB(12, 6, 12, 10),
              child: FrostedGlass(
                borderRadius: BorderRadius.circular(28),
                padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 6),
                child: Row(
                  children: [
                    Expanded(
                      child: TextField(
                        controller: _inputController,
                        minLines: 1,
                        maxLines: 4,
                        decoration: const InputDecoration(
                          filled: false,
                          hintText: 'Mesajını yaz...',
                          contentPadding: EdgeInsets.symmetric(horizontal: 8, vertical: 10),
                        ),
                      ),
                    ),
                    IconButton(
                      onPressed: _streaming ? null : _send,
                      style: IconButton.styleFrom(
                        backgroundColor: BlueHourColors.accent,
                        foregroundColor: BlueHourColors.bg,
                      ),
                      icon: _streaming
                          ? const SizedBox(
                              width: 18,
                              height: 18,
                              child: CircularProgressIndicator(strokeWidth: 2, color: BlueHourColors.bg),
                            )
                          : const Icon(Icons.arrow_upward_rounded, size: 20),
                    ),
                  ],
                ),
              ),
            ),
          ),
        ],
      ),
    );
  }
}
