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

    student_count = fields.Integer(
        string='Student Count',
        readonly=True
    )

    def init(self):
        drop_view_if_exists(self.env.cr, self._table)
        self.env.cr.execute("""
            CREATE OR REPLACE VIEW school_school_view AS
            SELECT
                s.school_id   AS id,
                s.school_name AS name,
                COUNT(st.student_id) AS student_count
            FROM north.schools s
            LEFT JOIN north.students st
            ON s.school_id = st.school_id
            group by s.school_id, s.school_name 
        """)