import secrets
from odoo import fields, models



class AcademyStudent(models.Model):
    _name = "academy.student"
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
    father_name = fields.Char(string="Father's Name")
    father_phone = fields.Char(string="Father's Phone")
    father_occupation = fields.Char(string="Father's Occupation")
    student_active = fields.Boolean(
    string="Portal Access",
    default=False,
    )
    mother_name = fields.Char(string="Mother's Name")
    mother_phone = fields.Char(string="Mother's Phone")
    mother_occupation = fields.Char(string="Mother's Occupation")
    birth_date = fields.Date(string="Date of Birth")
    gender = fields.Selection(
    [
        ("male", "Male"),
        ("female", "Female"),
    ],
    string="Gender",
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
        if not vals.get("student_code"):
          vals["student_code"] = self._generate_student_code()
          return super().create(vals)




