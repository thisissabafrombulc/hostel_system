from odoo import fields, models

class HostelExtension(models.Model):
    _inherit = 'hostel.hostel'
    hostel_email = fields.Char(string="Hostel Email")


class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    group_hostel_user = fields.Boolean(
        string="Hostel User",
        implied_group='my_hostel.group_hostel_user'
    )