from odoo import fields, models, api
from odoo.exceptions import ValidationError, UserError
from datetime import timedelta

class Hostel(models.Model):
    _name = 'hostel.hostel'
    _inherit = ['base.archive']
    _description = "Information about hostel"
    _rec_name = 'name'
    _order = 'name asc'

    details_added=fields.Text(
        string="Details",
        groups='my_hostel.group_hostel_manager'
    )
    def add_details(self):
        self.ensure_one()
        message = "Details are (added by: %s)" % self.env.user.name

        self.sudo().write({
            'details_added': message
        })

    def sort_rooms_by_rating(self, rooms):
        return rooms.sorted(key='rent')
    def get_all_hostels(self):
        hostel = self.env['hostel.hostel'].search([
            ('name', '=', 'al hamara')
        ])
        print(hostel)

        result= hostel.filtered(lambda h: h.capacity > 50)
        print(result)
        print(len(result))
        names = hostel.mapped('student_ids.name')
        print(names)
        self.env['hostel.hostel'].create({
            'name': 'Al Hamra Hostel',
            'hostel_code': 'H001',
            'capacity': 60,
            'rent': 50000,
            'active': True
        })
        hostel = self.env['hostel.hostel'].browse(10)
        print(hostel)
    def log_all_hostels(self):
        hostel_obj = self.env['hostel.hostel']
        all_hostels = hostel_obj.search([])
        print("ALL HOSTELS", all_hostels)
        return True
    def update_hostel(self):
        self.write({
            'name': 'Updated Hostel Name',
            'capacity': 100
        })


    name = fields.Char(string="Hostel Name", required=True)
    hostel_code = fields.Char(string="Code", required=True)
    street = fields.Char('Street')
    street2 = fields.Char('Street2')
    state_id = fields.Many2one("res.country.state", string="State")
    description = fields.Text(string="Description")
    active = fields.Boolean(string="Active", default=True)
    capacity = fields.Integer(string="Capacity")
    rent = fields.Float(string="Rent", digits=(6, 2))
    remarks=fields.Text('remarks')
    is_public=fields.Boolean(groups='my_hostel.group_hostel_manager')
    notes=fields.Text(groups='my_hostel.group_hostel_manager')
    date_start=fields.Date(string="start Date",groups='my_hostel.group_start_date')
    @api.model
    def create(self, values):
        if not self.user_has_groups('my_hostel.group_hostel_manager'):
            if values.get('remarks'):
               raise UserError('you cannot modify remarks')
        return super(Hostel,self).create(values)
    def write(self,values):
        if not self.user_has_groups('my_hostel.group_hostel_manager'):
            if values.get('remarks'):
                raise UserError("you cannot modify remarks")
        return super(Hostel, self).write(values)

    def _update_rent(self):
        all_hostels = self.search([])
        for hostel in all_hostels:
            hostel.rent += 1000

    currency_id = fields.Many2one(
        'res.currency',
        string="Currency",
        default=lambda self: self.env.company.currency_id
    )

    hostel_id = fields.Many2one("hostel.hostel", string="Hostel")
    category_id = fields.Many2one('hostel.category', string='Category')

    student_ids = fields.One2many(
        "hostel.student",
        "hostel_id",
        string="Students"
    )

    hostel_amenities_ids = fields.Many2many(
        "hostel.amenities",
        "hostel_hostel_amenities_rel",
        "hostel_id",
        "amenity_id",
        string="Amenities"
    )

    total_amount = fields.Monetary(
        string="Total Amount",
        currency_field='currency_id'
    )

    student_per_room = fields.Integer(string="Student Per Room", required=False)

    availability = fields.Float(
        compute="_check_compute_availability",
        string="Availability"
    )

    admission_date = fields.Date("Admission Date")
    discharge_date = fields.Datetime("Discharge Date")

    duration = fields.Integer(
        string="Duration",
        compute="_compute_check_duration",
        inverse="_inverse_duration"
    )
    @api.model
    def _referenceable_models(self):
        models=self.env['ir.model'].search([('field_id.name' , '=','message_ids')])
        return[(x.model,x.name) for x in models]

    ref_doc_id=fields.Reference(selection='_referenceable_models',string='Reference Document')

    def _name_search(self, name='', domain=None, operator='ilike',
                     limit=100, order=None):
        domain = [] if domain is None else domain.copy()
        if not (name == '' and operator == 'ilike'):
            domain += ['|', '|',
                       ('name', operator, name),
                       ('hostel_code', operator, name),
                       ('student_ids.name', operator, name)]
        return super(Hostel, self)._name_search(
            name='',
            domain=domain,
            operator=operator,
            limit=limit,
        )



    _sql_constraints = [
        ("hostel_code_unique", "unique(hostel_code)",
         "Hostel Code must be unique!")
    ]


    @api.constrains("rent")
    def _check_rent_amount(self):
        for rec in self:
            if rec.rent < 0:
                raise ValidationError("Rent cannot be negative!")

    @api.onchange('student_per_room')
    def _onchange_student_per_room(self):
        pass
    @api.depends("student_per_room", "student_ids")
    def _check_compute_availability(self):
        for rec in self:
            rec.availability = rec.student_per_room - len(rec.student_ids)

    @api.depends("admission_date", "discharge_date")
    def _compute_check_duration(self):
        for rec in self:
            if rec.admission_date and rec.discharge_date:
                rec.duration = (rec.discharge_date - rec.admission_date).days
            else:
                rec.duration = 0

    def _inverse_duration(self):
        for rec in self:
            if rec.admission_date and rec.discharge_date:
                rec.discharge_date = rec.admission_date + timedelta(days=rec.duration)

    def change_state(self, new_state):
        for room in self:
            if room.is_allowed_transition(room.state, new_state):
                room.state = new_state
            else:
                message = ('moving from %s to %s is not allowed') % (room.state, new_state)
                raise UserError(message)
    rooms_count=fields.Integer(compute='_compute_rooms_count')
    def _compute_rooms_count(self):
        room_obj=self.env['hostel.room']
        for hostel in self:
            hostel.rooms_count = room_obj.search_count([
                ('hostel_id','=',hostel.id)

            ])

class ResPartner(models.Model):
    _inherit = 'res.partner'
    is_hostel_rector=fields.Boolean(string="Is Hostel Rector?")
