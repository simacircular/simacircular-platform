from odoo import api, fields, models
from odoo.exceptions import ValidationError


class Usuario(models.Model):
    _name = "sima.usuario"
    _description = "Usuario de SIMACIRCULAR"
    _inherits = {"res.partner": "partner_id"}

    partner_id = fields.Many2one("res.partner", required=True, ondelete="restrict")
    rol = fields.Selection(
        [("alumnado", "Alumnado"), ("profesorado", "Profesorado"),
         ("pas", "PAS"), ("admin", "Administración")],
        required=True, default="alumnado")
    password_hash = fields.Char(
        copy=False, groups="simacircular.group_api,base.group_system")
    publicacion_ids = fields.One2many("sima.publicacion", "propietario_id")

    @api.constrains("email", "partner_id")
    def _check_email(self):
        for rec in self:
            if not rec.email:
                raise ValidationError("El correo es obligatorio.")
            if self.search_count([("email", "=ilike", rec.email), ("id", "!=", rec.id)]):
                raise ValidationError("Ya existe un usuario con ese correo.")
