#include "civicsense/engines.hpp"

#include <algorithm>
#include <cctype>
#include <sstream>

namespace civicsense {

namespace {
std::string to_lower(std::string s) {
    std::transform(s.begin(), s.end(), s.begin(), [](unsigned char c) {
        return static_cast<char>(std::tolower(c));
    });
    return s;
}

bool contains_any(const std::string& haystack, const std::vector<std::string>& needles) {
    for (const auto& n : needles) {
        if (haystack.find(n) != std::string::npos) return true;
    }
    return false;
}
} // namespace

std::string to_string(Language lang) {
    switch (lang) {
        case Language::Hi: return "hi";
        case Language::Gu: return "gu";
        default: return "en";
    }
}

std::string to_string(Sector sector) {
    switch (sector) {
        case Sector::Health: return "health";
        case Sector::Government: return "government";
        case Sector::Everyday: return "everyday";
        default: return "general";
    }
}

Language BhashaBridgeEngine::detect_language(const std::string& utf8_text, Language fallback) const {
    // Check UTF-8 3-byte sequences for Devanagari (U+0900..U+097F) and Gujarati (U+0A80..U+0AFF)
    for (size_t i = 0; i + 2 < utf8_text.size(); ++i) {
        auto b0 = static_cast<unsigned char>(utf8_text[i]);
        auto b1 = static_cast<unsigned char>(utf8_text[i + 1]);
        if (b0 == 0xE0) {
            if (b1 == 0xAA || b1 == 0xAB) return Language::Gu;
            if (b1 == 0xA4 || b1 == 0xA5) return Language::Hi;
        }
    }
    return fallback;
}

std::string BhashaBridgeEngine::normalize_transcript(const std::string& raw) const {
    std::istringstream iss(raw);
    std::string word, out;
    while (iss >> word) {
        if (!out.empty()) out += ' ';
        out += word;
    }
    return out;
}

JourneyPlan Need2PathEngine::classify_and_plan(
    const std::string& transcript,
    const std::unordered_map<std::string, std::string>& confirmed_facts) const {
    const auto lower = to_lower(transcript);
    JourneyPlan plan;

    if (contains_any(lower, {"emergency", "sos", "fall", "ambulance", "112"})) {
        plan.sector = Sector::Health;
        plan.intent = "health_emergency";
        plan.state = "ready_for_confirmation";
        plan.next_permitted_action = "Open Emergency Plan and wait for explicit user tap to dial 112.";
        plan.requires_confirmation = true;
        return plan;
    }

    if (contains_any(lower, {"allerg", "ingredient", "peanut", "milk", "gluten"})) {
        plan.sector = Sector::Health;
        plan.intent = "health_allergy_check";
        if (!confirmed_facts.count("ingredients_text") || confirmed_facts.at("ingredients_text").empty()) {
            plan.state = "collecting_facts";
            plan.missing_fields.push_back("ingredients_text");
            plan.next_question = "Please enter the exact ingredient list printed on the label.";
            plan.next_permitted_action = "Provide ingredients_text or cancel.";
            return plan;
        }
    } else if (contains_any(lower, {"medicine", "medication", "pill", "tablet", "reminder"})) {
        plan.sector = Sector::Health;
        plan.intent = "health_medication";
        if (!confirmed_facts.count("medicine_name") || confirmed_facts.at("medicine_name").empty()) {
            plan.state = "collecting_facts";
            plan.missing_fields.push_back("medicine_name");
            plan.next_question = "What medicine label name would you like to record?";
            plan.next_permitted_action = "Provide medicine_name or cancel.";
            return plan;
        }
    } else if (contains_any(lower, {"bill", "electricity", "water", "gas", "rent", "internet"})) {
        plan.sector = Sector::Everyday;
        plan.intent = "everyday_bill";
    } else if (contains_any(lower, {"ration", "pension", "certificate", "scheme", "government", "yojana", "દાખલો", "યોજના", "योजना"})) {
        plan.sector = Sector::Government;
        plan.intent = "gov_service_check";
        if (!confirmed_facts.count("district") || confirmed_facts.at("district").empty()) {
            plan.state = "collecting_facts";
            plan.missing_fields.push_back("district");
            plan.next_question = "Which district or city should we check (manual entry)?";
            plan.next_permitted_action = "Provide district or pause.";
            return plan;
        }
    } else {
        plan.sector = Sector::General;
        plan.intent = "general_help";
        plan.state = "intake";
        plan.next_question = "Which area would you like help with: Health, Government, or Everyday Life?";
        plan.next_permitted_action = "Select a sector to continue.";
        plan.requires_confirmation = false;
        return plan;
    }

    plan.state = "ready_for_confirmation";
    plan.next_permitted_action = "Review EvidenceLock citations and confirm before saving draft.";
    plan.requires_confirmation = true;
    return plan;
}

bool Need2PathEngine::can_transition(const std::string& current_state, const std::string& next_state) const {
    if (current_state == "intake") return next_state == "collecting_facts" || next_state == "cancelled";
    if (current_state == "collecting_facts") return next_state == "review_evidence" || next_state == "paused" || next_state == "cancelled";
    if (current_state == "paused") return next_state == "collecting_facts" || next_state == "cancelled";
    if (current_state == "review_evidence") return next_state == "ready_for_confirmation" || next_state == "collecting_facts" || next_state == "cancelled";
    if (current_state == "ready_for_confirmation") return next_state == "saved_draft" || next_state == "collecting_facts" || next_state == "cancelled";
    if (current_state == "saved_draft") return next_state == "archived";
    return false;
}

EvidenceLockEngine::EvidenceLockEngine() {
    sources_.push_back({
        "DEMO-GOV-001",
        "CivicSense Synthetic Service Pack (DEMO)",
        "Public Document & Income Certificate Readiness Checklist",
        "India / Local (Demo Pack — Not Official)",
        "Section 2.1",
        "2026-12-01",
        "2026-12-25",
        "DEMO_PACK",
        "SERVICE PACK CONFIGURATION REQUIRED: Illustrative checklist only. Does not establish official eligibility."
    });
    sources_.push_back({
        "DEMO-HLT-001",
        "CivicSense Safety Reference (DEMO)",
        "Medication Reminder & Non-Diagnostic Guidance",
        "General Consumer Safety",
        "Section 1",
        "2026-12-01",
        "2026-12-25",
        "DEMO_PACK",
        "User-entered or clinician-confirmed instructions only. No diagnosis or dose adjustment."
    });
    sources_.push_back({
        "DEMO-HLT-002",
        "CivicSense Safety Reference (DEMO)",
        "Allergy Label Preflight Notice",
        "General Consumer Safety",
        "Section 3",
        "2026-12-01",
        "2026-12-25",
        "DEMO_PACK",
        "Text-match only. Cannot guarantee food safety, especially with incomplete labels."
    });
    sources_.push_back({
        "DEMO-EVD-001",
        "CivicSense Everyday Pack (DEMO)",
        "Household Bill Tracking Policy",
        "Local Offline Tool",
        "Section 1",
        "2026-12-01",
        "2026-12-25",
        "DEMO_PACK",
        "Local tracking only. No payment processing without authorised integration."
    });
}

std::vector<SourceCitation> EvidenceLockEngine::list_sources() const {
    return sources_;
}

std::vector<SourceCitation> EvidenceLockEngine::retrieve_for_intent(const std::string& intent) const {
    std::string target_id;
    if (intent == "gov_service_check") target_id = "DEMO-GOV-001";
    else if (intent == "health_medication") target_id = "DEMO-HLT-001";
    else if (intent == "health_allergy_check") target_id = "DEMO-HLT-002";
    else if (intent == "everyday_bill") target_id = "DEMO-EVD-001";

    std::vector<SourceCitation> out;
    for (const auto& s : sources_) {
        if (s.source_id == target_id) out.push_back(s);
    }
    return out;
}

ReadinessSummary DocSenseEngine::summarize(const std::vector<DocumentItem>& docs) const {
    ReadinessSummary r;
    for (const auto& d : docs) {
        if (!d.required) continue;
        ++r.total_required;
        switch (d.status) {
            case DocumentStatus::Added: ++r.added_count; break;
            case DocumentStatus::Missing:
            case DocumentStatus::Required: ++r.missing_count; break;
            case DocumentStatus::Expired: ++r.expired_count; break;
            case DocumentStatus::Unclear:
            case DocumentStatus::NeedsReview: ++r.needs_review_count; break;
        }
    }
    r.ready_for_draft = (r.total_required > 0 && r.missing_count == 0 && r.expired_count == 0 && r.needs_review_count == 0);
    r.note = r.ready_for_draft
        ? "Local checklist complete for draft review. Local validation is NOT official approval."
        : "Required documents remain missing, expired, or need manual review.";
    return r;
}

AccessibilityProfile AccessCoreEngine::sanitize(const AccessibilityProfile& input) const {
    AccessibilityProfile out = input;
    out.font_scale = std::clamp(out.font_scale, 0.9, 1.6);
    return out;
}

std::vector<AacPhrase> AccessCoreEngine::aac_phrases() const {
    return {
        {"aac-1", "I need help please.", "मुझे कृपया मदद चाहिए।", "મને કૃપા કરીને મદદ જોઈએ છે."},
        {"aac-2", "Please speak more slowly.", "कृपया धीरे बोलें।", "કૃપા કરીને ધીમે બોલો."},
        {"aac-3", "Please show me this in writing.", "कृपया यह लिखकर दिखाएँ।", "કૃપા કરીને આ લખીને બતાવો."},
        {"aac-4", "I am okay right now.", "मैं अभी ठीक हूँ।", "હું અત્યારે ઠીક છું."},
        {"aac-5", "Please call my trusted contact.", "कृपया मेरे विश्वसनीय संपर्क को कॉल करें।", "કૃપા કરીને મારા વિશ્વસનીય સંપર્કને કૉલ કરો."},
        {"aac-6", "I need water.", "मुझे पानी चाहिए।", "મને પાણી જોઈએ છે."}
    };
}

std::string CivicPulseEngine::delivery_state(bool quiet_hours) const {
    return quiet_hours ? "scheduled" : "delivered";
}

AllergyCheckResult HealthSafetyEngine::check_allergens(
    const std::string& ingredients_text,
    const std::vector<std::string>& declared_allergens) const {
    AllergyCheckResult res;
    res.disclaimer = "Never guarantees food safety, especially with incomplete or illegible labels.";
    const auto lower = to_lower(ingredients_text);
    for (const auto& a : declared_allergens) {
        if (!a.empty() && lower.find(to_lower(a)) != std::string::npos) {
            res.matched_allergens.push_back(a);
        }
    }
    if (!res.matched_allergens.empty()) {
        res.verdict = "Declared allergen found";
    } else if (lower.find("may contain") != std::string::npos || lower.find("traces of") != std::string::npos) {
        res.verdict = "May contain";
    } else if (ingredients_text.size() < 8) {
        res.verdict = "Unable to verify";
    } else {
        res.verdict = "No match visible";
    }
    return res;
}

OrchestratorResponse CivicSenseOrchestrator::process_query(
    const std::string& raw_input,
    Language preferred_language,
    const std::unordered_map<std::string, std::string>& confirmed_facts) const {
    OrchestratorResponse resp;
    resp.transcript = bhasha_.normalize_transcript(raw_input);
    resp.detected_language = bhasha_.detect_language(resp.transcript, preferred_language);
    resp.plan = need2path_.classify_and_plan(resp.transcript, confirmed_facts);
    resp.citations = evidence_.retrieve_for_intent(resp.plan.intent);
    resp.engine_trace = {"BhashaBridge", "Need2Path", "EvidenceLock", "AccessCore"};

    if (resp.citations.empty()) {
        resp.summary = "Not Verified: no approved source pack matches this request yet.";
    } else {
        resp.summary = "Matched demo reference " + resp.citations.front().source_id + ": " + resp.citations.front().title;
    }

    switch (resp.plan.sector) {
        case Sector::Health:
            resp.safety_note = "Non-diagnostic guidance only. No diagnosis, prescription, or allergen guarantee.";
            break;
        case Sector::Government:
            resp.safety_note = "Potential-match pathway only — not official eligibility or portal submission.";
            break;
        case Sector::Everyday:
            resp.safety_note = "Offline household helper. OCR values are suggestions; no payment processing.";
            break;
        default:
            resp.safety_note = "Review sources and confirm every action explicitly.";
            break;
    }
    return resp;
}

} // namespace civicsense
