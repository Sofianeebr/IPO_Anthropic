"""Valorisation d'Anthropic par les multiples de sociétés comparables (valeur d'entreprise / chiffre d'affaires)."""
from pathlib import Path

import pandas as pd

from comparaison import actions_rachetees
from donnees import charger_prospectus
from marche import charger_cours, chemin_cours

RACINE = Path(__file__).resolve().parents[1]
DATA = RACINE / "data"
PRIX_IPO = 83.0


def dernier_cours():
    return float(charger_cours(chemin_cours("ANT"))["Close"].iloc[-1])


def actions_diluees_au_prix(prix):
    """Base diluée du 424B4 (greenshoe comprise), rachat d'actions des options recalculé au prix donné."""
    d = charger_prospectus(DATA / "ipo_definitive.csv")
    brutes = d["dil_options_nettes"] + d["dil_options_rachat"]
    tresor = d["dil_options_rachat"] * PRIX_IPO  # ce que les salariés paient pour exercer
    nettes = brutes - actions_rachetees(brutes, tresor / brutes, prix)
    return (d["dil_actions_A_total"] + d["dil_actions_N_total"] + nettes + d["dil_rsu_total"]
            + d["actions_A_greenshoe"])


def tresorerie_nette():
    """Trésorerie après l'IPO moins dettes de location, en milliards (estimation : 30/09 + produit net)."""
    c = charger_prospectus(DATA / "consensus.csv")
    return c["tresorerie_30_09"] + c["produit_net_ipo"] - c["dettes_location"]


def multiple_implicite(prix, annee="2027"):
    """Valeur d'entreprise / chiffre d'affaires d'Anthropic à un prix donné."""
    c = charger_prospectus(DATA / "consensus.csv")
    ve = prix * actions_diluees_au_prix(prix) / 1e9 - tresorerie_nette()
    return ve / c[f"ant_ca_{annee}e"]


def tableau_pairs(chemin=DATA / "comparables.csv"):
    p = pd.read_csv(chemin).set_index("ticker")
    p["ve_ca_2026"] = p["valeur_entreprise_mds"] / p["ca_2026e_mds"]
    p["ve_ca_2027"] = p["valeur_entreprise_mds"] / p["ca_2027e_mds"]
    p["croissance_2027"] = p["ca_2027e_mds"] / p["ca_2026e_mds"] - 1
    return p


def prix_par_action(multiple, annee="2027"):
    """Prix par action implicite : (multiple x CA d'Anthropic + trésorerie nette) / actions diluées."""
    c = charger_prospectus(DATA / "consensus.csv")
    valeur = (multiple * c[f"ant_ca_{annee}e"] + tresorerie_nette()) * 1e9
    prix = valeur / actions_diluees_au_prix(PRIX_IPO)
    for _ in range(20):  # le nombre d'actions dépend un peu du prix (options) : on itère
        prix = valeur / actions_diluees_au_prix(prix)
    return prix


def valorisation_par_pairs():
    """Prix implicite selon le premier quartile, la médiane et le troisième quartile des pairs."""
    p = tableau_pairs()
    lignes = []
    for annee in ("2026", "2027"):
        for nom, q in (("1er quartile", 0.25), ("médiane", 0.5), ("3e quartile", 0.75)):
            m = p[f"ve_ca_{annee}"].quantile(q)
            lignes.append({"année": annee, "statistique": nom, "multiple": m, "prix": prix_par_action(m, annee)})
    return pd.DataFrame(lignes)


if __name__ == "__main__":
    print(tableau_pairs()[["societe", "ve_ca_2026", "ve_ca_2027", "croissance_2027"]].round(2))
    print(valorisation_par_pairs().round(1))
    for p in (PRIX_IPO, dernier_cours()):
        print(f"Prix {p:.2f} $ : VE/CA 2026 = {multiple_implicite(p, '2026'):.1f}, 2027 = {multiple_implicite(p, '2027'):.1f}")
    print("Trésorerie nette (Md$) :", round(tresorerie_nette(), 1))
