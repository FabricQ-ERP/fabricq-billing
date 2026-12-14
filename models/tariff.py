from odoo import api, fields, models


class FabricqTariff(models.Model):
    _name = 'fabricq.tariff'
    _description = 'Tarifs'
    _order = 'date_from desc'

    name = fields.Char(string='Nosaukums', required=True)
    service_id = fields.Many2one('fabricq.utility.service', string='Pakalpojums')
    price = fields.Float(string='Cena bez PVN, EUR par m³', digits=(16, 4))
    date_from = fields.Date(string='Spēkā no')
    date_to = fields.Date(string='Spēkā līdz')
    active = fields.Boolean(string='Aktīvs', default=True)
