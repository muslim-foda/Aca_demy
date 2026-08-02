from odoo import api, fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    student_sequence_prefix = fields.Char(
        string="Student Code Prefix",
        config_parameter='my_acadmy.student_sequence_prefix',
        default='STD',
    )
   

    def set_values(self):
        res = super().set_values()

        mapping = {
            'my.module.student': self.student_sequence_prefix,
            
        }
        for seq_code, prefix in mapping.items():
            sequence = self.env['ir.sequence'].search([('code', '=', seq_code)], limit=1)
            if sequence and prefix:
                sequence.write({'prefix': prefix})
        return res
