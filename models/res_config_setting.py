from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    group_start_date = fields.Boolean(
        string="Enable Start Date Feature",
        implied_group='my_hostel.group_start_date',
    )