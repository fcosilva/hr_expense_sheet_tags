from odoo import fields, models


class HrExpenseSheetTag(models.Model):
    _name = "hr.expense.sheet.tag"
    _description = "Expense Report Tag"
    _order = "name"

    name = fields.Char(required=True, translate=True)
    color = fields.Integer(string="Color")
    active = fields.Boolean(default=True)
    company_id = fields.Many2one(
        comodel_name="res.company",
        string="Company",
        required=True,
        default=lambda self: self.env.company,
    )
    sheet_ids = fields.Many2many(
        comodel_name="hr.expense.sheet",
        relation="hr_expense_sheet_hr_expense_sheet_tag_rel",
        column1="tag_id",
        column2="sheet_id",
        string="Expense Reports",
    )
    expense_ids = fields.Many2many(
        comodel_name="hr.expense",
        relation="hr_expense_hr_expense_sheet_tag_rel",
        column1="tag_id",
        column2="expense_id",
        string="Expenses",
    )

    _sql_constraints = [
        (
            "name_company_uniq",
            "unique(name, company_id)",
            "The tag name must be unique per company.",
        )
    ]
