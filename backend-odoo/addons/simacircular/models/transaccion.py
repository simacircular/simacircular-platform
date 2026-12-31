from odoo import fields, models
from odoo.exceptions import UserError


class Transaccion(models.Model):
    _name = "sima.transaccion"
    _description = "Transacción"
    _rec_name = "publicacion_id"

    solicitud_id = fields.Many2one("sima.solicitud", required=True, ondelete="restrict")
    publicacion_id = fields.Many2one(related="solicitud_id.publicacion_id", store=True)
    modalidad = fields.Selection(related="publicacion_id.modalidad", store=True)
    estado = fields.Selection(
        [("pendiente", "Pendiente de entrega"), ("entregada", "Entregada"),
         ("devuelta", "Devuelta"), ("cancelada", "Cancelada")],
        required=True, default="pendiente")
    fecha_entrega = fields.Datetime(readonly=True)
    fecha_prevista_devolucion = fields.Date("Devolución prevista")

    _solicitud_unica = models.Constraint(
        "unique(solicitud_id)", "La solicitud ya tiene transacción.")

    def action_entregar(self):
        for rec in self:
            if rec.estado != "pendiente":
                raise UserError("La entrega ya no está pendiente.")
            rec.write({"estado": "entregada", "fecha_entrega": fields.Datetime.now()})
            if rec.modalidad != "prestamo":
                rec.publicacion_id.estado = "finalizada"
        return True

    def action_devolver(self):
        for rec in self:
            if rec.modalidad != "prestamo" or rec.estado != "entregada":
                raise UserError("Solo se devuelve un préstamo entregado.")
            rec.estado = "devuelta"
            rec.publicacion_id.estado = "disponible"
        return True

    def action_cancelar(self):
        for rec in self:
            if rec.estado != "pendiente":
                raise UserError("Solo se cancela antes de la entrega.")
            rec.estado = "cancelada"
            rec.solicitud_id.estado = "cancelada"
            rec.publicacion_id.estado = "disponible"
        return True
