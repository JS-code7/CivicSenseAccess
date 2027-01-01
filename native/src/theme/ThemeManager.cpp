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
                "#221813", "#2C1F19", "#33251E", "#3E2E25", "rgba(51,37,30,0.90)", "#4A372C",
                "#FBF3E8", "#E6C9B8", "#C9AA98",
                "#F2BA63", "#D49B54", "#6B432E",
                "#D77C6A", "#89967C",
                "#9FB08E", "#F2BA63", "#E89382", "#E6C9B8", "#C9AA98",
                "rgba(251,243,232,0.16)", "#F2BA63", "#6E5A4F", "rgba(34,24,19,0.74)"
            };
        }
        return {
            "#FBF3E8", "#F8E5D4", "#FFFCF7", "#F8E5D4", "rgba(255,252,247,0.92)", "#FFFFFF",
            "#27231F", "#594A3E", "#736255",
            "#C46B48", "#A95738", "rgba(242,186,99,0.28)",
            "#7A8B6B", "#D49B54",
            "#474D3F", "#6D4E26", "#7A3F34", "#6B432E", "#736255",
            "rgba(107,67,46,0.16)", "#D49B54", "#9F9187", "rgba(39,35,31,0.45)"
        };
    }

    if (theme == ExperienceTheme::Wonderland) {
        if (dark) {
            return {
                "#181C16", "#20261D", "#262D23", "#313A2D", "rgba(38,45,35,0.90)", "#3B4636",
                "#F6F0E8", "#CFD6C5", "#A5AE9B",
                "#A3B195", "#89967C", "#3B4636",
                "#E6C9B8", "#D49B54",
                "#A3B195", "#E5B16C", "#E89382", "#E6C9B8", "#A5AE9B",
                "rgba(246,240,232,0.14)", "#E6C9B8", "#6B7263", "rgba(24,28,22,0.74)"
            };
        }
        return {
            "#FBF8F1", "#ECEFE6", "#FFFCF7", "#ECEFE6", "rgba(255,252,247,0.90)", "#FFFFFF",
            "#27231F", "#4E5548", "#6A7263",
            "#4E5B46", "#3B4636", "rgba(137,150,124,0.18)",
            "#89967C", "#E6C9B8",
            "#474D3F", "#6D4E26", "#7A3F34", "#4E5B46", "#6A7263",
            "rgba(59,70,54,0.14)", "#89967C", "#9A9F93", "rgba(39,35,31,0.42)"
        };
    }

    // Default: EverydayLife (MynU Warm Ceramic / Espresso Dark)
    if (dark) {
        return {
            "#1B1714", "#221D19", "#26211D", "#302924", "rgba(38,33,29,0.90)", "#38302A",
            "#F6F0E8", "#D6CABC", "#ABA093",
            "#D49B54", "#B9823E", "#3A271E",
            "#9FB08E", "#E6C9B8",
            "#9FB08E", "#E5B16C", "#E89382", "#D9B69A", "#ABA093",
            "rgba(246,240,232,0.11)", "#E5B16C", "#6A5F55", "rgba(27,23,20,0.76)"
        };
    }
    return {
        "#F6F0E8", "#EFE6DA", "#FFFCF7", "#F0E3D7", "rgba(255,252,247,0.90)", "#FFFFFF",
        "#27231F", "#594F46", "#70655B",
        "#6B432E", "#523222", "rgba(212,155,84,0.16)",
        "#D49B54", "#89967C",
        "#474D3F", "#6D4E26", "#7A3F34", "#6B432E", "#70655B",
        "rgba(107,67,46,0.14)", "#D49B54", "#9E9388", "rgba(39,35,31,0.46)"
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
