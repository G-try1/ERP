from odoo import models, fields

class Club(models.Model):
    _name = 'club.etudiant'
    _description = 'Club étudiant'

    name = fields.Char(string="Nom du club", required=True)
    responsable = fields.Char(string="Responsable")
    description = fields.Text(string="Description")

    # 🆕 LOGO DU CLUB
    image_1920 = fields.Image(
        string="Logo du club"
    )

    membre_ids = fields.One2many(
        'club.membre',
        'club_id',
        string="Membres"
    )

    activite_ids = fields.One2many(
        'club.activite',
        'club_id',
        string="Activités"
    )

    member_count = fields.Integer(
        string="Nombre de membres",
        compute="_compute_member_count"
    )

    next_activity_date = fields.Date(
        string="Prochaine activité",
        compute="_compute_next_activity_date"
    )

    def _compute_member_count(self):
        for club in self:
            club.member_count = len(club.membre_ids)

    def _compute_next_activity_date(self):
        for club in self:
            dates = club.activite_ids.mapped('date')
            dates = [d for d in dates if d]
            club.next_activity_date = min(dates) if dates else False
