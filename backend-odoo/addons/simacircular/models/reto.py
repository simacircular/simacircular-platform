from odoo import api, fields, models


class Reto(models.Model):
    _name = "sima.reto"
    _description = "Reto colectivo"

    name = fields.Char("Nombre", required=True)
    descripcion = fields.Text("Descripción")
    fecha_inicio = fields.Date(required=True)
    fecha_fin = fields.Date(required=True)
    objetivo = fields.Integer("Objetivo (reutilizaciones)", required=True)
    categoria_id = fields.Many2one("sima.categoria", help="Vacío: todas las categorías")
    participante_ids = fields.Many2many("sima.usuario", string="Participantes")
    progreso = fields.Integer(compute="_compute_progreso")

    _fechas = models.Constraint("CHECK(fecha_fin >= fecha_inicio)", "Fechas incoherentes.")
    _objetivo = models.Constraint("CHECK(objetivo > 0)", "El objetivo debe ser positivo.")

    @api.depends("fecha_inicio", "fecha_fin", "categoria_id")
    def _compute_progreso(self):
        for rec in self:
            domain = [("estado", "in", ("entregada", "devuelta")),
                      ("fecha_entrega", ">=", rec.fecha_inicio),
                      ("fecha_entrega", "<", fields.Date.add(rec.fecha_fin, days=1))]
            if rec.categoria_id:
                domain.append(("publicacion_id.categoria_id", "=", rec.categoria_id.id))
            rec.progreso = self.env["sima.transaccion"].search_count(domain)
