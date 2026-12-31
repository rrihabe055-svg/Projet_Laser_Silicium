import pytest
from projet_laser_silicium import Laser, Silicium, BilanEnergetique


def systeme_exemple():
    return Laser(10, 0.01), Silicium(1e-6, 1e-5, 0.30)


def test_energie_incidente():
    assert Laser(10, 0.01).energie_incidente() == pytest.approx(0.1)


def test_energie_absorbee():
    _, si = systeme_exemple()
    assert si.energie_absorbee(0.1) == pytest.approx(0.07)


def test_masse():
    _, si = systeme_exemple()
    assert si.masse() == pytest.approx(2.33e-8)


def test_energie_totale():
    _, si = systeme_exemple()
    assert si.energie_totale() == pytest.approx(0.06456197, abs=1e-8)


def test_fusion_atteinte():
    laser, si = systeme_exemple()
    assert BilanEnergetique(laser, si).verifier_fusion() is True


def test_reflectivite_invalide():
    with pytest.raises(ValueError):
        Silicium(1e-6, 1e-5, 1.2)


def test_puissance_invalide():
    with pytest.raises(ValueError):
        Laser(0, 0.01)
