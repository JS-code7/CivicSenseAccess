#include <QGuiApplication>
#include <QQmlApplicationEngine>
#include <QQmlContext>
#include <QObject>
#include <QVariantList>
#include <QVariantMap>
#include <QStandardPaths>
#include <QDir>
#include <QSqlDatabase>
#include <QSqlQuery>
#include <QDebug>

#include "civicsense/engines.hpp"

class CivicSenseBridge : public QObject {
    Q_OBJECT
    Q_PROPERTY(QString aiStatus READ aiStatus NOTIFY stateChanged)
    Q_PROPERTY(QString language READ language WRITE setLanguage NOTIFY stateChanged)
    Q_PROPERTY(bool simpleView READ simpleView WRITE setSimpleView NOTIFY stateChanged)
    Q_PROPERTY(QString surfaceMode READ surfaceMode WRITE setSurfaceMode NOTIFY stateChanged)
    Q_PROPERTY(bool darkMode READ darkMode WRITE setDarkMode NOTIFY stateChanged)
    Q_PROPERTY(double fontScale READ fontScale WRITE setFontScale NOTIFY stateChanged)
    Q_PROPERTY(bool reducedMotion READ reducedMotion WRITE setReducedMotion NOTIFY stateChanged)

public:
    explicit CivicSenseBridge(QObject* parent = nullptr) : QObject(parent) {
        initLocalSqlite();
    }

    QString aiStatus() const { return "Demo Mode (Local C++ Orchestrator)"; }
    QString language() const { return language_; }
    bool simpleView() const { return simpleView_; }
    QString surfaceMode() const { return surfaceMode_; }
    bool darkMode() const { return darkMode_; }
    double fontScale() const { return fontScale_; }
    bool reducedMotion() const { return reducedMotion_; }

    void setLanguage(const QString& lang) { language_ = lang; emit stateChanged(); }
    void setSimpleView(bool v) { simpleView_ = v; emit stateChanged(); }
    void setSurfaceMode(const QString& m) { surfaceMode_ = m; emit stateChanged(); }
    void setDarkMode(bool v) { darkMode_ = v; emit stateChanged(); }
    void setFontScale(double s) { fontScale_ = std::clamp(s, 0.9, 1.6); emit stateChanged(); }
    void setReducedMotion(bool v) { reducedMotion_ = v; emit stateChanged(); }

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

private:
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
    QString language_{"en"};
    bool simpleView_{false};
    QString surfaceMode_{"adaptive_glass"};
    bool darkMode_{false};
    double fontScale_{1.0};
    bool reducedMotion_{false};
};

int main(int argc, char* argv[]) {
    QGuiApplication app(argc, argv);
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
