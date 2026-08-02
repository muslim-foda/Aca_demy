

from odoo import fields, models


class AcademyEnrollment(models.Model):

    _name="academy.enrollment"


    state = fields.Selection(
    selection=[
        ("draft", "Draft"),
        ("progress", "In Progress"),
        ("complete", "Complete"),
        ("cancel", "Cancelled"),
        ("terminate", "Terminated"),
    ],
    string="Status",
    default="draft",
    required=True,
    copy=False,
    tracking=True,
    help="Enrollment status.",
    )

    def confirm_enrollment(self):
        self.write({"state": "progress"})

    def complete_enrollment(self):
        self.write({"state": "complete"})

    def cancel_enrollment(self):
        self.write({"state": "cancel"})

    def terminate_enrollment(self):
        self.write({"state": "terminate"})

    def reset_enrollment(self):
        self.write({"state": "draft"})

    def promote_enrollment(self):
        
        return {
            "type": "ir.actions.act_window",
            "res_model": "enrollment.promote.wizard",
            "view_mode": "form",
            "target": "new",
            "context": self.env.context,
        }