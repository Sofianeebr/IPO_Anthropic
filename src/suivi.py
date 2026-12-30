"""Suivi de l'action ANT depuis la cotation : rendement, volatilité, bêta, liquidité, réaction aux déblocages."""
from pathlib import Path

import numpy as np
import pandas as pd

from marche import charger_cours, chemin_cours, rendement

RACINE = Path(__file__).resolve().parents[1]
SEANCES_PAR_AN = 252


def rendements(ticker):
    """Rendements quotidiens des cours de clôture."""
    return charger_cours(chemin_cours(ticker))["Close"].pct_change().dropna()


def volatilite_annualisee(r):
    return r.std() * np.sqrt(SEANCES_PAR_AN)


def beta(r_titre, r_marche):
    """Bêta par régression linéaire, avec son erreur type (indique la fiabilité de l'estimation)."""
    x, y = r_marche.align(r_titre, join="inner")[0], r_titre.align(r_marche, join="inner")[0]
    pente, constante = np.polyfit(x, y, 1)
    residus = y - (pente * x + constante)
    erreur_type = np.sqrt((residus**2).sum() / (len(x) - 2) / ((x - x.mean()) ** 2).sum())
    return pente, erreur_type


def volume_moyen(cours, seances=20):
    """Volume quotidien moyen sur les dernières séances (le premier jour n'est pas représentatif)."""
    return cours["Volume"].iloc[1:].tail(seances).mean()


def baisse_maximale(prix):
    """Plus forte baisse depuis un sommet (max drawdown), en clôture."""
    return (prix / prix.cummax() - 1).min()


def rendement_anormal(r_titre, r_marche, date, avant=5, apres=5, beta_titre=1.0):
    """Étude d'événement : somme des rendements du titre moins bêta x marché autour d'une date."""
    anormal = (r_titre - beta_titre * r_marche).dropna()
    i = anormal.index.get_loc(pd.Timestamp(date))
    return {
        "avant": anormal.iloc[max(i - avant, 0): i].sum(),
        "jour": anormal.iloc[i],
        "apres": anormal.iloc[i + 1: i + 1 + apres].sum(),
    }


def resume(prix_ipo=83.0):
    cours = charger_cours(chemin_cours("ANT"))
    r, m = rendements("ANT"), rendements("QQQ")
    b, se = beta(r, m)
    dernier = cours["Close"].iloc[-1]
    return {
        "date": cours.index[-1].date(),
        "seances": len(cours),
        "cloture": dernier,
        "depuis_ipo": rendement(prix_ipo, dernier),
        "depuis_cloture_j1": rendement(cours["Close"].iloc[0], dernier),
        "volatilite": volatilite_annualisee(r),
        "volatilite_jour": r.std(),
        "volatilite_qqq": volatilite_annualisee(m),
        "beta": b,
        "beta_erreur_type": se,
        "volume_moyen_20j": volume_moyen(cours),
        "baisse_maximale": baisse_maximale(cours["Close"]),
    }


if __name__ == "__main__":
    for cle, valeur in resume().items():
        print(cle, ":", valeur)
    print("Autour du 15/12 :", rendement_anormal(rendements("ANT"), rendements("QQQ"), "2026-12-15"))
