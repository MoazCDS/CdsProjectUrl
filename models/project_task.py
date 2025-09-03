from odoo import models, fields, _
from odoo.exceptions import UserError

class ProjectTask(models.Model):
    _inherit = 'project.task'

    database_url = fields.Char(related='project_id.database_url', string='Database URL')
    odoo_sh = fields.Char(related='project_id.odoo_sh', string='Odoo.sh')

    def action_open_database_url(self):
        self.ensure_one()
        if not self.database_url:
            raise UserError(_("No Database URL set on this task."))
        return {
            'type': 'ir.actions.act_url',
            'url': self.database_url.strip(),
            'target': 'new',
        }

    def action_open_odoo_sh_url(self):
        self.ensure_one()
        if not self.odoo_sh:
            raise UserError(_("No Odoo.sh URL set on this task."))
        return {
            'type': 'ir.actions.act_url',
            'url': self.odoo_sh.strip(),
            'target': 'new',
        }