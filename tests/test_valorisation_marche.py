import pandas as pd
import pytest

from comparables import actions_diluees_au_prix, prix_par_action, multiple_implicite
from dcf import facteur_ca_implicite, prix_scenario, valeur_entreprise
from suivi import baisse_maximale
from ventes import calendrier, impact_prix, jours_pour_vendre


def test_actions_diluees_a_83_retrouve_le_424b4():
    assert actions_diluees_au_prix(83) == pytest.approx(18_284_587_873, abs=10)


def test_multiple_et_prix_sont_inverses():
    m = multiple_implicite(120, "2027")
    assert prix_par_action(m, "2027") == pytest.approx(120, rel=1e-4)


def test_valeur_entreprise_une_annee():
    # flux de 10 la première année, taux 10 %, croissance terminale 0 : 10/1,1 + (10/0,1)/1,1 = 100
    ve, _ = valeur_entreprise([100], [0.10], 0.10, g=0.0)
    assert ve == pytest.approx(100)


def test_scenarios_ordonnes_et_taux_fait_baisser_le_prix():
    assert prix_scenario("prudent")["prix"] < prix_scenario("central")["prix"] < prix_scenario("haussier")["prix"]
    assert prix_scenario("central", 0.13)["prix"] < prix_scenario("central", 0.11)["prix"]


def test_dcf_inverse_retrouve_le_prix():
    f = facteur_ca_implicite(100)
    assert prix_scenario("central", facteur_ca=f)["prix"] == pytest.approx(100, rel=1e-3)


def test_impact_racine_carree():
    assert impact_prix(400, 100, 0.05) == pytest.approx(0.10)
    assert jours_pour_vendre(100, 100, 0.10) == pytest.approx(10)


def test_calendrier_424b4():
    c = calendrier()
    assert len(c) == 23
    assert c["actions_millions"].sum() == 15584


def test_baisse_maximale():
    assert baisse_maximale(pd.Series([100, 120, 90, 130])) == pytest.approx(-0.25)
