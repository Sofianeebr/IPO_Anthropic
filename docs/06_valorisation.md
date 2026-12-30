# Combien vaut Anthropic ? Comparables et flux de trésorerie actualisés

Données au 29/12/2026. Code : `src/comparables.py`, `src/dcf.py`. Données : `data/comparables.csv`, `data/consensus.csv`, `data/hypotheses_dcf.csv`.

## 1. Point de départ : ce que coûte l'action

| Prix | Capitalisation diluée | Valeur d'entreprise / CA 2026 attendu (53,8 Md$) | / CA 2027 attendu (133,6 Md$) |
|---|---|---|---|
| 83 $ (IPO) | 1 518 Md$ | 23,6 x | 9,5 x |
| 150,34 $ (29/12) | environ 2 750 Md$ | 46,6 x | 18,8 x |

La **valeur d'entreprise** retire la trésorerie nette (environ 246 Md$ après l'IPO) de la capitalisation : c'est le prix de l'activité seule. Les chiffres d'affaires 2026 et 2027 sont le consensus des analystes, pas des résultats publiés.

## 2. Méthode des comparables

Aucune société cotée ne ressemble vraiment à Anthropic. L'échantillon mélange des géants (Nvidia, Microsoft, Alphabet, Amazon, Meta), des éditeurs de logiciels en forte croissance (Palantir, Snowflake, CrowdStrike, Datadog, Cloudflare) et SpaceX.

| Multiple appliqué à Anthropic | 1er quartile | Médiane | 3e quartile |
|---|---|---|---|
| VE / CA 2026 | 7,6 x soit 36 $ | 14,6 x soit 57 $ | 42,8 x soit 139 $ |
| VE / CA 2027 | 5,7 x soit 56 $ | 11,1 x soit 94 $ | 23,2 x soit 183 $ |

**Lecture.** La fourchette est très large : la méthode ne donne pas un prix, elle situe le débat. Les multiples 2026 pénalisent Anthropic, dont le CA devrait être multiplié par 2,5 en 2027, bien plus vite que les pairs (médiane d'environ 28 %). La colonne 2027 est la plus pertinente des deux. Le prix de marché (150 $) se situe entre la médiane et le 3e quartile.

## 3. Flux de trésorerie actualisés (DCF)

**Principe.** Une société vaut la somme de ses flux de trésorerie disponibles futurs, ramenés à aujourd'hui. Il faut trois choses : des flux, un taux et une valeur terminale (ce que vaut la société après la dernière année prévue).

**Coût du capital : 11,8 %** = taux à 10 ans (5,06 %) + bêta (1,5) x prime de risque (4,5 %). Le bêta observé depuis la cotation (1,19) repose sur 26 rendements et reste trop imprécis (erreur type 0,47) : on retient 1,5.

**Trois scénarios**, construits pour ce projet et calés sur les ordres de grandeur publiés par les analystes (2028 entre 273 et 281 Md$ de CA, flux disponibles négatifs en 2027 et 2028) :

| | Prudent | Central | Haussier |
|---|---|---|---|
| CA 2027 | 100 Md$ | 134 Md$ | 160 Md$ |
| CA 2031 | 300 Md$ | 620 Md$ | 1 100 Md$ |
| CA 2036 | 475 Md$ | 1 080 Md$ | 2 250 Md$ |
| Marge de flux disponible 2036 | 22 % | 29 % | 35 % |
| Flux négatifs cumulés | 120 Md$ | 100 Md$ | 86 Md$ |
| **Valeur par action** | **43 $** | **115 $** | **277 $** |
| Part venant de la valeur terminale | 85 % | 73 % | 71 % |

Avec des probabilités de 25 %, 50 % et 25 % : **138 $ par action**. Les flux négatifs sont couverts par la trésorerie disponible.

## 4. DCF inversé : qu'est ce que le marché suppose ?

Au lieu de calculer un prix à partir d'hypothèses, on cherche les hypothèses qui justifient un prix. À marges inchangées :

| Prix | CA nécessaire en 2031 | CA nécessaire en 2036 |
|---|---|---|
| 83 $ (IPO) | environ 420 Md$ | environ 740 Md$ |
| 150 $ (marché) | environ 830 Md$ | environ 1 450 Md$ |

Pour comparaison, le CA des 12 derniers mois à fin septembre 2026 était de 35,3 Md$.

## 5. Sensibilité du scénario central (prix par action)

| Coût du capital \ marge 2036 | 20 % | 25 % | 29 % | 35 % | 40 % |
|---|---|---|---|---|---|
| 10 % | 112 | 138 | 159 | 190 | 216 |
| 11 % | 94 | 115 | 132 | 157 | 179 |
| 12 % | 80 | 98 | 112 | 133 | 151 |
| 13 % | 69 | 85 | 97 | 115 | 130 |
| 14 % | 61 | 74 | 85 | 100 | 113 |

## 6. Limites

* Plus de 70 % de la valeur vient de la valeur terminale, c'est à dire d'années que personne ne sait prévoir.
* Les probabilités des scénarios sont un choix, pas une mesure.
* La rémunération en actions est supposée déduite dans la marge ; la dilution future n'est pas modélisée en plus.
* Les engagements de calcul (900,9 Md$) rendent le scénario prudent plus dangereux qu'il n'y paraît : les coûts seraient dus même si le CA n'arrivait pas.
