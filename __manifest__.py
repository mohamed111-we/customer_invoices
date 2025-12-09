# -*- coding: utf-8 -*-
{
    'name': 'Invoice Management',
    'version': '18.0.1.0',
    'summary': 'Module to manage customer invoices',
    'description': """
        This module allows you to create and manage customer invoices,
        including invoice creation, payments, and reporting.
    """,
    'author': 'Your Name',
    'website': 'https://yourwebsite.com',
    'category': 'Accounting',
    'license': 'LGPL-3',
    'depends': ['base', 'account'],
    'data': [
        'reports/invoice_report.xml',
        'views/res_company_view.xml',
        'views/res_partner_view.xml',
    ],
    'installable': True,
    'application': True,
    'auto_install': False,
}
