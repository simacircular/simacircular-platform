from odoo import api, fields, models
from odoo.exceptions import UserError, ValidationError


class Solicitud(models.Model):
    _name = "sima.solicitud"
    _description = "Solicitud"
    _order = "create_date desc"
    _rec_name = "publicacion_id"

    publicacion_id = fields.Many2one("sima.publicacion", required=True, ondelete="restrict")
    solicitante_id = fields.Many2one("sima.usuario", required=True, ondelete="restrict")
    mensaje = fields.Text()
    estado = fields.Selection(
        [("pendiente", "Pendiente"), ("aceptada", "Aceptada"),
         ("rechazada", "Rechazada"), ("cancelada", "Cancelada")],
        required=True, default="pendiente", copy=False)

    @api.constrains("publicacion_id", "solicitante_id", "estado")
    def _check_reglas(self):
        for rec in self:
            if rec.solicitante_id == rec.publicacion_id.propietario_id:
                raise ValidationError("No puedes solicitar tu propia publicación.")
            activas = [("publicacion_id", "=", rec.publicacion_id.id), ("id", "!=", rec.id),
                       ("estado", "in", ("pendiente", "aceptada")),
                       ("solicitante_id", "=", rec.solicitante_id.id)]
            if rec.estado == "pendiente" and self.search_count(activas):
                raise ValidationError("Ya tienes una solicitud activa para este objeto.")

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            pub = self.env["sima.publicacion"].browse(vals.get("publicacion_id"))
            if pub.estado != "disponible":
                raise UserError("La publicación no está disponible.")
        return super().create(vals_list)

    def action_aceptar(self):
        for rec in self:
            if rec.estado != "pendiente" or rec.publicacion_id.estado != "disponible":
                raise UserError("Esta solicitud no se puede aceptar.")
            rec.estado = "aceptada"
            rec.publicacion_id.estado = "reservada"
            self.env["sima.transaccion"].create({"solicitud_id": rec.id})
            (rec.publicacion_id.solicitud_ids - rec).filtered(
                lambda s: s.estado == "pendiente").estado = "rechazada"
        return True

    def action_rechazar(self):
        if any(s.estado != "pendiente" for s in self):
            raise UserError("Solo se pueden rechazar solicitudes pendientes.")
        self.estado = "rechazada"
        return True
