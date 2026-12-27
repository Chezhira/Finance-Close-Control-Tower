import pandas as pd
import pytest

from finance_close_control_tower.validations import validate_trial_balance


@pytest.mark.parametrize("column", ["debit", "credit"])
@pytest.mark.parametrize("value", ["invalid", None, float("nan"), float("inf"), True, ""])
def test_invalid_amount_blocks(column, value):
    row = dict(entity="A", period="2026-11", debit=0, credit=0, account_type="asset")
    assert not validate_trial_balance(pd.DataFrame([row]))
    row[column] = value
    results = validate_trial_balance(pd.DataFrame([row]))
    assert [(r.rule_id, r.severity) for r in results] == [("TB_INVALID_AMOUNT", "critical")]
