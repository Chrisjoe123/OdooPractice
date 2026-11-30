from odoo import models, fields
from odoo.tools import drop_view_if_exists


class School(models.Model):
    _name = 'school.school'
    _description = 'School'
    _auto = False
    _table = 'school_school_view'

    name = fields.Char(string='School Name', readonly=True)

    student_ids = fields.One2many(
        'school.student',
        'school_id',
        string='Students',
        readonly=True
    )

    def init(self):
        drop_view_if_exists(self.env.cr, self._table)
        self.env.cr.execute("""
            CREATE OR REPLACE VIEW school_school_view AS
            SELECT
                school_id   AS id,
                school_name AS name
            FROM north.schools
        """)