{
    'name': 'Main Block for AGM Manufacturing Website Mobile View',
    'summary': "AGM Manufacturing Website Main Block Mobile View Container",
    'description': "This is a Main Block Mobile View for AGM Manufacturing Website",
    'author': "AGM Info Solutions",
    'category': 'Website',
    'website': 'https://www.agmglobal.in/',
    'depends': ['base','website'],
    'data': [
        'views/main_block_mobile.xml',
    ],
    'assets': {
        'web.assets_frontend': [
            '/mobile_view_agm_website_manufacturing_main_block/static/src/css/main.css',
        ],
    },
    'installable': True,
    'auto_install': False,
    'license': 'LGPL-3',
}
