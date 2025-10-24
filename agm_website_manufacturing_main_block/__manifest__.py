{
    'name': 'AGM Website Manufacturing Main Block',
    'version': '16.0.1',
    'summary': "AGM Website Manufacturing Main Block",
    'description': "This is the main block for the AGM Manufacturing website homepage.",
    'author': "AGM Info Solutions",
    'website': 'https://www.agmglobal.in/',
    'category': 'Website',
    'depends': ['base', 'website'],
    'data': [
        'views/main_block.xml',
    ],
    'assets': {
        'web.assets_frontend': [
            '/agm_website_manufacturing_main_block/static/src/css/custom.css',
        ],
    },
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}
