import 'dart:math' as math;
import 'dart:ui';
import 'package:flutter/material.dart';

/// Bunnyod Midnight Obsidian & Steel Palette — zero purple, zero pink, zero borders.
/// #131614 Vampire Black | #14243D Midnight Blue | #364244 Dark Slate Gray
/// #2F4A81 Dark Steel Blue | #768FB2 Glaucous
class BlueHourColors {
  static const Color bg = Color(0xFF000000);
  static const Color bgRaised = Color(0xFF0A0A0C);
  static const Color navy = Color(0xFF121216);
  static const Color slate = Color(0xFF1A1A20);
  static const Color steel = Color(0xFF2F4A81);
  static const Color accent = Color(0xFF768FB2);
  static const Color ink = Color(0xFFF3F5F8);
  static const Color ink2 = Color(0xFFB4BAC4);
  static const Color ink3 = Color(0xFF7C828D);
  static const Color danger = Color(0xFFD96B6B);
  static const Color success = Color(0xFF6BC49C);

  static Color surface1 = const Color(0xFFFFFFFF).withValues(alpha: 0.06);
  static Color surface2 = const Color(0xFFFFFFFF).withValues(alpha: 0.10);
  static Color surface3 = const Color(0xFFFFFFFF).withValues(alpha: 0.16);
  static Color glassBg = bg.withValues(alpha: 0.28);
  static Color glassSoftBg = bgRaised.withValues(alpha: 0.36);
}

ThemeData buildBlueHourTheme() {
  return ThemeData(
    useMaterial3: true,
    brightness: Brightness.dark,
    scaffoldBackgroundColor: BlueHourColors.bg,
    colorScheme: const ColorScheme.dark(
      surface: BlueHourColors.bgRaised,
      primary: BlueHourColors.steel,
      secondary: BlueHourColors.accent,
      onSurface: BlueHourColors.ink,
      onPrimary: BlueHourColors.ink,
      error: BlueHourColors.danger,
    ),
    textTheme: const TextTheme(
      headlineSmall: TextStyle(color: BlueHourColors.ink, fontWeight: FontWeight.w600, letterSpacing: -0.4),
      titleMedium: TextStyle(color: BlueHourColors.ink, fontWeight: FontWeight.w600),
      bodyMedium: TextStyle(color: BlueHourColors.ink2, height: 1.45),
      bodySmall: TextStyle(color: BlueHourColors.ink3),
    ),
    inputDecorationTheme: InputDecorationTheme(
      filled: true,
      fillColor: BlueHourColors.surface2,
      border: OutlineInputBorder(
        borderRadius: BorderRadius.circular(18),
        borderSide: BorderSide.none,
      ),
      hintStyle: const TextStyle(color: BlueHourColors.ink3),
      contentPadding: const EdgeInsets.symmetric(horizontal: 16, vertical: 14),
    ),
  );
}

/// Reusable frosted glass container with real BackdropFilter blur and zero borders.
class FrostedGlass extends StatelessWidget {
  const FrostedGlass({
    super.key,
    required this.child,
    this.borderRadius = const BorderRadius.all(Radius.circular(24)),
    this.padding,
    this.soft = false,
  });

  final Widget child;
  final BorderRadius borderRadius;
  final EdgeInsetsGeometry? padding;
  final bool soft;

  @override
  Widget build(BuildContext context) {
    return ClipRRect(
      borderRadius: borderRadius,
      child: BackdropFilter(
        filter: ImageFilter.blur(sigmaX: soft ? 20 : 26, sigmaY: soft ? 20 : 26),
        child: Container(
          padding: padding,
          decoration: BoxDecoration(
            color: soft ? BlueHourColors.glassSoftBg : BlueHourColors.glassBg,
            borderRadius: borderRadius,
          ),
          child: child,
        ),
      ),
    );
  }
}

/// Ultra-lightweight, zero-CPU-after-first-frame starfield + subtle grain backdrop.
class AtmosphereBackdrop extends StatelessWidget {
  const AtmosphereBackdrop({super.key});

  @override
  Widget build(BuildContext context) {
    return const IgnorePointer(
      child: RepaintBoundary(
        child: CustomPaint(
          painter: _AtmospherePainter(),
          size: Size.infinite,
        ),
      ),
    );
  }
}

class _AtmospherePainter extends CustomPainter {
  const _AtmospherePainter();

  @override
  void paint(Canvas canvas, Size size) {
    final rng = math.Random(42);
    final starPaint = Paint()..style = PaintingStyle.fill;

    // 36 crisp micro-stars in Starlight (#EDF2F8) and Glaucous (#768FB2)
    for (int i = 0; i < 36; i++) {
      final dx = rng.nextDouble() * size.width;
      final dy = rng.nextDouble() * size.height;
      final radius = 0.6 + rng.nextDouble() * 0.85;
      final alpha = 0.22 + rng.nextDouble() * 0.32;
      starPaint.color = (i % 3 == 0 ? BlueHourColors.accent : BlueHourColors.ink).withValues(alpha: alpha);
      canvas.drawCircle(Offset(dx, dy), radius, starPaint);
    }

    // 3 delicate 4-point starlight glints
    final glints = <Offset>[
      Offset(size.width * 0.22, size.height * 0.16),
      Offset(size.width * 0.82, size.height * 0.24),
      Offset(size.width * 0.38, size.height * 0.78),
    ];
    for (final center in glints) {
      const s = 5.5;
      final path = Path()
        ..moveTo(center.dx, center.dy - s)
        ..quadraticBezierTo(center.dx, center.dy, center.dx + s, center.dy)
        ..quadraticBezierTo(center.dx, center.dy, center.dx, center.dy + s)
        ..quadraticBezierTo(center.dx, center.dy, center.dx - s, center.dy)
        ..quadraticBezierTo(center.dx, center.dy, center.dx, center.dy - s)
        ..close();
      starPaint.color = BlueHourColors.ink.withValues(alpha: 0.58);
      canvas.drawPath(path, starPaint);
    }

    // Ultra-subtle deterministic grain speckles
    final grainPaint = Paint()..color = BlueHourColors.ink.withValues(alpha: 0.025);
    for (int i = 0; i < 180; i++) {
      final gx = rng.nextDouble() * size.width;
      final gy = rng.nextDouble() * size.height;
      canvas.drawRect(Rect.fromLTWH(gx, gy, 1.2, 1.2), grainPaint);
    }
  }

  @override
  bool shouldRepaint(covariant CustomPainter oldDelegate) => false;
}

/// Crisp sliced Bunnyod chibi mascot sticker from bundled assets.
class BunnySticker extends StatelessWidget {
  const BunnySticker({super.key, required this.id, this.size = 48});

  final String id;
  final double size;

  @override
  Widget build(BuildContext context) {
    return Image.asset(
      'assets/stickers/$id.png',
      width: size,
      height: size,
      fit: BoxFit.contain,
      filterQuality: FilterQuality.medium,
      errorBuilder: (_, _, _) => SizedBox(width: size, height: size),
    );
  }
}
