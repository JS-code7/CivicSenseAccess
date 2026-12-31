#include <QGuiApplication>
#include <QQmlApplicationEngine>
#include <QQmlContext>
#include <QObject>
#include <QVariantList>
#include <QVariantMap>
#include <QStandardPaths>
#include <QDir>
#include <QSettings>
#include <QSqlDatabase>
#include <QSqlQuery>
#include <QNetworkAccessManager>
#include <QNetworkRequest>
#include <QNetworkReply>
#include <QJsonDocument>
#include <QJsonObject>
#include <QJsonArray>
#include <QUrl>
#include <QDebug>
#include <algorithm>
#include <functional>

#include "civicsense/engines.hpp"

#ifndef CIVICSENSE_DEFAULT_API_URL
#define CIVICSENSE_DEFAULT_API_URL ""
#endif

class CivicSenseBridge : public QObject {
    Q_OBJECT
    Q_PROPERTY(QString aiStatus READ aiStatus NOTIFY stateChanged)
    Q_PROPERTY(QString language READ language WRITE setLanguage NOTIFY stateChanged)
    Q_PROPERTY(QString experienceTheme READ experienceTheme WRITE setExperienceTheme NOTIFY stateChanged)
    Q_PROPERTY(bool simpleView READ simpleView WRITE setSimpleView NOTIFY stateChanged)
    Q_PROPERTY(QString surfaceMode READ surfaceMode WRITE setSurfaceMode NOTIFY stateChanged)
    Q_PROPERTY(bool darkMode READ darkMode WRITE setDarkMode NOTIFY stateChanged)
    Q_PROPERTY(double fontScale READ fontScale WRITE setFontScale NOTIFY stateChanged)
    Q_PROPERTY(bool reducedMotion READ reducedMotion WRITE setReducedMotion NOTIFY stateChanged)

    // Backend & Auth state
    Q_PROPERTY(QString apiBaseUrl READ apiBaseUrl WRITE setApiBaseUrl NOTIFY backendChanged)
    Q_PROPERTY(bool backendOnline READ backendOnline NOTIFY backendChanged)
    Q_PROPERTY(QString backendStatusText READ backendStatusText NOTIFY backendChanged)
    Q_PROPERTY(bool authBusy READ authBusy NOTIFY authChanged)
    Q_PROPERTY(bool authenticated READ authenticated NOTIFY authChanged)
    Q_PROPERTY(bool guestMode READ guestMode NOTIFY authChanged)
    Q_PROPERTY(QString userDisplayName READ userDisplayName NOTIFY authChanged)
    Q_PROPERTY(QString userEmail READ userEmail NOTIFY authChanged)
    Q_PROPERTY(QString authMessage READ authMessage NOTIFY authChanged)

    // Synced domain data
    Q_PROPERTY(QVariantMap dashboardSummary READ dashboardSummary NOTIFY dataChanged)
    Q_PROPERTY(QVariantList journeys READ journeys NOTIFY dataChanged)
    Q_PROPERTY(QVariantList documents READ documents NOTIFY dataChanged)
    Q_PROPERTY(QVariantList reminders READ reminders NOTIFY dataChanged)
    Q_PROPERTY(QVariantList notifications READ notifications NOTIFY dataChanged)
    Q_PROPERTY(int unreadCount READ unreadCount NOTIFY dataChanged)
    Q_PROPERTY(QVariantMap lastRemoteAi READ lastRemoteAi NOTIFY dataChanged)

public:
    explicit CivicSenseBridge(QObject* parent = nullptr)
        : QObject(parent), net_(new QNetworkAccessManager(this)) {
        initLocalSqlite();
        QSettings settings;
        const QString savedUrl = settings.value("network/apiBaseUrl").toString().trimmed();
        const QString envUrl = qEnvironmentVariable("CIVICSENSE_API_URL").trimmed();
        const QString defaultUrl = QStringLiteral(CIVICSENSE_DEFAULT_API_URL).trimmed();
        if (!savedUrl.isEmpty()) {
            apiBaseUrl_ = normalizeUrl(savedUrl);
        } else if (!envUrl.isEmpty()) {
            apiBaseUrl_ = normalizeUrl(envUrl);
        } else if (!defaultUrl.isEmpty()) {
            apiBaseUrl_ = normalizeUrl(defaultUrl);
        }
        // Load persisted opaque refresh token (never stores plaintext password).
        refreshToken_ = settings.value("auth/refreshToken").toString();
        experienceTheme_ = settings.value("prefs/experienceTheme", "everyday_life").toString();
        language_ = settings.value("prefs/language", "en").toString();
        darkMode_ = settings.value("prefs/darkMode", false).toBool();
        surfaceMode_ = settings.value("prefs/surfaceMode", "adaptive_glass").toString();
        fontScale_ = std::clamp(settings.value("prefs/fontScale", 1.0).toDouble(), 0.9, 1.6);
        reducedMotion_ = settings.value("prefs/reducedMotion", false).toBool();
    }

    QString aiStatus() const {
        return backendOnline_ ? backendAiStatus_ : QStringLiteral("Offline Demo (Local C++ Orchestrator)");
    }
    QString language() const { return language_; }
    QString experienceTheme() const { return experienceTheme_; }
    bool simpleView() const { return simpleView_; }
    QString surfaceMode() const { return surfaceMode_; }
    bool darkMode() const { return darkMode_; }
    double fontScale() const { return fontScale_; }
    bool reducedMotion() const { return reducedMotion_; }

    QString apiBaseUrl() const { return apiBaseUrl_; }
    bool backendOnline() const { return backendOnline_; }
    QString backendStatusText() const { return backendStatusText_; }
    bool authBusy() const { return authBusy_; }
    bool authenticated() const { return authenticated_; }
    bool guestMode() const { return guestMode_; }
    QString userDisplayName() const { return userDisplayName_; }
    QString userEmail() const { return userEmail_; }
    QString authMessage() const { return authMessage_; }

    QVariantMap dashboardSummary() const { return dashboardSummary_; }
    QVariantList journeys() const { return journeys_; }
    QVariantList documents() const { return documents_; }
    QVariantList reminders() const { return reminders_; }
    QVariantList notifications() const { return notifications_; }
    int unreadCount() const { return unreadCount_; }
    QVariantMap lastRemoteAi() const { return lastRemoteAi_; }

    void setApiBaseUrl(const QString& url) {
        const QString clean = normalizeUrl(url);
        if (apiBaseUrl_ == clean) return;
        apiBaseUrl_ = clean;
        QSettings settings;
        settings.setValue("network/apiBaseUrl", apiBaseUrl_);
        backendOnline_ = false;
        backendStatusText_ = apiBaseUrl_.isEmpty() ? "No backend URL configured" : ("Endpoint set: " + apiBaseUrl_);
        emit backendChanged();
        emit stateChanged();
    }

    void setLanguage(const QString& lang) {
        if (language_ == lang) return;
        language_ = lang;
        QSettings().setValue("prefs/language", language_);
        emit stateChanged();
        pushPreferencesPatch({{"language", language_}});
    }

    void setExperienceTheme(const QString& themeId) {
        if (experienceTheme_ == themeId) return;
        experienceTheme_ = themeId;
        QSettings().setValue("prefs/experienceTheme", experienceTheme_);
        emit stateChanged();
        pushPreferencesPatch({{"experience_theme", experienceTheme_}});
    }

    void setSimpleView(bool v) {
        if (simpleView_ == v) return;
        simpleView_ = v;
        emit stateChanged();
        pushPreferencesPatch({{"simple_language", simpleView_}});
    }

    void setSurfaceMode(const QString& m) {
        if (surfaceMode_ == m) return;
        surfaceMode_ = m;
        QSettings().setValue("prefs/surfaceMode", surfaceMode_);
        emit stateChanged();
        pushPreferencesPatch({{"surface_mode", surfaceMode_}});
    }

    void setDarkMode(bool v) {
        if (darkMode_ == v) return;
        darkMode_ = v;
        QSettings().setValue("prefs/darkMode", darkMode_);
        emit stateChanged();
        pushPreferencesPatch({{"appearance", darkMode_ ? "dark" : "light"}});
    }

    void setFontScale(double s) {
        const double clamped = std::clamp(s, 0.9, 1.6);
        if (qFuzzyCompare(fontScale_, clamped)) return;
        fontScale_ = clamped;
        QSettings().setValue("prefs/fontScale", fontScale_);
        emit stateChanged();
        pushPreferencesPatch({{"font_scale", fontScale_}});
    }

    void setReducedMotion(bool v) {
        if (reducedMotion_ == v) return;
        reducedMotion_ = v;
        QSettings().setValue("prefs/reducedMotion", reducedMotion_);
        emit stateChanged();
        pushPreferencesPatch({{"reduced_motion", reducedMotion_}});
    }

    // --- Real Startup & Backend Health ---
    Q_INVOKABLE void checkBackendHealthAsync() {
        if (apiBaseUrl_.isEmpty()) {
            backendOnline_ = false;
            backendStatusText_ = "Offline mode — configure HTTPS backend URL to sign in.";
            emit backendChanged();
            emit stateChanged();
            emit startupCheckCompleted(false);
            return;
        }
        sendJson("GET", "/api/v1/status", {}, false, [this](int code, const QJsonObject& obj, const QString& err) {
            if (code >= 200 && code < 300) {
                backendOnline_ = true;
                backendAiStatus_ = obj.value("ai_status").toString("Demo Mode");
                const QString dialect = obj.value("db_dialect").toString("db").toUpper();
                backendStatusText_ = QString("Connected (%1 • %2)").arg(dialect, backendAiStatus_);
                emit backendChanged();
                emit stateChanged();
                if (!refreshToken_.isEmpty()) {
                    restoreSessionAsync();
                } else {
                    emit startupCheckCompleted(true);
                }
            } else {
                backendOnline_ = false;
                backendStatusText_ = err.isEmpty() ? QString("Backend HTTP %1").arg(code) : err;
                emit backendChanged();
                emit stateChanged();
                emit startupCheckCompleted(false);
            }
        });
    }

    // --- Real FastAPI Authentication ---
    Q_INVOKABLE void loginAsync(const QString& email, const QString& password, bool rememberMe) {
        if (!requireBackendConfigured()) return;
        setAuthState(true, "Signing in to backend…");
        QJsonObject body{{"email", email.trimmed().toLower()}, {"password", password}, {"remember_device", rememberMe}};
        sendJson("POST", "/api/v1/auth/login", body, false, [this, rememberMe](int code, const QJsonObject& obj, const QString& err) {
            authBusy_ = false;
            if (code >= 200 && code < 300) {
                applyAuthSession(obj, rememberMe);
                authMessage_ = "Signed in successfully.";
                emit authChanged();
                syncAllAsync();
                emit authSucceeded();
            } else {
                authMessage_ = extractError(obj, err, "Invalid email or password.");
                emit authChanged();
                emit authFailed(authMessage_);
            }
        });
    }

    Q_INVOKABLE void registerAsync(const QString& displayName, const QString& email, const QString& password, bool rememberMe) {
        if (!requireBackendConfigured()) return;
        setAuthState(true, "Creating account…");
        QJsonObject body{
            {"display_name", displayName.trimmed()},
            {"email", email.trimmed().toLower()},
            {"password", password}
        };
        sendJson("POST", "/api/v1/auth/register", body, false, [this, email, password, rememberMe](int code, const QJsonObject& obj, const QString& err) {
            if (code >= 200 && code < 300) {
                authMessage_ = obj.value("message").toString("Account created. Signing in…");
                emit authChanged();
                loginAsync(email, password, rememberMe);
            } else {
                authBusy_ = false;
                authMessage_ = extractError(obj, err, "Could not create account.");
                emit authChanged();
                emit authFailed(authMessage_);
            }
        });
    }

    Q_INVOKABLE void restoreSessionAsync() {
        if (apiBaseUrl_.isEmpty() || refreshToken_.isEmpty()) {
            emit startupCheckCompleted(backendOnline_);
            return;
        }
        setAuthState(true, "Restoring saved session…");
        QJsonObject body{{"refresh_token", refreshToken_}};
        sendJson("POST", "/api/v1/auth/refresh", body, false, [this](int code, const QJsonObject& obj, const QString&) {
            authBusy_ = false;
            if (code >= 200 && code < 300) {
                applyAuthSession(obj, true);
                authMessage_ = "Session restored.";
                emit authChanged();
                syncAllAsync();
                emit authSucceeded();
                emit startupCheckCompleted(true);
            } else {
                clearSession();
                authMessage_ = "Saved session expired. Please sign in.";
                emit authChanged();
                emit startupCheckCompleted(backendOnline_);
            }
        });
    }

    Q_INVOKABLE void requestPasswordResetAsync(const QString& email) {
        if (!requireBackendConfigured()) return;
        setAuthState(true, "Checking password reset availability…");
        sendJson("POST", "/api/v1/auth/password-reset/request", {{"email", email.trimmed().toLower()}}, false,
                 [this](int code, const QJsonObject& obj, const QString& err) {
            authBusy_ = false;
            authMessage_ = (code >= 200 && code < 300)
                ? obj.value("message").toString("Request processed.")
                : extractError(obj, err, "Password reset unavailable.");
            emit authChanged();
        });
    }

    Q_INVOKABLE void enterGuestMode() {
        clearSession();
        guestMode_ = true;
        userDisplayName_ = "Guest";
        userEmail_ = "";
        authMessage_ = "Guest preview active (restricted local/demo scope).";
        emit authChanged();
        if (backendOnline_) {
            syncAllAsync();
        }
    }

    Q_INVOKABLE void logoutAsync() {
        const QString tok = refreshToken_;
        clearSession();
        guestMode_ = false;
        authMessage_ = "Signed out.";
        emit authChanged();
        if (!apiBaseUrl_.isEmpty() && !tok.isEmpty()) {
            sendJson("POST", "/api/v1/auth/logout", {{"refresh_token", tok}}, false,
                     [](int, const QJsonObject&, const QString&) {});
        }
    }

    // --- Real Backend Sync ---
    Q_INVOKABLE void syncAllAsync() {
        if (apiBaseUrl_.isEmpty()) return;
        sendJson("GET", "/api/v1/preferences", {}, true, [this](int code, const QJsonObject& obj, const QString&) {
            if (code == 200) {
                experienceTheme_ = obj.value("experience_theme").toString(experienceTheme_);
                language_ = obj.value("language").toString(language_);
                darkMode_ = obj.value("appearance").toString("light") == "dark";
                surfaceMode_ = obj.value("surface_mode").toString(surfaceMode_);
                fontScale_ = std::clamp(obj.value("font_scale").toDouble(fontScale_), 0.9, 1.6);
                reducedMotion_ = obj.value("reduced_motion").toBool(reducedMotion_);
                simpleView_ = obj.value("simple_language").toBool(simpleView_);
                emit stateChanged();
            }
        });
        sendJson("GET", "/api/v1/dashboard/summary", {}, true, [this](int code, const QJsonObject& obj, const QString&) {
            if (code == 200) {
                dashboardSummary_ = obj.toVariantMap();
                emit dataChanged();
            }
        });
        sendJson("GET", "/api/v1/journeys", {}, true, [this](int code, const QJsonObject& obj, const QString&) {
            if (code == 200) { journeys_ = obj.value("items").toArray().toVariantList(); emit dataChanged(); }
        });
        sendJson("GET", "/api/v1/documents", {}, true, [this](int code, const QJsonObject& obj, const QString&) {
            if (code == 200) { documents_ = obj.value("items").toArray().toVariantList(); emit dataChanged(); }
        });
        sendJson("GET", "/api/v1/reminders", {}, true, [this](int code, const QJsonObject& obj, const QString&) {
            if (code == 200) { reminders_ = obj.value("items").toArray().toVariantList(); emit dataChanged(); }
        });
        sendJson("GET", "/api/v1/notifications", {}, true, [this](int code, const QJsonObject& obj, const QString&) {
            if (code == 200) {
                notifications_ = obj.value("items").toArray().toVariantList();
                unreadCount_ = obj.value("unread_count").toInt(0);
                emit dataChanged();
            }
        });
    }

    Q_INVOKABLE void askAssistantRemoteAsync(const QString& text) {
        if (text.trimmed().isEmpty()) return;
        if (!backendOnline_ || apiBaseUrl_.isEmpty()) {
            lastRemoteAi_ = askAssistant(text);
            lastRemoteAi_["offlineFallback"] = true;
            emit dataChanged();
            emit aiResponseReady(lastRemoteAi_);
            return;
        }
        QJsonObject body{{"message", text.trimmed()}, {"language", language_}, {"experience_theme", experienceTheme_}};
        sendJson("POST", "/api/v1/communication/send", body, true, [this, text](int code, const QJsonObject& obj, const QString& err) {
            if (code >= 200 && code < 300) {
                const QJsonObject r = obj.value("response").toObject();
                QVariantMap out;
                out["summary"] = r.value("summary").toString();
                out["explanation"] = r.value("explanation").toString();
                out["safetyNote"] = r.value("safety_note").toString();
                out["providerName"] = r.value("provider_name").toString();
                out["status"] = r.value("status").toString();
                const QJsonArray cits = r.value("citations").toArray();
                if (!cits.isEmpty()) {
                    const QJsonObject c0 = cits.first().toObject();
                    out["sourceId"] = c0.value("source_id").toString();
                    out["sourceTitle"] = c0.value("title").toString();
                    out["sourceExcerpt"] = c0.value("excerpt").toString();
                } else {
                    out["sourceId"] = ""; out["sourceTitle"] = ""; out["sourceExcerpt"] = "";
                }
                out["offlineFallback"] = false;
                lastRemoteAi_ = out;
            } else {
                lastRemoteAi_ = askAssistant(text);
                lastRemoteAi_["offlineFallback"] = true;
                lastRemoteAi_["networkError"] = extractError(obj, err, "Backend unreachable; showing offline demo guidance.");
            }
            emit dataChanged();
            emit aiResponseReady(lastRemoteAi_);
        });
    }

    Q_INVOKABLE void createJourneyAsync(const QString& sector, const QString& serviceCode, const QString& title) {
        if (!requireBackendForMutation()) return;
        sendJson("POST", "/api/v1/journeys", {{"sector", sector}, {"service_code", serviceCode}, {"title", title}}, true,
                 [this](int code, const QJsonObject&, const QString& err) {
            if (code >= 200 && code < 300) { syncAllAsync(); emit actionFeedback("Journey saved to server.", false); }
            else { emit actionFeedback(err.isEmpty() ? "Could not save journey." : err, true); }
        });
    }

    Q_INVOKABLE void saveJourneyStepAsync(const QString& journeyId, int stepIndex, const QString& answerText, const QString& status = "completed") {
        if (!requireBackendForMutation()) return;
        sendJson("POST", "/api/v1/journeys/" + journeyId + "/steps",
                 {{"step_index", stepIndex}, {"answer_text", answerText}, {"status", status}}, true,
                 [this](int code, const QJsonObject&, const QString& err) {
            if (code >= 200 && code < 300) { syncAllAsync(); emit actionFeedback("Step saved.", false); }
            else { emit actionFeedback(err.isEmpty() ? "Could not save step." : err, true); }
        });
    }

    Q_INVOKABLE void completeJourneyAsync(const QString& journeyId) {
        if (!requireBackendForMutation()) return;
        sendJson("POST", "/api/v1/journeys/" + journeyId + "/complete", {}, true,
                 [this](int code, const QJsonObject&, const QString& err) {
            if (code >= 200 && code < 300) { syncAllAsync(); emit actionFeedback("Journey marked complete.", false); }
            else { emit actionFeedback(err.isEmpty() ? "Could not complete journey." : err, true); }
        });
    }

    Q_INVOKABLE void createDocumentAsync(const QString& title, const QString& status) {
        if (!requireBackendForMutation()) return;
        sendJson("POST", "/api/v1/documents", {{"title", title}, {"status", status}, {"category", "General"}, {"required", true}}, true,
                 [this](int code, const QJsonObject&, const QString& err) {
            if (code >= 200 && code < 300) { syncAllAsync(); emit actionFeedback("Document saved.", false); }
            else { emit actionFeedback(err.isEmpty() ? "Could not save document." : err, true); }
        });
    }

    Q_INVOKABLE void createReminderAsync(const QString& title, const QString& dueAt) {
        if (!requireBackendForMutation()) return;
        sendJson("POST", "/api/v1/reminders", {{"title", title}, {"due_at", dueAt}}, true,
                 [this](int code, const QJsonObject&, const QString& err) {
            if (code >= 200 && code < 300) { syncAllAsync(); emit actionFeedback("Reminder saved.", false); }
            else { emit actionFeedback(err.isEmpty() ? "Could not save reminder." : err, true); }
        });
    }

    Q_INVOKABLE void completeReminderAsync(const QString& remId) {
        if (!requireBackendForMutation()) return;
        sendJson("POST", "/api/v1/reminders/" + remId + "/complete", {}, true,
                 [this](int code, const QJsonObject&, const QString& err) {
            if (code >= 200 && code < 300) { syncAllAsync(); emit actionFeedback("Reminder completed.", false); }
            else { emit actionFeedback(err.isEmpty() ? "Failed to complete reminder." : err, true); }
        });
    }

    Q_INVOKABLE void markAllNotificationsReadAsync() {
        if (!requireBackendForMutation()) return;
        sendJson("POST", "/api/v1/notifications/read-all", {}, true,
                 [this](int code, const QJsonObject&, const QString& err) {
            if (code >= 200 && code < 300) { syncAllAsync(); emit actionFeedback("All notifications marked read.", false); }
            else { emit actionFeedback(err.isEmpty() ? "Failed to update notifications." : err, true); }
        });
    }

    // --- Local Offline C++20 Orchestrator (always available) ---
    Q_INVOKABLE QVariantMap askAssistant(const QString& text) {
        civicsense::Language lang = civicsense::Language::En;
        if (language_ == "hi") lang = civicsense::Language::Hi;
        else if (language_ == "gu") lang = civicsense::Language::Gu;

        const auto res = orch_.process_query(text.toStdString(), lang, {});
        QVariantMap out;
        out["language"] = QString::fromStdString(civicsense::to_string(res.detected_language));
        out["sector"] = QString::fromStdString(civicsense::to_string(res.plan.sector));
        out["intent"] = QString::fromStdString(res.plan.intent);
        out["summary"] = QString::fromStdString(res.summary);
        out["nextQuestion"] = QString::fromStdString(res.plan.next_question);
        out["nextAction"] = QString::fromStdString(res.plan.next_permitted_action);
        out["safetyNote"] = QString::fromStdString(res.safety_note);
        out["sourceId"] = res.citations.empty() ? QString() : QString::fromStdString(res.citations.front().source_id);
        out["sourceTitle"] = res.citations.empty() ? QString() : QString::fromStdString(res.citations.front().title);
        out["sourceExcerpt"] = res.citations.empty() ? QString() : QString::fromStdString(res.citations.front().excerpt);
        out["providerName"] = QStringLiteral("Offline C++ DemoProvider");
        out["status"] = QStringLiteral("Demo Mode");
        return out;
    }

    Q_INVOKABLE QVariantMap checkAllergy(const QString& ingredients, const QString& allergensCsv) {
        std::vector<std::string> list;
        for (const auto& part : allergensCsv.split(',', Qt::SkipEmptyParts)) {
            list.push_back(part.trimmed().toStdString());
        }
        const auto res = orch_.health_safety().check_allergens(ingredients.toStdString(), list);
        QVariantMap out;
        out["verdict"] = QString::fromStdString(res.verdict);
        out["disclaimer"] = QString::fromStdString(res.disclaimer);
        return out;
    }

    Q_INVOKABLE QVariantList aacPhrases() const {
        QVariantList items;
        for (const auto& p : orch_.access().aac_phrases()) {
            QVariantMap m;
            m["id"] = QString::fromStdString(p.id);
            m["en"] = QString::fromStdString(p.en);
            m["hi"] = QString::fromStdString(p.hi);
            m["gu"] = QString::fromStdString(p.gu);
            items.append(m);
        }
        return items;
    }

signals:
    void stateChanged();
    void backendChanged();
    void authChanged();
    void dataChanged();
    void startupCheckCompleted(bool online);
    void authSucceeded();
    void authFailed(const QString& message);
    void aiResponseReady(const QVariantMap& response);
    void actionFeedback(const QString& message, bool isError);

private:
    using JsonCb = std::function<void(int, const QJsonObject&, const QString&)>;

    static QString normalizeUrl(const QString& raw) {
        QString u = raw.trimmed();
        while (u.endsWith('/')) u.chop(1);
        return u;
    }

    bool requireBackendConfigured() {
        if (apiBaseUrl_.isEmpty()) {
            authMessage_ = "No backend URL configured. Enter your HTTPS CivicSense server URL below or continue in Guest Preview.";
            emit authChanged();
            emit authFailed(authMessage_);
            return false;
        }
        return true;
    }

    bool requireBackendForMutation() {
        if (apiBaseUrl_.isEmpty() || !backendOnline_) {
            emit actionFeedback("Offline: connect to your HTTPS backend to save changes.", true);
            return false;
        }
        return true;
    }

    void setAuthState(bool busy, const QString& msg) {
        authBusy_ = busy;
        authMessage_ = msg;
        emit authChanged();
    }

    void applyAuthSession(const QJsonObject& obj, bool persistRefresh) {
        const QJsonObject user = obj.value("user").toObject();
        const QJsonObject sess = obj.value("session").toObject();
        accessToken_ = sess.value("access_token").toString();
        refreshToken_ = sess.value("refresh_token").toString();
        userDisplayName_ = user.value("display_name").toString("Citizen");
        userEmail_ = user.value("email").toString();
        authenticated_ = !accessToken_.isEmpty();
        guestMode_ = false;
        QSettings settings;
        if (persistRefresh && !refreshToken_.isEmpty()) {
            settings.setValue("auth/refreshToken", refreshToken_);
        } else {
            settings.remove("auth/refreshToken");
        }
    }

    void clearSession() {
        accessToken_.clear();
        refreshToken_.clear();
        userDisplayName_.clear();
        userEmail_.clear();
        authenticated_ = false;
        QSettings().remove("auth/refreshToken");
    }

    void pushPreferencesPatch(const QJsonObject& patch) {
        if (apiBaseUrl_.isEmpty() || !backendOnline_ || (!authenticated_ && !guestMode_)) return;
        sendJson("PUT", "/api/v1/preferences", patch, true, [](int, const QJsonObject&, const QString&) {});
    }

    static QString extractError(const QJsonObject& obj, const QString& fallback, const QString& def) {
        const QString detail = obj.value("detail").toString();
        if (!detail.isEmpty()) return detail;
        if (!fallback.isEmpty()) return fallback;
        return def;
    }

    void sendJson(const QString& method, const QString& path, const QJsonObject& body, bool attachAuth, JsonCb cb) {
        const QUrl url(apiBaseUrl_ + path);
        if (!url.isValid() || (url.scheme() != "https" && url.scheme() != "http")) {
            cb(0, {}, "Invalid backend URL.");
            return;
        }
        QNetworkRequest req(url);
        req.setHeader(QNetworkRequest::ContentTypeHeader, "application/json");
        req.setTransferTimeout(15000);
        if (attachAuth && !accessToken_.isEmpty()) {
            req.setRawHeader("Authorization", "Bearer " + accessToken_.toUtf8());
        }
        QNetworkReply* reply = nullptr;
        const QByteArray payload = QJsonDocument(body).toJson(QJsonDocument::Compact);
        if (method == "GET") reply = net_->get(req);
        else if (method == "POST") reply = net_->post(req, payload);
        else if (method == "PUT") reply = net_->put(req, payload);
        else if (method == "DELETE") reply = net_->deleteResource(req);
        else reply = net_->sendCustomRequest(req, method.toUtf8(), payload);

        connect(reply, &QNetworkReply::finished, this, [reply, cb]() {
            const int statusCode = reply->attribute(QNetworkRequest::HttpStatusCodeAttribute).toInt();
            const QByteArray raw = reply->readAll();
            const QString netErr = reply->error() != QNetworkReply::NoError ? reply->errorString() : QString();
            reply->deleteLater();
            QJsonObject obj;
            const auto doc = QJsonDocument::fromJson(raw);
            if (doc.isObject()) obj = doc.object();
            cb(statusCode, obj, netErr);
        });
    }

    void initLocalSqlite() {
        const QString dataDir = QStandardPaths::writableLocation(QStandardPaths::AppDataLocation);
        QDir().mkpath(dataDir);
        QSqlDatabase db = QSqlDatabase::addDatabase("QSQLITE");
        db.setDatabaseName(dataDir + "/civicsense_mobile.db");
        if (db.open()) {
            QSqlQuery q(db);
            q.exec("CREATE TABLE IF NOT EXISTS local_records (id TEXT PRIMARY KEY, domain TEXT, payload TEXT)");
        } else {
            qWarning() << "Could not open local SQLite database; continuing in memory-only mode.";
        }
    }

    civicsense::CivicSenseOrchestrator orch_;
    QNetworkAccessManager* net_;
    QString apiBaseUrl_;
    QString accessToken_;
    QString refreshToken_;
    QString userDisplayName_;
    QString userEmail_;
    QString authMessage_{"Sign in to access your CivicSense account."};
    QString backendStatusText_{"Checking backend…"};
    QString backendAiStatus_{"Demo Mode"};
    bool backendOnline_{false};
    bool authBusy_{false};
    bool authenticated_{false};
    bool guestMode_{false};

    QString language_{"en"};
    QString experienceTheme_{"everyday_life"};
    bool simpleView_{false};
    QString surfaceMode_{"adaptive_glass"};
    bool darkMode_{false};
    double fontScale_{1.0};
    bool reducedMotion_{false};

    QVariantMap dashboardSummary_;
    QVariantList journeys_;
    QVariantList documents_;
    QVariantList reminders_;
    QVariantList notifications_;
    int unreadCount_{0};
    QVariantMap lastRemoteAi_;
};

int main(int argc, char* argv[]) {
    QGuiApplication app(argc, argv);
    app.setOrganizationName("CivicSense");
    app.setOrganizationDomain("civicsense.app");
    app.setApplicationName("CivicSense Access");
    app.setApplicationVersion("2.0.0");

    CivicSenseBridge bridge;
    QQmlApplicationEngine engine;
    engine.rootContext()->setContextProperty("civicBridge", &bridge);
    engine.loadFromModule("CivicSense", "Main");

    if (engine.rootObjects().isEmpty()) {
        return -1;
    }
    return app.exec();
}

#include "main.moc"
