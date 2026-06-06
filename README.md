# Analyse_Depenses_Sante
Analyse des dépenses de santé en France 2010-2024 avec DuckDB,SQL,Power BI

Analyse des Dépenses de Santé en France (2010-2024)

1. Contexte du projet
Entre 2010 et 2024, les dépenses de santé en France ont connu une transformation profonde, accélérée par la crise du COVID-19. Ce projet analyse l'évolution des dépenses par poste de soins et par financeur (État, Sécurité Sociale, Ménages, Organismes Complémentaires) à partir des données officielles de la DREES.

Objectifs:
1.Comprendre qui finance le système de santé français et dans quelles proportions.
2.Savoir quelles sont les spécialités qui ont le plus progressé sur 14 ans.
3.Quel a été l’impact de la crise du COVID sur le financement public?

2. Stack technique
Python, DuckDB : Chargement, exploration et requêtes SQL analytiques
SQL :  CTEs, window functions (LAG, PARTITION BY), agrégations
Power BI : Dashboard interactif 3 pages avec DAX et modèle en étoile


3. Dataset
* Source : DREES — Comptes de la Santé
* Fichier principal : cns_financement.csv
* Période : 2010 – 2024
* Variables clés : annee, poste_lib, poste_niveau, fin_lib, fin_niveau, montants
* Règle importante : poste_niveau = 2 utilisé pour éviter les doubles comptages
Fichiers complémentaires :
* population_france.csv — évolution démographique
* pib_france.csv — PIB France pour mise en perspective


4. Résultats principaux
Progression totale des dépenses 2010-2024 : +49% Pic de dépenses : 2021 (post-COVID)
Part financée par la Sécurité Sociale : 76%
Spécialité la plus dynamique : Dispositifs médicaux (+75,1%)
Spécialité la moins dynamique : Médicaments en ambulatoire (+9,1%)


5. Insights & Analyse Business
=> Une croissance structurelle accélérée par le COVID Les dépenses de santé ont progressé de +49% entre 2010 et 2024, avec un bond majeur après 2021. Cette hausse reflète à la fois le vieillissement de la population et les investissements liés à la crise sanitaire.

=>La Sécurité Sociale, pilier incontournable mais sous pression 76% des dépenses sont financées par la Sécurité Sociale — un niveau stable sur 14 ans. Cependant, en période de crise, l'État se substitue partiellement à la Sécu : son intervention a bondi de +39% en 2020 avant de retomber dès 2022. Cela soulève des questions sur la pérennité du financement public en cas de crise répétée.

=> Les dispositifs médicaux, la réforme la plus impactante Avec +75,1% de progression entre 2010 et 2024, les dispositifs médicaux sont la spécialité qui a le plus évolué — bien au-dessus de la moyenne (+49%). Cela traduit une meilleure prise en charge et un accès élargi aux équipements de santé.

=> Les médicaments ambulatoires : un succès de politique publique À seulement +9,1%, les médicaments en ambulatoire affichent la progression la plus faible. Loin d'être un signal négatif, cela reflète l'efficacité des politiques de maîtrise des prescriptions, du développement des génériques et des campagnes de sensibilisation aux antibiotiques.
