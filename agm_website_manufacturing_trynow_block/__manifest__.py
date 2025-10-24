{
    'name': 'AGM Website Manufacturing Try Now Block',
    'version': '16.0.1',
    'summary': "AGM Website Manufacturing Try Now Block Container",
    'description': "This is a Try Now Block for AGM Manufacturing Website",
    'author': "AGM Info Solutions",
    'website': 'https://www.agmglobal.in/',
    'category': 'Website',
    'depends': ['base','website'],
    'data': [
        'views/trynow_block.xml',
    ],
    'assets': {
        'web.assets_frontend': [
            '/agm_website_manufacturing_trynow_block/static/src/css/trynow.css',
        ],
    },
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}
