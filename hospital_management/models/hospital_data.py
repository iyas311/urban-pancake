from odoo import fields, models


class HospitalData(models.Model):
    _name = 'hospital.hospital_data'
    _description = "Hospital Management Data"

    name = fields.Char("Name", required=True)
    number = fields.Char("Phone Number")
    location_id = fields.Many2one('hospital.location', string="Locations")
    address = fields.Char("Address")
    email = fields.Char("Email", required=True)
    start_year = fields.Char("Start Year")
    bed_count = fields.Integer("Bed Count")
    doctor_ids = fields.One2many('hospital.doctor', 'hospital_id', string='Doctors')

    doctor_count = fields.Integer(
        string="Number of Doctors",
        compute='_compute_doctor_count',
        store=False
    )

    def _compute_doctor_count(self):
        for record in self:
            record.doctor_count = len(record.doctor_ids)



class HospitalDoctors(models.Model):
    _name = 'hospital.doctor'
    _description = "Doctors Data"
    name = fields.Char("Doctor Name")
    specialization = fields.Char("Specialization")
    phone = fields.Char("Phone Number")
    hospital_id = fields.Many2one('hospital.hospital_data', string="Hospital")


class HospitalLocation(models.Model):
    _name = 'hospital.location'
    _description = "Hospital Locations"
    name = fields.Char("Location Name", required=True)
