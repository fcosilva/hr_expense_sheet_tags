{
    "name": "HR Expense Sheet Tags",
    "version": "17.0.1.0.0",
    "summary": "Add tags to expenses and expense reports for classification",
    "author": "OpenLab",
    "license": "LGPL-3",
    "depends": [
        "hr_expense",
    ],
    "data": [
        "security/hr_expense_sheet_tag_security.xml",
        "security/ir.model.access.csv",
        "views/hr_expense_views.xml",
        "views/hr_expense_sheet_tag_views.xml",
        "views/hr_expense_sheet_views.xml",
        "views/hr_expense_report_templates.xml",
    ],
    "installable": True,
    "application": False,
}
