#include "civicsense/theme/ThemeManager.h"

#include <cassert>
#include <iostream>

int main() {
    using namespace civicsense::theme;

    ThemeManager mgr;
    assert(mgr.active_theme() == ExperienceTheme::EverydayLife);

    // Preview must not overwrite active theme until applied
    mgr.start_preview(ExperienceTheme::KidsPlay);
    assert(mgr.is_previewing());
    assert(mgr.active_theme() == ExperienceTheme::EverydayLife);
    assert(mgr.current_profile().id == "kids_play");
    assert(mgr.current_profile().guardianControlsAvailable);
    assert(mgr.current_profile().safeGamificationEnabled);

    mgr.cancel_preview();
    assert(!mgr.is_previewing());
    assert(mgr.current_profile().id == "everyday_life");

    // Apply Wonderland and check distinct tokens & calm defaults
    mgr.apply_theme(ExperienceTheme::Wonderland);
    assert(mgr.active_theme() == ExperienceTheme::Wonderland);
    assert(mgr.current_profile().minTouchDp >= 56);
    auto w_light = mgr.current_tokens(false);
    assert(w_light.backgroundPrimary == "#FBF8F1");

    // High contrast fallback must override glass
    mgr.set_surface_mode(SurfaceMode::HighContrast);
    auto w_hc = mgr.current_tokens(false);
    assert(w_hc.backgroundPrimary == "#FFFFFF");
    assert(w_hc.textPrimary == "#000000");

    // Reduced motion disables nonessential animation
    mgr.set_reduced_motion(true);
    assert(mgr.effective_anim_ms() == 0);

    // Restore default resets cleanly
    mgr.restore_default();
    assert(mgr.active_theme() == ExperienceTheme::EverydayLife);
    assert(mgr.effective_anim_ms() > 0);
    assert(mgr.serialize_state().find("everyday_life") != std::string::npos);

    std::cout << "ALL CIVICSENSE v3.0 THEME ENGINE TESTS PASSED\n";
    return 0;
}
