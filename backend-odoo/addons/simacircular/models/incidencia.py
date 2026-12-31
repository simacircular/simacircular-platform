from odoo import api, fields, models
from odoo.exceptions import ValidationError


class Incidencia(models.Model):
    _name = "sima.incidencia"
    _description = "Incidencia"

    name = fields.Char("Asunto", required=True)
    descripcion = fields.Text("Descripción")
    informador_id = fields.Many2one("sima.usuario", required=True, ondelete="restrict")
    publicacion_id = fields.Many2one("sima.publicacion", ondelete="restrict")
    transaccion_id = fields.Many2one("sima.transaccion", ondelete="restrict")
    estado = fields.Selection(
        [("abierta", "Abierta"), ("revision", "En revisión"), ("resuelta", "Resuelta")],
        required=True, default="abierta")
    resolucion = fields.Text("Resolución")

    @api.constrains("publicacion_id", "transaccion_id")
    def _check_origen(self):
        if any(not (r.publicacion_id or r.transaccion_id) for r in self):
            raise ValidationError("Indica una publicación o una transacción.")
