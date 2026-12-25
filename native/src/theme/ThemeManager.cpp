#include "civicsense/theme/ThemeTokens.h"
#include "civicsense/theme/ThemeManager.h"

#include <algorithm>
#include <sstream>

namespace civicsense::theme {

std::string to_string(ExperienceTheme theme) {
    switch (theme) {
        case ExperienceTheme::KidsPlay: return "kids_play";
        case ExperienceTheme::Wonderland: return "wonderland";
        default: return "everyday_life";
    }
}

ExperienceTheme parse_experience_theme(const std::string& raw) {
    if (raw == "kids_play" || raw == "KidsPlay") return ExperienceTheme::KidsPlay;
    if (raw == "wonderland" || raw == "Wonderland") return ExperienceTheme::Wonderland;
    return ExperienceTheme::EverydayLife;
}

ExperienceProfile get_experience_profile(ExperienceTheme theme) {
    switch (theme) {
        case ExperienceTheme::KidsPlay:
            return {
                ExperienceTheme::KidsPlay,
                "kids_play",
                "Kids Play & Discover",
                "Playful, colourful, educational & guardian-safe",
                "Sky blue, turquoise, warm yellow, coral, mint, soft purple",
                1.08,
                22,
                54,
                240,
                true,
                true
            };
        case ExperienceTheme::Wonderland:
            return {
                ExperienceTheme::Wonderland,
                "wonderland",
                "Wonderland Experience",
                "Calm, dignified, storybook-inspired & easy to navigate",
                "Warm ivory, soft lavender, sage green, muted sky & deep navy text",
                1.14,
                20,
                56,
                260,
                false,
                false
            };
        default:
            return {
                ExperienceTheme::EverydayLife,
                "everyday_life",
                "Everyday Life",
                "Clean, modern, practical & efficient daily companion",
                "Civic navy, calm teal, crisp light neutrals & restrained glass",
                1.0,
                16,
                48,
                160,
                false,
                false
            };
    }
}

ColorTokens resolve_tokens(ExperienceTheme theme, bool dark, SurfaceMode surface) {
    if (surface == SurfaceMode::HighContrast) {
        if (dark) {
            return {
                "#000000", "#0A0A0A", "#000000", "#111111", "#000000", "#1A1A1A",
                "#FFFFFF", "#FFFFFF", "#E5E7EB",
                "#00E5FF", "#00B8D4", "#005F73",
                "#FFD600", "#69F0AE",
                "#69F0AE", "#FFD600", "#FF5252", "#40C4FF", "#E5E7EB",
                "#FFFFFF", "#FFD600", "#6B7280", "rgba(0,0,0,0.85)"
            };
        }
        return {
            "#FFFFFF", "#F8FAFC", "#FFFFFF", "#F1F5F9", "#FFFFFF", "#FFFFFF",
            "#000000", "#000000", "#1F2937",
            "#003366", "#001F3F", "#CCE5FF",
            "#00665C", "#5B21B6",
            "#065F46", "#92400E", "#991B1B", "#075985", "#374151",
            "#000000", "#003366", "#6B7280", "rgba(255,255,255,0.9)"
        };
    }

    if (theme == ExperienceTheme::KidsPlay) {
        if (dark) {
            return {
                "#0F1D36", "#162A4D", "#1B335C", "#223E6E", "rgba(27,51,92,0.82)", "#28487E",
                "#F8FAFC", "#E0F2FE", "#BAE6FD",
                "#38BDF8", "#0EA5E9", "#0369A1",
                "#FBBF24", "#FB7185",
                "#34D399", "#FBBF24", "#FB7185", "#38BDF8", "#94A3B8",
                "rgba(125,211,252,0.34)", "#FBBF24", "#475569", "rgba(15,29,54,0.72)"
            };
        }
        return {
            "#EBF8FF", "#FDF4E3", "#FFFFFF", "#F0FDFA", "rgba(255,255,255,0.84)", "#FFFFFF",
            "#0F2942", "#1E3A5F", "#486581",
            "#0284C7", "#0369A1", "#BAE6FD",
            "#14B8A6", "#F97316",
            "#10B981", "#F59E0B", "#EF4444", "#0284C7", "#64748B",
            "rgba(2,132,199,0.22)", "#7C3AED", "#94A3B8", "rgba(15,41,66,0.45)"
        };
    }

    if (theme == ExperienceTheme::Wonderland) {
        if (dark) {
            return {
                "#18222C", "#1E2D36", "#22313F", "#283B4A", "rgba(34,49,63,0.85)", "#2E4354",
                "#F9F6EE", "#E6E2D6", "#CBC5B5",
                "#7DB3A4", "#5F9687", "#355C54",
                "#D8B4F8", "#F4C29F",
                "#86EFAC", "#FCD34D", "#FCA5A5", "#93C5FD", "#A8A29E",
                "rgba(230,226,214,0.28)", "#FCD34D", "#64748B", "rgba(24,34,44,0.72)"
            };
        }
        return {
            "#FBF8F1", "#EEF4F1", "#FFFEF9", "#F3EFF8", "rgba(255,254,249,0.88)", "#FFFFFF",
            "#1A314A", "#334E68", "#5C6F82",
            "#2E6F65", "#21554D", "#D6ECE6",
            "#7E6BA6", "#C88A5B",
            "#2F7D57", "#B7791F", "#B43C3C", "#2B6CB0", "#6B7280",
            "rgba(26,49,74,0.16)", "#2E6F65", "#9CA3AF", "rgba(26,49,74,0.42)"
        };
    }

    // Default: EverydayLife
    if (dark) {
        return {
            "#0B1628", "#0F2038", "#13233D", "#1A2E4D", "rgba(19,35,61,0.80)", "#1F3659",
            "#F8FAFC", "#CBD5E1", "#94A3B8",
            "#38BDF8", "#0284C7", "#164E63",
            "#2DD4BF", "#60A5FA",
            "#34D399", "#FBBF24", "#F87171", "#60A5FA", "#94A3B8",
            "rgba(148,163,184,0.26)", "#2DD4BF", "#475569", "rgba(11,22,40,0.72)"
        };
    }
    return {
        "#F1F5F9", "#E6F4F3", "#FFFFFF", "#F8FAFC", "rgba(255,255,255,0.82)", "#FFFFFF",
        "#0F172A", "#334155", "#64748B",
        "#16345B", "#0F2644", "#DBEAFE",
        "#078A83", "#1E5B93",
        "#059669", "#D97706", "#DC2626", "#1E5B93", "#64748B",
        "rgba(22,52,91,0.14)", "#078A83", "#94A3B8", "rgba(15,23,42,0.46)"
    };
}

void ThemeManager::start_preview(ExperienceTheme theme) {
    preview_theme_ = theme;
    previewing_ = true;
}

void ThemeManager::cancel_preview() {
    preview_theme_ = active_theme_;
    previewing_ = false;
}

void ThemeManager::apply_theme(ExperienceTheme theme) {
    active_theme_ = theme;
    preview_theme_ = theme;
    previewing_ = false;
    font_scale_ = get_experience_profile(theme).defaultFontScale;
}

void ThemeManager::restore_default() {
    apply_theme(ExperienceTheme::EverydayLife);
    appearance_ = AppearanceMode::Light;
    surface_mode_ = SurfaceMode::AdaptiveGlass;
    reduced_motion_ = false;
    reduced_transparency_ = false;
    simple_view_ = false;
    font_scale_ = 1.0;
}

void ThemeManager::set_surface_mode(SurfaceMode mode) {
    surface_mode_ = mode;
    reduced_transparency_ = (mode != SurfaceMode::AdaptiveGlass);
}

void ThemeManager::set_reduced_transparency(bool v) {
    reduced_transparency_ = v;
    if (v && surface_mode_ == SurfaceMode::AdaptiveGlass) {
        surface_mode_ = SurfaceMode::Solid;
    }
}

void ThemeManager::set_font_scale(double s) {
    font_scale_ = std::clamp(s, 0.9, 1.6);
}

ExperienceProfile ThemeManager::current_profile() const {
    return get_experience_profile(previewing_ ? preview_theme_ : active_theme_);
}

ColorTokens ThemeManager::current_tokens(bool system_dark) const {
    const bool is_dark = (appearance_ == AppearanceMode::Dark) ||
                         (appearance_ == AppearanceMode::System && system_dark);
    const SurfaceMode effective_surface =
        (surface_mode_ == SurfaceMode::AdaptiveGlass && reduced_transparency_)
            ? SurfaceMode::Solid
            : surface_mode_;
    return resolve_tokens(previewing_ ? preview_theme_ : active_theme_, is_dark, effective_surface);
}

int ThemeManager::effective_anim_ms() const {
    if (reduced_motion_) return 0;
    return current_profile().animDurationMs;
}

std::string ThemeManager::serialize_state() const {
    std::ostringstream oss;
    oss << "{\"active_theme\":\"" << to_string(active_theme_)
        << "\",\"font_scale\":" << font_scale_
        << ",\"reduced_motion\":" << (reduced_motion_ ? "true" : "false")
        << ",\"reduced_transparency\":" << (reduced_transparency_ ? "true" : "false")
        << "}";
    return oss.str();
}

} // namespace civicsense::theme
