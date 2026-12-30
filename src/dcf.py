"""Valorisation par les flux de trésorerie actualisés (DCF), par scénarios, et DCF inversé.

Valeur au 31/12/2026 = somme des flux disponibles 2027-2036 actualisés + valeur terminale actualisée
+ trésorerie nette. Les flux sont supposés nets du coût de la rémunération en actions.
"""
from pathlib import Path

import pandas as pd

from comparables import actions_diluees_au_prix, tresorerie_nette
from donnees import charger_prospectus

RACINE = Path(__file__).resolve().parents[1]
DATA = RACINE / "data"
PRIME_RISQUE = 0.045
BETA = 1.5  # bêta retenu : celui observé sur 27 séances (1,19) est trop imprécis
CROISSANCE_TERMINALE = 0.04
PROBABILITES = {"prudent": 0.25, "central": 0.50, "haussier": 0.25}


def cout_du_capital(beta=BETA, prime=PRIME_RISQUE):
    """MEDAF : taux sans risque + bêta x prime de risque. Pas de dette significative, donc CMPC = coût des fonds propres."""
    taux = charger_prospectus(DATA / "consensus.csv")["taux_10_ans"]
    return taux + beta * prime


def hypotheses(scenario):
    h = pd.read_csv(DATA / "hypotheses_dcf.csv")
    return h[h["scenario"] == scenario].set_index("annee")


def valeur_entreprise(chiffres_affaires, marges, taux, g=CROISSANCE_TERMINALE):
    """Valeur d'entreprise et part apportée par la valeur terminale."""
    flux = [ca * m for ca, m in zip(chiffres_affaires, marges)]
    actualises = sum(f / (1 + taux) ** (t + 1) for t, f in enumerate(flux))
    terminale = flux[-1] * (1 + g) / (taux - g) / (1 + taux) ** len(flux)
    return actualises + terminale, terminale / (actualises + terminale)


def prix_scenario(scenario, taux=None, g=CROISSANCE_TERMINALE, facteur_ca=1.0, marge_finale=None):
    """Valeur par action d'un scénario. facteur_ca et marge_finale servent aux sensibilités."""
    taux = taux or cout_du_capital()
    h = hypotheses(scenario)
    ca = h["chiffre_affaires_mds"] * facteur_ca
    marges = h["marge_flux_disponible"].copy()
    if marge_finale is not None:
        positives = marges > 0
        marges[positives] = marges[positives] * marge_finale / marges.iloc[-1]
    ve, part_terminale = valeur_entreprise(ca, marges, taux, g)
    valeur = (ve + tresorerie_nette()) * 1e9
    prix = valeur / actions_diluees_au_prix(83.0)
    for _ in range(20):
        prix = valeur / actions_diluees_au_prix(max(prix, 1.0))
    return {"prix": prix, "valeur_entreprise_mds": ve, "part_valeur_terminale": part_terminale}


def prix_pondere(taux=None):
    return sum(p * prix_scenario(s, taux)["prix"] for s, p in PROBABILITES.items())


def facteur_ca_implicite(prix_cible, scenario="central", taux=None):
    """DCF inversé : par combien multiplier le CA du scénario pour retrouver un prix donné (dichotomie)."""
    bas, haut = 0.01, 10.0
    for _ in range(60):
        milieu = (bas + haut) / 2
        if prix_scenario(scenario, taux, facteur_ca=milieu)["prix"] < prix_cible:
            bas = milieu
        else:
            haut = milieu
    return milieu


def sensibilite(scenario="central", taux=(0.10, 0.11, 0.12, 0.13, 0.14), marges=(0.20, 0.25, 0.29, 0.35, 0.40)):
    """Tableau prix par action : lignes = coût du capital, colonnes = marge de flux disponible en 2036."""
    return pd.DataFrame(
        [[prix_scenario(scenario, t, marge_finale=m)["prix"] for m in marges] for t in taux],
        index=pd.Index(taux, name="cout_du_capital"), columns=pd.Index(marges, name="marge_finale"),
    )


if __name__ == "__main__":
    from comparables import dernier_cours

    print("Coût du capital :", round(cout_du_capital(), 4))
    for s in PROBABILITES:
        r = prix_scenario(s)
        flux = hypotheses(s)["chiffre_affaires_mds"] * hypotheses(s)["marge_flux_disponible"]
        print(s, {k: round(v, 2) for k, v in r.items()}, "cumul flux négatifs :", round(flux[flux < 0].sum()))
    print("Prix pondéré :", round(prix_pondere(), 1))
    for p in (83.0, dernier_cours()):
        f = facteur_ca_implicite(p)
        print(f"Prix {p:.0f} : CA central x {f:.2f}, soit {f * 620:.0f} Md$ en 2031 et {f * 1080:.0f} Md$ en 2036")
    print(sensibilite().round(0))
