#pragma once

#include "civicsense/models.hpp"
#include <string>
#include <unordered_map>
#include <vector>

namespace civicsense {

class BhashaBridgeEngine {
public:
    Language detect_language(const std::string& utf8_text, Language fallback) const;
    std::string normalize_transcript(const std::string& raw) const;
};

class Need2PathEngine {
public:
    JourneyPlan classify_and_plan(
        const std::string& transcript,
        const std::unordered_map<std::string, std::string>& confirmed_facts) const;
    bool can_transition(const std::string& current_state, const std::string& next_state) const;
};

class EvidenceLockEngine {
public:
    EvidenceLockEngine();
    std::vector<SourceCitation> list_sources() const;
    std::vector<SourceCitation> retrieve_for_intent(const std::string& intent) const;
private:
    std::vector<SourceCitation> sources_;
};

class DocSenseEngine {
public:
    ReadinessSummary summarize(const std::vector<DocumentItem>& docs) const;
};

class AccessCoreEngine {
public:
    AccessibilityProfile sanitize(const AccessibilityProfile& input) const;
    std::vector<AacPhrase> aac_phrases() const;
};

class CivicPulseEngine {
public:
    std::string delivery_state(bool quiet_hours) const;
};

class HealthSafetyEngine {
public:
    AllergyCheckResult check_allergens(
        const std::string& ingredients_text,
        const std::vector<std::string>& declared_allergens) const;
};

class CivicSenseOrchestrator {
public:
    OrchestratorResponse process_query(
        const std::string& raw_input,
        Language preferred_language,
        const std::unordered_map<std::string, std::string>& confirmed_facts) const;

    const EvidenceLockEngine& evidence() const { return evidence_; }
    const DocSenseEngine& docsense() const { return docsense_; }
    const AccessCoreEngine& access() const { return access_; }
    const HealthSafetyEngine& health_safety() const { return health_safety_; }
    const Need2PathEngine& need2path() const { return need2path_; }

private:
    BhashaBridgeEngine bhasha_;
    Need2PathEngine need2path_;
    EvidenceLockEngine evidence_;
    DocSenseEngine docsense_;
    AccessCoreEngine access_;
    CivicPulseEngine pulse_;
    HealthSafetyEngine health_safety_;
};

std::string to_string(Language lang);
std::string to_string(Sector sector);

} // namespace civicsense
