{
    'name': 'Gestion des Clubs Étudiants',
    'version': '1.0',
    'summary': 'Gestion des clubs, membres et activités',
    'author': 'Benotman',
    'category': 'Education',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/club_views.xml',
        'views/membre_views.xml',
        'views/activite_views.xml',
        'views/menu.xml',
    ],
    'installable': True,
    'application': True,
}
