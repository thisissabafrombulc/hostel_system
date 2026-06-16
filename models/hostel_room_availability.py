from odoo import models, fields
from odoo.tools import sql

class HostelRoomAvailability(models.Model):
    _name = 'hostel.room.availability'
    _description = 'Room Availability'
    _auto = False

    room_id = fields.Many2one(
        'hostel.room',
        string='Room',
        readonly=True
    )
    capacity = fields.Integer(
        string='Capacity',
        readonly=True
    )
    rent = fields.Float(
        string='Rent',
        readonly=True
    )
    total_students = fields.Integer(
        string='Total Students',
        readonly=True
    )

    def init(self):
        sql.drop_view_if_exists(self.env.cr, self._table)
        self.env.cr.execute("""
            CREATE OR REPLACE VIEW hostel_room_availability AS (
                SELECT
                    MIN(room.id)      AS id,
                    room.id           AS room_id,
                    room.capacity     AS capacity,
                    room.rent         AS rent,
                    COUNT(student.id) AS total_students
                FROM
                    hostel_room AS room
                LEFT JOIN
                    hostel_student AS student
                    ON student.room_id = room.id
                GROUP BY
                    room.id
            )
        """)