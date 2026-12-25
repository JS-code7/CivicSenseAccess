#pragma once

#include <string>
#include <unordered_map>
#include <vector>

namespace civicsense {

enum class Language { En, Hi, Gu };
enum class Sector { Health, Government, Everyday, General };
enum class ViewMode { Standard, Simple };
enum class SurfaceMode { AdaptiveGlass, Solid, HighContrast };
enum class ThemeMode { Light, Dark, System };
enum class DocumentStatus { Required, Added, Missing, Expired, Unclear, NeedsReview };

struct SourceCitation {
    std::string source_id;
    std::string issuer;
    std::string title;
    std::string jurisdiction;
    std::string section;
    std::string version_date;
    std::string last_checked;
    std::string freshness;
    std::string excerpt;
};

struct DocumentItem {
    std::string id;
    std::string name;
    DocumentStatus status;
    bool required{true};
    std::string expiry_date;
};

struct ReadinessSummary {
    int total_required{0};
    int added_count{0};
    int missing_count{0};
    int expired_count{0};
    int needs_review_count{0};
    bool ready_for_draft{false};
    std::string note;
};

struct JourneyPlan {
    Sector sector{Sector::General};
    std::string intent;
    std::string state;
    std::vector<std::string> missing_fields;
    std::string next_question;
    std::string next_permitted_action;
    bool requires_confirmation{true};
};

struct OrchestratorResponse {
    Language detected_language{Language::En};
    std::string transcript;
    JourneyPlan plan;
    std::vector<SourceCitation> citations;
    std::string summary;
    std::string safety_note;
    std::vector<std::string> engine_trace;
};

struct AccessibilityProfile {
    Language language{Language::En};
    ViewMode view_mode{ViewMode::Standard};
    ThemeMode theme_mode{ThemeMode::System};
    SurfaceMode surface_mode{SurfaceMode::AdaptiveGlass};
    double font_scale{1.0};
    bool reduced_motion{false};
    bool captions_enabled{true};
    bool tts_enabled{false};
    bool haptics_enabled{false};
};

struct AacPhrase {
    std::string id;
    std::string en;
    std::string hi;
    std::string gu;
};

struct AllergyCheckResult {
    std::string verdict;
    std::vector<std::string> matched_allergens;
    std::string disclaimer;
};

} // namespace civicsense
