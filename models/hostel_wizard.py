from odoo import models, fields
from datetime import datetime
import logging

_logger = logging.getLogger(__name__)


class HostelWizard(models.TransientModel):
    _name = 'hostel.wizard'
    _description = 'Hostel Wizard'
    hostel_id = fields.Many2one(
        'hostel.hostel',
        string='Hostel',
        required=True
    )
    reason = fields.Text(string='Reason')
    date = fields.Datetime(
        string='Date',
        default=fields.Datetime.now
    )

    def action_save(self):
        _logger.info(
            "Wizard Data Saved! Hostel: %s, Time: %s",
            self.hostel_id.name,
            self.date
        )
        return {'type': 'ir.actions.act_window_close'}


class AssignRoomStudent(models.TransientModel):
    _name = 'assign.room.student.wizard'
    _description = 'Assign Room Student Wizard'

    def _default_room(self):
        if self.env.context.get('active_model') == 'hostel.room':
            return self.env.context.get('active_id', False)


    room_id = fields.Many2one(
        'hostel.room',
        'Room',
        required=True,
        default=_default_room
    )

    def add_room_in_student(self):
        self.ensure_one()
        hostel_room_student = self.env['hostel.student'].browse(
            self.env.context.get('active_id'))
        if hostel_room_student:
            hostel_room_student.update({
                'hostel_id': self.room_id.hostel_id.id,
                'room_id': self.room_id.id,
                'admission_date': datetime.today(),
            })
        rooms = self.mapped('room_id')
        action = rooms.get_formview_action()
        return action