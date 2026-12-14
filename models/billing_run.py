from odoo import api, fields, models


class FabricqBillingRun(models.Model):
    _name = 'fabricq.billing.run'
    _description = 'Norēķinu periods'
    _order = 'date_from desc'

    name = fields.Char(string='Periods', required=True)
    date_from = fields.Date(string='Periods no', required=True)
    date_to = fields.Date(string='Periods līdz', required=True)
    state = fields.Selection([('draft', 'Melnraksts'), ('done', 'Rēķini izrakstīti')], string='Statuss', default='draft')
    reading_count = fields.Integer(string='Rādījumi')
    invoice_count = fields.Integer(string='Izrakstītie rēķini')
    note = fields.Text(string='Piezīmes')
