# L'action depuis l'introduction et les ventes à venir

Données du 19/11/2026 au 29/12/2026 (27 séances). Code : `src/suivi.py`, `src/ventes.py`.

## 1. Le parcours

| | Valeur |
|---|---|
| Prix d'IPO | 83 $ |
| Clôture du 1er jour | 97,17 $ |
| Plus bas de clôture | 81,91 $ le 24/11 (sous le prix d'IPO) |
| Clôture du 29/12 | 150,34 $ (**+81 %** sur le prix d'IPO) |
| Volatilité annualisée | 101 % (Nasdaq 100 : 39 %) |
| Bêta face au Nasdaq 100 | 1,19, erreur type 0,47 |
| Volume quotidien moyen (20 séances) | 161 millions d'actions |

Faits marquants : greenshoe exercée en totalité le 20/11 (offre totale de 1 127 millions d'actions), fin de la période de silence des banques le 14/12 avec de nombreuses recommandations à l'achat, premier déblocage le 15/12, entrée dans le Nasdaq 100 le 21/12 (achats des fonds indiciels, volume de 566 millions d'actions le 18/12).

Un bêta avec une erreur type de 0,47 signifie que la vraie valeur peut raisonnablement se situer entre environ 0,3 et 2,1. Il faudra au moins un an de cours pour l'estimer correctement.

## 2. Le déblocage du 15/12 : une étude d'événement

On compare le rendement de l'action à celui du Nasdaq 100 autour de la date (rendement anormal) :

| Fenêtre | Rendement anormal cumulé |
|---|---|
| 5 séances avant | +8,3 % |
| Jour du déblocage (303 millions d'actions) | +5,7 % |
| 5 séances après | +1,0 % |

Le cours n'a pas baissé. Cela ne prouve pas que les déblocages sont sans effet : la volatilité quotidienne (6,4 %) est plus grande que l'effet recherché, et l'annonce de l'entrée dans le Nasdaq 100 a créé une demande au même moment. De plus, la date était connue depuis l'IPO et pouvait déjà être intégrée dans les cours.

## 3. Calendrier mis à jour

Le prospectus définitif prévoit 23 tranches (environ 15,6 milliards d'actions au maximum), dans `data/calendrier_deblocage.csv`.

## 4. Simulation de l'impact d'une vente

**Modèle de la racine carrée** : baisse estimée = volatilité quotidienne x racine(actions vendues / volume quotidien). « Débloqué » ne veut pas dire « vendu » : on suppose ici que 25 % de chaque tranche est vendue.

| Échéance | Actions débloquées | Vendues (25 %) | Séances à 10 % du volume | Impact estimé |
|---|---|---|---|---|
| 05/01/2027 | 303 M | 76 M | 5 | -4 % |
| 19/01/2027 | 354 M | 89 M | 5 | -5 % |
| Résultats annuels 2026 (fin février) | 1 769 M | 442 M | 27 | -11 % |
| Fin du lock-up de 180 jours (mai) | 3 036 M | 759 M | 47 | -14 % |

**Limites.** Le modèle est conçu pour un ordre exécuté par un seul vendeur, pas pour des milliers de détenteurs. Il ignore la demande nouvelle (indices, bonne nouvelle) et le fait que les dates sont anticipées. Il donne un ordre de grandeur de la pression vendeuse, pas une prévision de cours. La date de mai est celle à surveiller : la tranche est la plus grosse et Google pourra aussi enregistrer ses actions du placement privé.
