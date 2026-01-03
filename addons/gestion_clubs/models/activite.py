from odoo import models, fields
from datetime import date

class Activite(models.Model):
    _name = 'club.activite'
    _description = 'Activité du Club'

    name = fields.Char(string="Nom de l'activité", required=True)
    date = fields.Date(string="Date")
    lieu = fields.Char(string="Lieu de l'activité")
    description = fields.Text(string="Description")

    club_id = fields.Many2one(
        'club.etudiant',
        string="Club",
        required=True
    )

    # État manuel
    state = fields.Selection(
        [
            ('planifiee', 'Planifiée'),
            ('terminee', 'Terminée')
        ],
        string="État",
        default='planifiee'
    )

    # 🟢 Statut automatique (sans risque)
    auto_status = fields.Selection(
        [
            ('a_venir', 'À venir'),
            ('en_retard', 'En retard'),
            ('terminee', 'Terminée')
        ],
        string="Statut automatique",
        compute="_compute_auto_status"
    )

    def _compute_auto_status(self):
        today = date.today()
        for rec in self:
            if rec.state == 'terminee':
                rec.auto_status = 'terminee'
            elif rec.date and rec.date < today:
                rec.auto_status = 'en_retard'
            else:
                rec.auto_status = 'a_venir'

    def action_terminer(self):
        for rec in self:
            rec.state = 'terminee'
