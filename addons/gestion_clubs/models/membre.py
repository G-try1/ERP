from odoo import models, fields


class Membre(models.Model):
    _name = 'club.membre'
    _description = 'Membre du Club'

    name = fields.Char(
        string="Nom",
        required=True
    )

    email = fields.Char(
        string="Email"
    )

    role = fields.Selection(
        [
            ('president', 'Président'),
            ('vice', 'Vice-président'),
            ('membre', 'Membre')
        ],
        string="Rôle",
        default='membre'
    )

    club_id = fields.Many2one(
        'club.etudiant',
        string="Club",
        required=True
    )

    # 🆕 PHOTO DU MEMBRE
    image_1920 = fields.Image(
        string="Photo"
    )
