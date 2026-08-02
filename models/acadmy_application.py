from odoo import fields, models


class AcademyApplication(models.Model):

    _name = "academy.application"
    _inherit = ["mail.thread", "mail.activity.mixin"]


    student_id = fields.Many2one(
    "academy.student"
    )
    father_name = fields.Char(string="Father's Name")
    father_phone = fields.Char(string="Father's Phone")
    father_occupation = fields.Char(string="Father's Occupation")
    mother_name = fields.Char(string="Mother's Name")
    mother_phone = fields.Char(string="Mother's Phone")
    mother_occupation = fields.Char(string="Mother's Occupation")
    birth_date = fields.Date(string="Date of Birth")
    gender = fields.Selection(
    [
        ("male", "Male"),
        ("female", "Female"),
    ],
    )
    state = fields.Selection(
    [
            ("confirm", "Confirm"),
            ("enroll", "enroll"),
            ("cancel", "Cancel"),
    ],
    )


    def confirm_application(self):
     self.write({"state": "confirm"})
    

    def get_student_id(self):
        pass