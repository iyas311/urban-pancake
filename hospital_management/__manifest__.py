# noinspection PyStatementEffect

{
    'name': "Hospital Management",
    'depends': ['base'],
    "summary": "manage hospitals",
    'author': "Iyas K",
    'category': 'Uncategorized',
    'description': """
    This is a sample module 
    used for the hospital management
    """,
    'data': [
        'security/ir.model.access.csv',
        'views/hospital_data.xml',
        'views/menu.xml',

    ],
    # 'demo': [
    #     'demo/demo_data.xml',
    # ],
    "application": True,
    "installable": True,



}