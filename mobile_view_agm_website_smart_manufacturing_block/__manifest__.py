{
    'name': 'Mobile AGM Website Smart Manufacturing Block',
    'version': '16.0.1',
    'summary': "Mobile-optimized Smart Manufacturing Section",
    'description': "Mobile-specific web block for Smart Manufacturing section with image and styled layout.",
    'author': "AGM Info Solutions",
    'website': 'https://www.agmglobal.in/',
    'category': 'Website',
    'depends': ['base', 'website'],
    'data': [
        'views/smart_manufacturing_mobile_block.xml',
    ],
    'assets': {
        'web.assets_frontend': [
            '/mobile_view_agm_website_smart_manufacturing_block/static/src/css/smart_manufacturing_mobile.css',
        ],
    },
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}
