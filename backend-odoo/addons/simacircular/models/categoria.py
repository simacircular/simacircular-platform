from odoo import fields, models


class Categoria(models.Model):
    _name = "sima.categoria"
    _description = "Categoría"
    _order = "name"

    name = fields.Char("Nombre", required=True)
    peso_orientativo = fields.Float("Peso orientativo (kg, estimado)")
    es_tic = fields.Boolean("Es TIC")
    active = fields.Boolean(default=True)

    _name_unique = models.Constraint("unique(name)", "La categoría ya existe.")
    _peso_positivo = models.Constraint(
        "CHECK(peso_orientativo >= 0)", "El peso no puede ser negativo.")
