import pytest

from src.manager import Manager
from src.models import Parameters


def test_bez_limitow_wszystko_poprawne():
    manager = Manager(Parameters())
    manager.transfers[0].amount_pln = 1000000.0
    assert manager.validate_transfers() == []


def test_przelewy_poza_limitami():
    manager = Manager(Parameters())
    manager.set_transfer_limits(100.0, 3000.0)
    assert manager.validate_transfers() == []

    manager.transfers[0].amount_pln = 50.0
    manager.transfers[1].amount_pln = 5000.0
    bledne = manager.validate_transfers()
    assert len(bledne) == 2
    assert manager.transfers[0] in bledne
    assert manager.transfers[1] in bledne
    assert manager.transfers[2] not in bledne


def test_wartosci_graniczne_sa_poprawne():
    manager = Manager(Parameters())
    manager.set_transfer_limits(100.0, 3000.0)
    manager.transfers[0].amount_pln = 100.0
    manager.transfers[1].amount_pln = 3000.0
    assert manager.validate_transfers() == []

    manager.transfers[2].amount_pln = 99.99
    assert manager.validate_transfers() == [manager.transfers[2]]


def test_zwroty_ujemne_kwoty():
    manager = Manager(Parameters())
    manager.set_transfer_limits(-500.0, 3000.0)
    manager.transfers[0].amount_pln = -200.0
    assert manager.validate_transfers() == []

    manager.transfers[0].amount_pln = -600.0
    assert manager.validate_transfers() == [manager.transfers[0]]


def test_zle_limity():
    manager = Manager(Parameters())
    with pytest.raises(ValueError):
        manager.set_transfer_limits(3000.0, 100.0)
