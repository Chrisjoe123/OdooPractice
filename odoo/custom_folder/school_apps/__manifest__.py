# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

{
    'name' : 'School Apps',
    'version': '1.0.0',
    'category': 'General',
    'depends' : [],
    'description': """
    School Management System
    """,
    'data': [
        'security/ir.model.access.csv',
        'views/school_views.xml',
        'views/student_views.xml',
        'views/school_menus.xml',
        'views/product_view.xml'
    ],
    'assets': {
        'web.assets_backend': [
            'school_apps/static/src/css/school_list.css',
        ],
    },
    'installable': True,
    'author': 'Odoo S.A.',
    'license': 'LGPL-3',
}
