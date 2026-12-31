# Projet — Bilan énergétique du silicium soumis à une impulsion laser

## Problématique
Une impulsion laser fournit-elle une énergie absorbée suffisante pour chauffer un échantillon de silicium jusqu'à sa température de fusion et provoquer sa fusion dans le cadre d'un modèle simplifié ?

## Objectifs
- Calculer l'énergie incidente et l'énergie absorbée.
- Calculer l'énergie nécessaire au chauffage et à la fusion.
- Comparer les énergies et décider si la fusion est atteinte dans le modèle.

## Modèle physique
- E_inc = P × Δt
- E_abs = (1 − R) × E_inc
- m = ρ × S × e
- Q_chauffage = m × cp × (Tf − T0)
- Q_fusion = m × Lf
- Q_tot = Q_chauffage + Q_fusion
- Fusion atteinte si E_abs ≥ Q_tot.

## Hypothèses simplificatrices
Puissance et réflectivité constantes ; transmission et pertes thermiques négligées ; énergie absorbée uniformément répartie dans la couche chauffée ; capacité thermique massique constante.

## Données indicatives
ρ = 2330 kg/m³ ; cp = 700 J/(kg·K) ; T0 = 300 K ; Tf = 1687 K ; Lf = 1.8 × 10⁶ J/kg.
Les propriétés thermiques réelles peuvent varier avec la température ; les valeurs constantes sont utilisées ici pour un modèle pédagogique.

## Organisation
- `projet_laser_silicium.py` : classes et calculs physiques.
- `test_projet.py` : tests automatiques avec pytest.
- `README.md` : présentation et instructions.
- `Rapport_Projet.pdf` : rapport synthétique.

## Exécution
Dans le terminal, depuis ce dossier :
`python projet_laser_silicium.py`

Pour les tests :
`python -m pytest -v`

Si pytest n'est pas installé :
`python -m pip install pytest`

## Exemple numérique
P = 10 W ; Δt = 0.01 s ; S = 10⁻⁶ m² ; e = 10⁻⁵ m ; R = 0.30.
E_inc = 0.1 J ; E_abs = 0.07 J ; m = 2.33 × 10⁻⁸ kg ; Q_tot ≈ 0.06456197 J.
La fusion est atteinte selon les hypothèses du modèle.

## Limites
Le programme ne modélise pas les gradients de température, les pertes thermiques, la variation des propriétés avec la température ni la formation éventuelle d'un plasma. Il s'agit d'un bilan énergétique simplifié.
