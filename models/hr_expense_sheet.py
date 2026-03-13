from odoo import fields, models


class HrExpenseSheet(models.Model):
    _inherit = "hr.expense.sheet"

    tag_ids = fields.Many2many(
        comodel_name="hr.expense.sheet.tag",
        relation="hr_expense_sheet_hr_expense_sheet_tag_rel",
        column1="sheet_id",
        column2="tag_id",
        string="Tags",
        tracking=True,
    )
