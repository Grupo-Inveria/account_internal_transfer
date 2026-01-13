##############################################################################
#
#    Copyright (C) 2015  ADHOC SA  (http://www.adhoc.com.ar)
#    Copyright (C) 2025  Inveria
#    All Rights Reserved.
#
#    This program is free software: you can redistribute it and/or modify
#    it under the terms of the GNU Affero General Public License as
#    published by the Free Software Foundation, either version 3 of the
#    License, or (at your option) any later version.
#
#    This program is distributed in the hope that it will be useful,
#    but WITHOUT ANY WARRANTY; without even the implied warranty of
#    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#    GNU Affero General Public License for more details.
#
#    You should have received a copy of the GNU Affero General Public License
#    along with this program.  If not, see <http://www.gnu.org/licenses/>.
#
##############################################################################
{
    "name": "Account Internal Transfer Enhanced",
    "version": "19.0.2.0.0",
    "category": "Accounting",
    "sequence": 14,
    "summary": "Internal transfers with draft synchronization and paired payment management",
    "author": "Inveria, ADHOC SA",
    "website": "www.inveria.com",
    "license": "AGPL-3",
    "images": [],
    "depends": [
        "account",
    ],
    "data": [
        "views/account_payment_views.xml",
        "views/report_account_transfer.xml",
    ],
    "demo": [],
    "installable": True,
    "auto_install": True,
    "application": False,
    "description": """
Account Internal Transfer Enhanced
===================================

This module enhances Odoo's internal transfer functionality with advanced editing
and synchronization capabilities.

Key Features
------------
* **Draft State Management**: Return confirmed transfers to draft state for corrections
* **Automatic Synchronization**: Changes to transfer amount, date, or memo are automatically
  synchronized between paired payments
* **Paired Payment Handling**: Intelligent management of paired internal transfer payments
  with proper reconciliation
* **Seamless Re-confirmation**: Re-confirm edited transfers while maintaining data integrity
  and accounting reconciliation
* **Full Compatibility**: Compatible with account_payment_group and other accounting extensions

Technical Improvements
---------------------
* Custom action_draft() implementation with proper unreconciliation logic
* Automatic paired payment state synchronization
* write() method override for real-time field synchronization
* Enhanced action_post() to handle both new and existing paired payments
* Proper handling of Odoo 18 reconciliation methods

Credits
-------
* Inveria: Enhanced functionality and Odoo 18 compatibility
* ADHOC SA: Original module development
    """,
}
