"""Deterministic policy for Contract check shop release 1.1.0.

Thresholds are copied from the client SOP at build time. Delivery
decisions compare the request to these gates exactly.
"""

THRESHOLDS = {'approval_above': None,
 'approve_conditions': [],
 'auto_refund_at_or_below': None,
 'defective_outside_window': False,
 'deny_conditions': [],
 'evidence': {'approval_above': None,
              'auto_refund_at_or_below': None,
              'restocking_fee_pct': None,
              'return_window_days': None},
 'restocking_fee_pct': None,
 'return_window_days': None}


def thresholds() -> dict:
    return THRESHOLDS
