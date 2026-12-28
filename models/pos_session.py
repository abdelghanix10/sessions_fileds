# -*- coding: utf-8 -*-
from odoo import api, fields, models


class PosSession(models.Model):
    _inherit = 'pos.session'

    theoretical_closing_balance = fields.Monetary(
        string='Theoretical Closing Balance',
        compute='_compute_theoretical_closing_balance',
        currency_field='currency_id',
        help='Expected cash balance at session close (cash statement ending balance plus unposted cash payments while open).',
    )

    @api.depends(
        'state',
        'bank_statement_id.balance_end',
        'order_ids.state',
        'order_ids.is_singly_invoiced',
        'order_ids.payment_ids.amount',
        'order_ids.payment_ids.payment_method_id',
    )
    def _compute_theoretical_closing_balance(self):
        open_sessions = self.filtered(lambda s: s.state != 'closed')
        cash_payments_by_session = {}
        if open_sessions:
            payments = self.env['pos.payment'].search([
                ('session_id', 'in', open_sessions.ids),
                ('payment_method_id.type', '=', 'cash'),
                ('pos_order_id.state', 'not in', ('draft', 'cancel')),
            ])
            for payment in payments:
                if not payment.pos_order_id.is_singly_invoiced:
                    sid = payment.session_id.id
                    cash_payments_by_session[sid] = (
                        cash_payments_by_session.get(sid, 0.0) + payment.amount
                    )

        for session in self:
            balance = session.bank_statement_id.balance_end if session.bank_statement_id else 0.0
            if session.state != 'closed':
                balance += cash_payments_by_session.get(session.id, 0.0)
            session.theoretical_closing_balance = (
                session.currency_id.round(balance) if session.currency_id else balance
            )
