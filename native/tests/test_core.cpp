#include "civicsense/engines.hpp"

#include <cassert>
#include <iostream>

int main() {
    using namespace civicsense;

    CivicSenseOrchestrator orch;

    // 1. BhashaBridge + Need2Path + EvidenceLock (Gujarati script detection)
    auto r_gu = orch.process_query("મારે આવકનો દાખલો યોજના જોઈએ છે", Language::En, {});
    assert(r_gu.detected_language == Language::Gu);
    assert(r_gu.plan.sector == Sector::Government);
    assert(r_gu.plan.state == "collecting_facts");
    assert(!r_gu.citations.empty() && r_gu.citations.front().source_id == "DEMO-GOV-001");

    // 2. State machine transition guard
    assert(orch.need2path().can_transition("intake", "collecting_facts"));
    assert(!orch.need2path().can_transition("intake", "saved_draft"));
    assert(orch.need2path().can_transition("ready_for_confirmation", "saved_draft"));

    // 3. DocSense readiness check
    std::vector<DocumentItem> docs = {
        {"d1", "ID Proof", DocumentStatus::Added, true, "2030-01-01"},
        {"d2", "Address Proof", DocumentStatus::Missing, true, ""}
    };
    auto summary = orch.docsense().summarize(docs);
    assert(!summary.ready_for_draft);
    assert(summary.missing_count == 1);

    // 4. Allergy preflight uncertainty handling
    auto a1 = orch.health_safety().check_allergens("Flour, sugar, peanut oil", {"peanut"});
    assert(a1.verdict == "Declared allergen found");
    auto a2 = orch.health_safety().check_allergens("Water, may contain soy", {"peanut"});
    assert(a2.verdict == "May contain");
    auto a3 = orch.health_safety().check_allergens("N/A", {"peanut"});
    assert(a3.verdict == "Unable to verify");

    // 5. AccessCore font scale clamp & AAC phrases
    AccessibilityProfile prof;
    prof.font_scale = 3.0;
    assert(orch.access().sanitize(prof).font_scale == 1.6);
    assert(orch.access().aac_phrases().size() >= 6);

    // 6. Emergency requires confirmation
    auto r_sos = orch.process_query("Emergency SOS fall", Language::En, {});
    assert(r_sos.plan.intent == "health_emergency");
    assert(r_sos.plan.requires_confirmation);

    std::cout << "ALL 6 CIVICSENSE C++20 CORE TESTS PASSED\n";
    return 0;
}
