from odoo import api, fields, models


class Indicador(models.Model):
    _name = "sima.indicador"
    _description = "Indicador de impacto"

    codigo = fields.Selection(
        [("reutilizados", "Objetos reutilizados"), ("peso_evitado", "Residuo evitado"),
         ("circularidad", "Circularidad")], required=True)
    fecha = fields.Date(required=True, default=fields.Date.context_today)
    valor = fields.Float(required=True)
    unidad = fields.Char(required=True)
    es_estimacion = fields.Boolean("Es estimación")
    criterio = fields.Text("Criterio de cálculo")

    _codigo_fecha = models.Constraint("unique(codigo, fecha)", "Ya calculado ese día.")

    @api.model
    def recalcular(self):
        hechas = self.env["sima.transaccion"].search(
            [("estado", "in", ("entregada", "devuelta"))])
        total_pubs = self.env["sima.publicacion"].search_count(
            [("estado", "!=", "borrador")])
        pubs = hechas.publicacion_id
        datos = [
            ("reutilizados", len(hechas), "objetos", False, "Transacciones entregadas"),
            ("peso_evitado", sum(t.publicacion_id.categoria_id.peso_orientativo
                                 for t in hechas), "kg", True,
             "Suma del peso orientativo de la categoría por entrega"),
            ("circularidad", 100.0 * len(pubs) / total_pubs if total_pubs else 0, "%", False,
             "Publicaciones reutilizadas / publicaciones no borrador"),
        ]
        hoy = fields.Date.context_today(self)
        for codigo, valor, unidad, est, criterio in datos:
            vals = dict(codigo=codigo, fecha=hoy, valor=valor, unidad=unidad,
                        es_estimacion=est, criterio=criterio)
            rec = self.search([("codigo", "=", codigo), ("fecha", "=", hoy)])
            rec.write(vals) if rec else self.create(vals)
        return True
