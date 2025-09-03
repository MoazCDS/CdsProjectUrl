from odoo import models, fields, api

class ProjectProject(models.Model):
    _inherit = 'project.project'

    database_url = fields.Char(string='Database URL')
    odoo_sh = fields.Char(string='Odoo.sh')