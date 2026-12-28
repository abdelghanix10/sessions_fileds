# POS Sessions Balance Columns (`sessions_fileds`)

An **Odoo 20** addon that restores the balance columns removed from the **Point of Sale → Sessions** list view.

## Why This Addon Exists

In Odoo 20, `point_of_sale` refactored cash register tracking on `pos.session` to use `bank_statement_id` (`account.bank.statement`). While `opening_balance` and `closing_balance` remain visible on the session **form view**, all balance columns were removed from the session **list view** (`point_of_sale.view_pos_session_tree`).

This addon restores those columns in the Sessions table without modifying Odoo core files.

## Restored Columns

The following columns are added after **Closing Date** (`stop_at`) in the POS Sessions list view (all formatted as monetary values and enabled by default with `optional="show"`):

| Column | Field | Source / Logic |
| --- | --- | --- |
| **Starting Balance** | `opening_balance` | Built-in related field (`bank_statement_id.balance_start`) |
| **Ending Balance** | `closing_balance` | Built-in related field (`bank_statement_id.balance_end_real`) |
| **Theoretical Closing Balance** | `theoretical_closing_balance` | Computed: `bank_statement_id.balance_end` plus non-singly-invoiced cash payments from non-draft, non-cancelled orders while the session is not closed |

## Requirements

- **Odoo**: 20.0
- **Dependencies**: `point_of_sale`

## Installation

1. Copy or place the `sessions_fileds` folder inside your Odoo `addons_path`.
2. Restart the Odoo server.
3. Enable **Developer Mode**.
4. Go to **Apps → Update Apps List**.
5. Search for **POS Sessions Balance Columns** (`sessions_fileds`) and click **Activate**.

## Usage

Open **Point of Sale → Orders → Sessions**. You will see **Starting Balance**, **Ending Balance**, and **Theoretical Closing Balance** next to **Closing Date**. You can toggle their visibility from the column selector menu on the right side of the table header.

## Module Structure

```text
sessions_fileds/
├── __init__.py
├── __manifest__.py
├── README.md
├── models/
│   ├── __init__.py
│   └── pos_session.py
└── views/
    └── pos_session_view.xml
```

## License

LGPL-3
