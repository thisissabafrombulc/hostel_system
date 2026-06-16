from odoo import fields, models, _, api
from odoo.exceptions import UserError

class BaseArchive(models.AbstractModel):
    _name = 'base.archive'
    _description = 'Base Archive'
    active = fields.Boolean(default=True)
    def do_archive(self):
        for record in self:
            record.active = not record.active

class HostelStudent(models.Model):
    _name = "hostel.student"
    _inherit = ['base.archive']
    _description = "Hostel Student"
    _inherits = {'res.partner': 'partner_id'}
    partner_id = fields.Many2one(
        'res.partner',
        required=True,
        ondelete='cascade'
    )
    gender = fields.Selection([
        ("male", "Male"),
        ("female", "Female"),
        ("other", "Other")
    ], string="Gender")
    hostel_id = fields.Many2one(
        'hostel.hostel',
        string='Hostel',
        help="Select hostel"
    )
    hostel_name = fields.Char(
        related="hostel_id.name",
        store=True,
        readonly=True
    )
    room_id = fields.Many2one(
        'hostel.room',
        string='Room',
        help="Select room"
    )
    admission_date = fields.Date(
        "Admission Date",
        help="Date of admission in hostel",
        default=fields.Datetime.today
    )
    discharge_date = fields.Date(
        "Discharge Date",
        help="Date on which student discharge"
    )
    duration = fields.Integer(
        "Duration",
        compute="onchange_duration",
        readonly=False,
        help="Duration of living in months",
        store=True
    )
    status = fields.Selection([
        ("draft", "Draft"),
        ("reservation", "Reservation"),
        ("pending", "Pending"),
        ("paid", "Done"),
        ("discharge", "Discharge"),
        ("cancel", "Cancel")
    ], string="Status", default="draft")

    def action_remove_room(self):
        if self.env.context.get('is_hostel_room'):
            self.room_id = False


    @api.onchange('admission_date', 'discharge_date')

    def onchange_duration(self):
        if self.discharge_date and self.admission_date:
            self.duration = (self.discharge_date.year - \
            self.admission_date.year) * 12 + \
                            (self.discharge_date.month - \
                             self.admission_date.month)

    @api.depends('admission_date', 'discharge_date')
    def onchange_duration(self):
        for rec in self:
            if rec.admission_date and rec.discharge_date:
                delta = rec.discharge_date - rec.admission_date
                rec.duration = delta.days
            else:
                rec.duration = 0

    def _inverse_duration(self):
        from datetime import timedelta
        for rec in self:
            if rec.admission_date and rec.duration:
                rec.discharge_date = rec.admission_date + timedelta(days=rec.duration)
