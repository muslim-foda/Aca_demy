

from odoo import fields, models


class AcademyEnrollment(models.Model):

    _name="academy.enrollment"


    state = fields.Selection(
        [
            ("draft", "Draft"),
            ("progress", "In Progress"),
            ("complete", "Completed"),
        ],
        default="draft",
    )

    def confirm_enrollment(self):
        self.state = "confirmed"