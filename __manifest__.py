# -*- coding: utf-8 -*-
{
    'name': 'POS Sessions Balance Columns',
    'version': '20.0.1.0.0',
    'category': 'Sales/Point of Sale',
    'summary': 'Restore Starting Balance, Ending Balance, and Theoretical Closing Balance columns in POS Sessions list view.',
    'description': """
Restores the balance columns removed from the Point of Sale Sessions list view in Odoo 20:
- Starting Balance (opening_balance)
- Ending Balance (closing_balance)
- Theoretical Closing Balance (computed from bank statement ending balance + open session cash payments)
    """,
    'depends': ['point_of_sale'],
    'data': [
        'views/pos_session_view.xml',
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}
