from app.report_storage import (
    save_report,
    get_reports
)

report = {
    "department": "Cardiology",
    "disease": "Angina",
    "risk": 63
}

save_report(
    "P001",
    report
)

print(
    get_reports(
        "P001"
    )
)
