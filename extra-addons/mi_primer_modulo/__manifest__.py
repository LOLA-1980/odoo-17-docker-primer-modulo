{
    "name": "Mi primer módulo",
    "version": "17.0.1.0.0",
    "summary": "Módulo de prueba para entorno Odoo Docker",
    "author": "Lillys",
    "category": "Custom",
    "depends": ["base"],
    "data": [
        "views/contacto_views.xml",
        "views/action.xml",
        "views/menu.xml",
        "security/ir.model.access.csv",
    ],
    "installable": True,
    "application": True,
}
