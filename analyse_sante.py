import duckdb
import pandas as pd

con = duckdb.connect(':memory:')

# Chargement des 3 tables
con.execute("CREATE TABLE depenses AS SELECT * FROM read_csv_auto('cns_financement.csv')")
con.execute("CREATE TABLE population AS SELECT * FROM read_csv_auto('population_france.csv')")
con.execute("CREATE TABLE pib AS SELECT * FROM read_csv_auto('pib_france.csv')")

# Vérification
print("Dépenses santé :")
print(con.execute("SELECT * FROM depenses LIMIT 3").fetchdf())

print("\nPopulation :")
print(con.execute("SELECT * FROM population LIMIT 3").fetchdf())

print("\nPIB :")
print(con.execute("SELECT * FROM pib LIMIT 3").fetchdf())

#Numero2
result = con.execute("""SELECT DISTINCT poste_code, poste_lib
FROM depenses
WHERE poste_niveau = 2
ORDER BY poste_code
""").fetchdf()
print("Numero:")
print(result)


#Évolution totale des dépenses 2010-2024
result = con.execute("""SELECT annee,
                        SUM(montants) AS total_depenses
                        FROM depenses
                        WHERE poste_niveau = 2 AND fin_lib = 'Tout financeur'
                        GROUP BY annee
                        ORDER BY annee ASC
""").fetchdf()
print("Évolution totale des dépenses 2010-2024:")
print(result)


#Dépenses public vs privé sur 14 ans
result = con.execute("""WITH base_public AS (SELECT annee,
                                             SUM(montants) AS total_depenses_public
                                             FROM depenses
                                             WHERE poste_code = 'p11000_niv2' AND fin_lib = 'Tout financeur'
                                             GROUP BY annee),
                     base_prive AS (SELECT annee,
                                  SUM(montants) AS total_depenses_prive
                                  FROM depenses
                                  WHERE poste_code = 'p12000_niv2' AND fin_lib = 'Tout financeur'
                                  GROUP BY annee)
                    SELECT bp.annee,
                           total_depenses_public,
                           total_depenses_prive
                           FROM base_public bp
                           INNER JOIN base_prive bpr ON bp.annee = bpr.annee
                           ORDER BY bp.annee ASC
""").fetchdf()
print("Dépenses public vs privé sur 14 ans:")
print(result)

#Part du privé dans les dépenses totales
result = con.execute("""WITH base_prive AS (SELECT annee,
                                            SUM(montants) AS total_depenses_prive
                                            FROM depenses
                                            WHERE poste_code = 'p12000_niv2' AND fin_lib = 'Tout financeur'
                                            GROUP BY annee),
                            montant_total AS (SELECT annee,
                                                     SUM(montants) AS total_depenses
                                                     FROM depenses
                                                     WHERE poste_niveau = 2 AND fin_lib = 'Tout financeur'
                                                     GROUP BY annee)
                            SELECT bpr.annee,
                                  ROUND((total_depenses_prive/total_depenses)*100,1)
                                FROM base_prive bpr
                                INNER JOIN montant_total mt ON bpr.annee = mt.annee
""").fetchdf()
print("Part du privé dans les dépenses totales:")
print(result)


#Qui finance le plus (État, Sécu, Ménages, OC)
result = con.execute(""" SELECT fin_lib,
                         SUM(montants) AS total_des_depenses
                         FROM depenses
                         WHERE fin_niveau = 1
                         GROUP BY fin_lib
                         ORDER BY SUM(montants) DESC
""").fetchdf()
print("Qui finance le plus (État, Sécu, Ménages, OC):")
print(result)


#Évolution de chaque financeur par année
result = con.execute("""SELECT annee,
                               fin_lib,
                               SUM(montants) AS total_des_depenses
                               FROM depenses
                               WHERE fin_niveau = 1
                               GROUP BY annee, fin_lib
                               ORDER BY annee ASC
""").fetchdf()
print("Évolution de chaque financeur par année:")
print(result)


#Spécialité qui a le plus progressé
result = con.execute("""WITH table_2024 AS (SELECT poste_lib,
                                                   SUM(montants) AS depenses_2024
                                                   FROM depenses
                                                   WHERE fin_lib = 'Tout financeur' AND poste_niveau = 2 AND annee = 2024
                                                   GROUP BY poste_lib),
                            table_2010 AS (SELECT poste_lib,
                                                  SUM(montants) AS depenses_2010
                                                  FROM depenses
                                                  WHERE fin_lib = 'Tout financeur' AND poste_niveau = 2 AND annee = 2010
                                                  GROUP BY poste_lib)
                                           SELECT t10.poste_lib,
                                           ROUND(((t24.depenses_2024 - t10.depenses_2010)/(t10.depenses_2010))*100,1) AS progression_pct
                                           FROM table_2024 t24
                                           INNER JOIN table_2010 t10 ON t24.poste_lib = t10.poste_lib
                                           ORDER BY progression_pct DESC
""").fetchdf()
print("Spécialité qui a le plus progressé:")
print(result)



#Part des médicaments non remboursables
result = con.execute("""WITH medicaments AS (SELECT poste_lib,
                                                    annee,
                                                    SUM (montants) AS medicaments_non_remboursables
                                                    FROM depenses
                                                    WHERE poste_niveau = 3 AND poste_lib = '---Médicaments non remboursables'
                                                    GROUP BY poste_lib, annee),
                              toutes_depenses AS (SELECT annee,
                                                         SUM(montants) AS total_medicaments
                                                         FROM depenses
                                                         WHERE poste_niveau = 2 AND fin_lib = 'Tout financeur'
                                                         GROUP BY annee)
                                                   SELECT m.poste_lib,
                                                          m.annee,
                                                          ROUND((m.medicaments_non_remboursables/td.total_medicaments)*100,1) AS part_medicaments_non_remboursables
                                                          FROM medicaments m
                                                          INNER JOIN toutes_depenses td ON m.annee = td.annee
                                                          ORDER BY m.annee ASC
""").fetchdf()
print("Part des médicaments non remboursables:")
print(result)

#Croissance annuelle par année
result = con.execute("""WITH base1 AS (SELECT annee,
                                              SUM(montants) AS total_depenses                                                                                                                                FROM depenses
                                              WHERE poste_niveau = 2 AND fin_lib = 'Tout financeur'
                                              GROUP BY annee),
                            base2 AS (SELECT annee,
                                             (LAG(total_depenses) OVER (ORDER BY annee)) AS depenses_annee_precedente
                                             FROM base1)
                             SELECT b1.annee, ((b1.total_depenses - b2.depenses_annee_precedente)/b2.depenses_annee_precedente*100) AS pourcentage_de_croissance
                             FROM base1 b1
                             INNER JOIN base2 b2 ON b1.annee = b2.annee
                             ORDER BY b1.annee ASC
""").fetchdf()
print("Croissance annuelle par année:")
print(result)


#Croissance annuelle par financeur
result = con.execute("""WITH base1 AS (SELECT annee,
                      fin_lib,
                     SUM(montants) AS total_depenses
                     FROM depenses
                     WHERE fin_niveau = 1
                     GROUP BY annee, fin_lib),
                     base2 AS (SELECT annee,
                     fin_lib,
                     (LAG(total_depenses) OVER (PARTITION BY fin_lib ORDER BY annee)) AS depenses_annee_precedente
                     FROM base1)
                     SELECT b1.annee, b2.fin_lib, ((b1.total_depenses - b2.depenses_annee_precedente)/b2.depenses_annee_precedente*100) AS pourcentage_de_croissance
                     FROM base1 b1
                     INNER JOIN base2 b2 ON b1.annee = b2.annee AND b1.fin_lib = b2.fin_lib
                     ORDER BY b1.annee ASC
""").fetchdf()
print("Croissance annuelle par financeur:")
print(result)
