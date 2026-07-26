import secrets
from odoo import fields, models



class AcademyUser(models.Model):
    _name = "academy.user"
    _inherit = ["mail.thread", "mail.activity.mixin"]
    _inherits = {
        "res.partner": "partner_id",
    }

    partner_id = fields.Many2one(
        "res.partner",
        required=True,
        ondelete="cascade",
    )
    category_ids = fields.Many2many(
    "res.partner.category",
    string="Tags"
    )


    student_code = fields.Char(
        string="Student Code",
        readonly=True,
        copy=False,
        index=True,
    )
    _sql_constraints = [
        (
            "student_code_unique",
            "UNIQUE(student_code)",
            "Student code must be unique!",
        ),
    ]

    bio = fields.Text()

    profile_completed = fields.Boolean(
        default=False,
    )
    def _generate_student_code(self):
        """Generate a unique 8-digit student code."""
        while True:
            code = "".join(str(secrets.randbelow(10)) for _ in range(8))
            if not self.search([("student_code", "=", code)], limit=1):
                return code

    def create(self, vals):
      vals["student_code"] = self._generate_student_code()
      return super().create(vals)




