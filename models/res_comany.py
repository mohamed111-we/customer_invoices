from odoo import models, fields, api



class ResCompany(models.Model):
    _inherit = 'res.company'

    additional_number =fields.Char('Additional number')
    # في class Company(models.Model):
    district = fields.Char("الحي", compute='_compute_address', inverse='_inverse_district', store=True)
    street_number = fields.Char("رقم المبنى", compute='_compute_address', inverse='_inverse_street_number', store=True)



