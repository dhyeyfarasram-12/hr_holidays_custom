# -*- coding: utf-8 -*-
{
    'name': 'Leave Management Customization',
    'version': '1.0',
    'category': 'Human Resources/Time Off',
    'summary': 'Time Off app as Leave Management',
    'description':'',
    'depends': ['hr_holidays'],
    'data': [
        'data/hr_leave_type_data.xml',
        'views/hr_leave_custom_views.xml',
        'views/hr_leave_utilization_views.xml',
        'views/menu_custom.xml',
    ],
    'installable': True,
    'auto_install': False,
    'license': 'LGPL-3',
}
