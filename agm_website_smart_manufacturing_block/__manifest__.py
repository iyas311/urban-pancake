{
    'name': 'AGM Website Smart Manufacturing Block',
    'version': '16.0.1',
    'summary': "AGM Website Smart Manufacturing Section",
    'description': "Standalone web block for Smart Manufacturing section with image and styled layout.",
    'author': "AGM Info Solutions",
    'website': 'https://www.agmglobal.in/',
    'category': 'Website',
    'depends': ['base', 'website'],
    'data': [
        'views/smart_manufacturing_block.xml',
    ],
    'assets': {
        'web.assets_frontend': [
            '/agm_website_smart_manufacturing_block/static/src/css/smart_manufacturing.css',
        ],
    },
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}
