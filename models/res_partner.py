from odoo import models, fields



class ResPartner(models.Model):
    _inherit = 'res.partner'

    additional_number =fields.Char('Additional number')