import pytest
from src.manager import Manager
from src.models import Parameters, Transfer


def _make_transfer(amount: float) -> Transfer:
    return Transfer(
        amount_pln=amount,
        date="2024-01-10",
        settlement_year=2024,
        settlement_month=1,
        tenant="Jan Kowalski",
    )


def test_validate_transfers_detects_out_of_bounds_values():
    manager = Manager(Parameters())
    manager.set_transfer_limits(min_amount=-500.0, max_amount=5000.0)

    valid_transfer = _make_transfer(1500.0)
    valid_refund = _make_transfer(-200.0)
    boundary_min = _make_transfer(-500.0)
    boundary_max = _make_transfer(5000.0)
    below_min = _make_transfer(-500.01)
    above_max = _make_transfer(5000.01)

    manager.transfers = [
        valid_transfer,
        valid_refund,
        boundary_min,
        boundary_max,
        below_min,
        above_max,
    ]

    invalid_transfers = manager.validate_transfers()

    assert len(invalid_transfers) == 2
    assert below_min in invalid_transfers
    assert above_max in invalid_transfers
    assert valid_transfer not in invalid_transfers
    assert valid_refund not in invalid_transfers
    assert boundary_min not in invalid_transfers
    assert boundary_max not in invalid_transfers


def test_validate_transfers_returns_empty_list_when_all_valid():
    manager = Manager(Parameters())
    manager.set_transfer_limits(min_amount=-500.0, max_amount=5000.0)
    manager.transfers = [_make_transfer(100.0), _make_transfer(-50.0)]

    assert manager.validate_transfers() == []


def test_set_transfer_limits_raises_error_when_min_greater_than_max():
    manager = Manager(Parameters())
    with pytest.raises(ValueError):
        manager.set_transfer_limits(min_amount=5000.0, max_amount=-500.0)


def test_validate_transfers_raises_error_when_limits_not_configured():
    manager = Manager(Parameters())
    with pytest.raises(ValueError):
        manager.validate_transfers()