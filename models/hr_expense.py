from odoo import fields, models


class HrExpense(models.Model):
    _inherit = "hr.expense"

    tag_ids = fields.Many2many(
        comodel_name="hr.expense.sheet.tag",
        relation="hr_expense_hr_expense_sheet_tag_rel",
        column1="expense_id",
        column2="tag_id",
        string="Tags",
        tracking=True,
    )
