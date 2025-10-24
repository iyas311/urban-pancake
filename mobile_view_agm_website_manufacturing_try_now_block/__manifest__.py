{
    'name': 'Try now for AGM Website Mobile View',
    'version': '16.0.7',
    'summary': "AGM Website Try now Block Mobile View Container",
    'description': "This is a Try now Block Mobile View for AGM Website",
    'author': "AGM Info Solutions",
    'category': 'Base',
    'website': 'https://www.agmglobal.in/',
    'depends': ['base','website'],
    'data': [
        'views/try_now_mobile.xml',
    ],
    'assets': {
        'web.assets_frontend': [
            'mobile_view_agm_website_manufacturing_try_now_block/static/src/css/try_now_home.css',
        ],
    },
    'installable': True,
    'auto_install': False,
    'license': 'LGPL-3',
}