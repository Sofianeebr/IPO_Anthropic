"""Simulation de l'impact des ventes futures (déblocages du lock-up) sur le cours.

Modèle de la racine carrée, utilisé en pratique pour les gros ordres :
    baisse de prix = Y x volatilité quotidienne x racine(actions vendues / volume quotidien moyen)
Y est une constante proche de 1. C'est un ordre de grandeur, pas une prévision.
"""
from pathlib import Path

import numpy as np
import pandas as pd

RACINE = Path(__file__).resolve().parents[1]


def impact_prix(actions, volume_jour, volatilite_jour, y=1.0):
    """Baisse relative estimée du cours (0,10 = 10 %)."""
    return y * volatilite_jour * np.sqrt(actions / volume_jour)


def jours_pour_vendre(actions, volume_jour, participation=0.10):
    """Nombre de séances pour écouler la vente sans dépasser une part donnée du volume quotidien."""
    return actions / (participation * volume_jour)


def calendrier(chemin=RACINE / "data" / "calendrier_deblocage.csv"):
    """Tranches du lock-up (424B4), sans la ligne du placement privé."""
    c = pd.read_csv(chemin, parse_dates=["date_estimee"])
    return c[~c["evenement"].str.startswith("Placement privé")].sort_values("date_estimee").reset_index(drop=True)


def simulation(part_vendue, volume_jour, volatilite_jour, y=1.0, apres="2026-12-29"):
    """Pour chaque tranche à venir : actions réellement vendues, durée de vente et impact estimé."""
    c = calendrier()
    c = c[c["date_estimee"] > pd.Timestamp(apres)].copy()
    c["actions_vendues_millions"] = c["actions_millions"] * part_vendue
    q = c["actions_vendues_millions"] * 1e6
    c["seances_pour_vendre"] = jours_pour_vendre(q, volume_jour)
    c["impact"] = impact_prix(q, volume_jour, volatilite_jour, y)
    return c[["evenement", "date_estimee", "actions_millions", "actions_vendues_millions", "seances_pour_vendre", "impact"]]


if __name__ == "__main__":
    from marche import charger_cours, chemin_cours
    from suivi import rendements, volume_moyen

    v = volume_moyen(charger_cours(chemin_cours("ANT")))
    s = rendements("ANT").std()
    print(simulation(0.25, v, s).head(8).to_string(index=False))
