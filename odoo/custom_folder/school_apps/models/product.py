from odoo import models, fields

class Product(models.Model):
    _name = 'school.product'
    _description = 'Product'

    name = fields.Char(string='Product Name', required = True)
    default_code = fields.Char(string='Product SKU',required = True)
    sale_price = fields.Float(string='Sales Price')
    cost_price = fields.Float(string= 'Purchase Cost')
    active = fields.Boolean(string='Active', default=True)