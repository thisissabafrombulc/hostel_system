from odoo import fields, models

class HostelHostelCopy(models.Model):
    _name = "hostel.hostel.copy"
    _inherit = "hostel.hostel"
    _description = "Hostel Copy"


    hostel_amenities_ids = fields.Many2many(
        "hostel.amenities",
        "hostel_copy_amenities_rel",
        "hostel_id",
        "amenity_id",
        string="Amenities"
    )