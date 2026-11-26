# -*- coding: utf-8 -*-
from odoo import models, fields, api
from odoo.tools import drop_view_if_exists


class Student(models.Model):
    _name = 'school.student'
    _description = 'Student'
    _auto = False
    _table = 'school_student_view'

    name = fields.Char(string='Student Name', readonly=True)
    age = fields.Integer(string='Age', readonly=True)
    school_id = fields.Many2one('school.school', string='School', readonly=True)
    is_adult = fields.Boolean(string='Is Adult', compute='_compute_is_adult')

    @api.depends('age')
    def _compute_is_adult(self):
        for record in self:
            record.is_adult = record.age >= 18
    
    def init(self):
        drop_view_if_exists(self.env.cr, self._table)
        self.env.cr.execute("""
            CREATE OR REPLACE VIEW school_student_view AS
            SELECT
                student_id   AS id,
                student_name AS name,
                student_age  AS age,
                school_id
            FROM north.students
        """)
