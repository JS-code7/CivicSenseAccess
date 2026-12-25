#pragma once

#include "civicsense/theme/ThemeTokens.h"
#include <string>

namespace civicsense::theme {

class ThemeManager {
public:
    ThemeManager() = default;

    ExperienceTheme active_theme() const { return active_theme_; }
    ExperienceTheme preview_theme() const { return preview_theme_; }
    bool is_previewing() const { return previewing_; }
    AppearanceMode appearance() const { return appearance_; }
    SurfaceMode surface_mode() const { return surface_mode_; }
    bool reduced_motion() const { return reduced_motion_; }
    bool reduced_transparency() const { return reduced_transparency_; }
    bool simple_view() const { return simple_view_; }
    double font_scale() const { return font_scale_; }

    void start_preview(ExperienceTheme theme);
    void cancel_preview();
    void apply_theme(ExperienceTheme theme);
    void restore_default();

    void set_appearance(AppearanceMode mode) { appearance_ = mode; }
    void set_surface_mode(SurfaceMode mode);
    void set_reduced_motion(bool v) { reduced_motion_ = v; }
    void set_reduced_transparency(bool v);
    void set_simple_view(bool v) { simple_view_ = v; }
    void set_font_scale(double s);

    ExperienceProfile current_profile() const;
    ColorTokens current_tokens(bool system_dark = false) const;
    int effective_anim_ms() const;
    std::string serialize_state() const;

private:
    ExperienceTheme active_theme_{ExperienceTheme::EverydayLife};
    ExperienceTheme preview_theme_{ExperienceTheme::EverydayLife};
    bool previewing_{false};
    AppearanceMode appearance_{AppearanceMode::Light};
    SurfaceMode surface_mode_{SurfaceMode::AdaptiveGlass};
    bool reduced_motion_{false};
    bool reduced_transparency_{false};
    bool simple_view_{false};
    double font_scale_{1.0};
};

} // namespace civicsense::theme
