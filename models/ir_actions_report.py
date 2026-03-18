import io

from odoo import _, models
from odoo.addons.hr_expense.models.ir_actions_report import IrActionsReport as HrExpenseIrActionsReport
from odoo.tools import pdf
from odoo.tools.pdf import OdooPdfFileReader, OdooPdfFileWriter, PdfReadError, DependencyError


class IrActionsReport(models.Model):
    _inherit = "ir.actions.report"

    def _render_qweb_pdf_prepare_streams(self, report_ref, data, res_ids=None):
        report = self._get_report(report_ref)
        if not res_ids or report.report_name != "hr_expense.report_expense_sheet":
            return super()._render_qweb_pdf_prepare_streams(report_ref, data, res_ids=res_ids)

        # Build the report from scratch to place explicit separators:
        # report body -> separator -> line attachments -> separator -> sheet-only attachments.
        res = super(HrExpenseIrActionsReport, self)._render_qweb_pdf_prepare_streams(
            report_ref, data, res_ids=res_ids
        )
        expense_sheets = self.env["hr.expense.sheet"].browse(res_ids)

        for expense_sheet in expense_sheets:
            report_stream = res.get(expense_sheet.id, {}).get("stream")
            if not report_stream:
                continue

            output_pdf = OdooPdfFileWriter()
            report_reader = OdooPdfFileReader(report_stream, strict=False)
            output_pdf.appendPagesFromReader(report_reader)
            stream_list = [report_stream]

            line_attachments = self.env["ir.attachment"].search([
                ("res_model", "=", "hr.expense"),
                ("res_id", "in", expense_sheet.expense_line_ids.ids),
            ])
            line_checksums = set(line_attachments.mapped("checksum"))
            extra_sheet_attachments = expense_sheet.attachment_ids.filtered(
                lambda att: att.checksum not in line_checksums
            )

            has_any_attachment = bool(line_attachments or extra_sheet_attachments)
            if has_any_attachment:
                start_separator_streams = self._render_qweb_pdf_prepare_streams(
                    "hr_expense_sheet_tags.report_expense_sheet_attachments_separator",
                    dict(data or {}),
                    res_ids=[expense_sheet.id],
                )
                start_separator_stream = start_separator_streams[expense_sheet.id]["stream"]
                start_separator_reader = OdooPdfFileReader(start_separator_stream, strict=False)
                output_pdf.appendPagesFromReader(start_separator_reader)
                stream_list.append(start_separator_stream)

            for attachment in line_attachments:
                attachment_stream = self._prepare_attachment_stream(attachment, expense_sheet, data, res_ids)
                if not attachment_stream:
                    continue
                attachment_reader = OdooPdfFileReader(attachment_stream, strict=False)
                try:
                    output_pdf.appendPagesFromReader(attachment_reader)
                except (PdfReadError, DependencyError) as error:
                    expense_sheet._message_log(body=_(
                        "The report attachment (%s) has not been added due to: '%s'",
                        attachment.name,
                        error,
                    ))
                    attachment_stream.close()
                    continue
                stream_list.append(attachment_stream)

            if extra_sheet_attachments:
                report_separator_streams = self._render_qweb_pdf_prepare_streams(
                    "hr_expense_sheet_tags.report_expense_sheet_report_attachments_separator",
                    dict(data or {}),
                    res_ids=[expense_sheet.id],
                )
                report_separator_stream = report_separator_streams[expense_sheet.id]["stream"]
                report_separator_reader = OdooPdfFileReader(report_separator_stream, strict=False)
                output_pdf.appendPagesFromReader(report_separator_reader)
                stream_list.append(report_separator_stream)

            for attachment in extra_sheet_attachments:
                attachment_stream = self._prepare_attachment_stream(attachment, expense_sheet, data, res_ids)
                if not attachment_stream:
                    continue
                attachment_reader = OdooPdfFileReader(attachment_stream, strict=False)
                try:
                    output_pdf.appendPagesFromReader(attachment_reader)
                except (PdfReadError, DependencyError) as error:
                    expense_sheet._message_log(body=_(
                        "The report attachment (%s) has not been added due to: '%s'",
                        attachment.name,
                        error,
                    ))
                    attachment_stream.close()
                    continue
                stream_list.append(attachment_stream)

            new_pdf_stream = io.BytesIO()
            output_pdf.write(new_pdf_stream)
            res[expense_sheet.id]["stream"] = new_pdf_stream

            for stream in stream_list:
                stream.close()
        return res

    def _prepare_attachment_stream(self, attachment, expense_sheet, data, res_ids):
        if attachment.mimetype == "application/pdf":
            return pdf.to_pdf_stream(attachment)

        render_data = dict(data or {})
        render_data["attachment"] = attachment
        attachment_streams = self._render_qweb_pdf_prepare_streams(
            "hr_expense.report_expense_sheet_img",
            render_data,
            res_ids=res_ids,
        )
        attachment_stream = attachment_streams[expense_sheet.id]["stream"]
        attachment_reader = OdooPdfFileReader(attachment_stream, strict=False)
        try:
            # Validate stream is readable before appending it to the final report.
            attachment_reader.getNumPages()
        except (PdfReadError, DependencyError) as error:
            expense_sheet._message_log(body=_(
                "The report attachment (%s) has not been added due to: '%s'",
                attachment.name,
                error,
            ))
            attachment_stream.close()
            return None
        return attachment_stream
