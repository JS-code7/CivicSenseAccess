#pragma once

#include <string>

namespace civicsense::theme {

enum class ExperienceTheme {
    KidsPlay,
    EverydayLife,
    Wonderland
};

enum class AppearanceMode {
    Light,
    Dark,
    System
};

enum class SurfaceMode {
    AdaptiveGlass,
    Solid,
    HighContrast
};

struct ColorTokens {
    std::string backgroundPrimary;
    std::string backgroundSecondary;
    std::string surfacePrimary;
    std::string surfaceSecondary;
    std::string surfaceGlass;
    std::string surfaceElevated;

    std::string textPrimary;
    std::string textSecondary;
    std::string textMuted;

    std::string primary;
    std::string primaryPressed;
    std::string primarySelected;

    std::string accent;
    std::string accentSecondary;

    std::string success;
    std::string warning;
    std::string error;
    std::string information;
    std::string neutral;

    std::string border;
    std::string focus;
    std::string disabled;
    std::string overlay;
};

struct ExperienceProfile {
    ExperienceTheme theme{ExperienceTheme::EverydayLife};
    std::string id;
    std::string displayName;
    std::string subtitle;
    std::string visualStyle;
    double defaultFontScale{1.0};
    int cornerRadius{16};
    int minTouchDp{48};
    int animDurationMs{180};
    bool guardianControlsAvailable{false};
    bool safeGamificationEnabled{false};
};

std::string to_string(ExperienceTheme theme);
ExperienceTheme parse_experience_theme(const std::string& raw);
ExperienceProfile get_experience_profile(ExperienceTheme theme);
ColorTokens resolve_tokens(ExperienceTheme theme, bool dark, SurfaceMode surface);

} // namespace civicsense::theme
