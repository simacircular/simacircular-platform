from odoo import fields, models

MODALIDADES = [("donacion", "Donación"), ("prestamo", "Préstamo"),
               ("intercambio", "Intercambio")]


class Publicacion(models.Model):
    _name = "sima.publicacion"
    _description = "Publicación de un objeto"
    _order = "create_date desc"

    name = fields.Char("Título", required=True)
    descripcion = fields.Text("Descripción")
    imagen = fields.Image("Foto", max_width=1920, max_height=1920)
    categoria_id = fields.Many2one("sima.categoria", required=True, ondelete="restrict")
    propietario_id = fields.Many2one("sima.usuario", required=True, ondelete="restrict")
    modalidad = fields.Selection(MODALIDADES, required=True, default="donacion")
    conservacion = fields.Selection(
        [("nuevo", "Como nuevo"), ("bueno", "Bueno"), ("usado", "Usado"),
         ("reparar", "Para reparar")], string="Conservación", required=True, default="bueno")
    estado = fields.Selection(
        [("borrador", "Borrador"), ("disponible", "Disponible"), ("reservada", "Reservada"),
         ("finalizada", "Finalizada"), ("retirada", "Retirada")],
        required=True, default="disponible")
    solicitud_ids = fields.One2many("sima.solicitud", "publicacion_id")

    def action_retirar(self):
        self.filtered(lambda p: p.estado in ("borrador", "disponible")).estado = "retirada"
