{
    'name': 'Hostel Management',
    'summary': 'Manage Hostel easily',
    'author': 'Saba',
    'category': 'Hostel',
    'version': '17.0.2.0.0',
    'depends': ['base', 'mail', 'base_setup'],
    'data': [
        'security/hostel_security.xml',
        'security/ir.model.access.csv',
        'security/groups.xml',
        'data/room_stage.xml',
        'views/hostel.xml',
        'views/hostel_data.xml',
        'views/hostel_room_availability_views.xml',
        'views/res_config_settings.xml',
        'views/templates.xml',
        'reports/hostel_report_action.xml',
        'reports/hostel_report_template.xml',
        'reports/hostel_student_report_action.xml',
        'reports/hostel_student_report_template.xml',

    ],
    'demo': [
        'demo.xml'],
    'installable': True,
    'application': True,
}
