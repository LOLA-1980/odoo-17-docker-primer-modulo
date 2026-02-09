from odoo import models, fields


class MiContacto(models.Model):
    _name = 'mi.contacto'
    _description = 'Contacto personalizado'

    name = fields.Char(string='Nombre', required=True)
    email = fields.Char(string='Email')
    phone = fields.Char(string='Teléfono')
