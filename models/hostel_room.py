from odoo import fields ,models,api
from odoo.exceptions import UserError
import logging

from odoo.addons.web.controllers import domain

_logger = logging.getLogger(__name__)
class HostelRoom(models.Model):
    _name = 'hostel.room'
    _description = 'Hostel Room'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(string='Room name',required=True)
    room_no = fields.Char(string='Room number',required=True)
    floor_no=fields.Integer(string='Floor number')
    hostel_id = fields.Many2one(
        'hostel.hostel',
        string="Hostel",
        help="Select Hostel"
    )
    student_ids = fields.One2many(
        'hostel.student',
        'room_id',
        string="Students"
    )
    capacity=fields.Integer(string="Capacity")
    rent=fields.Float(string="Rent")
    room_category_id = fields.Many2one(
        'hostel.room.category',
    )
    room_category_id = fields.Many2one(
        'hostel.category',
        string="Room Category"
    )
    color=fields.Integer()
    popularity=fields.Selection([
        ('No','No Demand'),
        ('Low', 'Low Demand'),
        ('Medium', 'Average Demand'),
        ('High', 'High Demand')
    ])
    hostel_amenities_ids=fields.Many2many(
        'hostel.amenities',
        "hostel_room_amenities_rel","room_id","amenity_id",
        string="Amenities",
        domain=[('active','=',True)]

    )
    active = fields.Boolean(default=True)

    @api.model
    def _default_room_stage(self):
        Stage = self.env['hostel.room.stage']
        try:
            return Stage.search([], limit=1)
        except Exception:
            return False
    @api.model
    def _group_expand_stages(self, stages, domain, order):
        return stages.search([], order=order)

    stage_id = fields.Many2one(
        'hostel.room.stage',
        string='Stage',
        default=lambda self: self.env['hostel.room.stage'].search([], limit=1),
        group_expand='_group_expand_stages'
    )

    def action_remove_room_members(self):
        students=self.student_ids
        students.with_context(is_hostel_room=True).action_remove_room()

    def return_room(self):
        self.ensure_one()
        wizard = self.env['assign.room.student.wizard']
        with Form(wizard) as return_form:
            return_form.room_id = self
            record = return_form.save()
        record.with_context(active_id=self.id).add_room_in_student()
    def action_category_with_amount(self):
        self.env.cr.execute("""
           SELECT
               hrc.name,
               hrc.amount
           FROM
               hostel_room AS hostel_room
           JOIN 
                   hostel_room_category as hrc 
                   ON hrc.id = hostel_room.room_category_id
           WHERE 
               hostel_room.room_category_id = %(cate_id)s;
                """, {'cate_id': self.room_category_id.id})
        result = self.env.cr.fetchall()
        _logger.warning("Hostel Room With Amount: %s", result)

    def action_open_students(self):
        return {
            'type': 'ir.actions.act_window',
            'name': 'Students',
            'res_model': 'hostel.student',
            'view_mode': 'tree,form',
            'domain': [('room_id', '=', self.id)],
        }



