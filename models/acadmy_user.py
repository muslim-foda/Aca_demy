from odoo import fields, models


class AcademyUser(models.Model):
    _name = "academy.user"

    _inherits = {
        "res.partner": "partner_id",
    }

    partner_id = fields.Many2one(
        "res.partner",
        required=True,
        ondelete="cascade",
    )

    bio = fields.Text()

    profile_completed = fields.Boolean(
        default=False,
    )