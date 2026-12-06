# Évaluation du volet B

Protocole : docs/protocole_evaluation.md, section 4. Chaque tableau indique la date, le commit, le poste et l'ensemble.

## Choix du découpage et du seuil (développement, modèle de base, 16/11/2026, commit ef4f26d, poste de P4)

Développement corrigé par D14 : 40 questions, dont 32 répondables et 8 hors corpus.

| Découpage | Rappel de récupération | Abstention correcte | Faux refus |
|---|---|---|---|
| section | 0.844 | 1.0 | 0.094 |
| fenetre | 0.906 | 1.0 | 0.062 |
| paragraphe | 0.906 | 1.0 | 0.094 |

Découpage retenu : fenetre (règle : meilleur rappel ; section si écart < 0,02 ; fenetre et paragraphe à égalité, la commande de la fiche retient le premier maximum, voir D10).
Seuil : score maximal le plus bas d'une question répondable = 0.8503 ; seuil_score = 0.8403 ; questions hors corpus écartées par le seuil : 0 sur 8.

## Référence du modèle de base (développement)

| Indicateur | Valeur |
|---|---|
| Abstention correcte (8 hors corpus) | 1.0 |
| Faux refus (32 répondables) | 0.062 |
| Rappel de récupération | 0.906 |
| Précision des citations | 0.756 |
| Réponses avec citation invalide | 0 |
| Réponses converties en abstention (non sourcées) | 0 |
| Latence p50 / p95 (s) | 9.35 / 13.53 |
| Débit (tokens/s) | 21.6 |
| Mémoire maximale du serveur (Mo) | 8035.4 |

Une première mesure du 15/11 (poste de P1, #38) portait sur 30 questions de développement, avant la fusion des questions de P5 et la correction D14 ; elle est remplacée par celle-ci.

## Comparaison base / adapté v1 (développement, 28/11/2026, poste de P4)

Deux exécutions appariées sur les mêmes 40 questions de développement (32 répondables, 8 hors corpus), serveur unique avec l'adaptateur v1 chargé, échelle 0 (base) et échelle 1 (adapté).

| Indicateur | Base (échelle 0) | Adapté v1 (échelle 1) |
|---|---|---|
| Abstention correcte (8 hors corpus) | 1.0 | 1.0 |
| Faux refus (32 répondables) | 0.062 | **0.312** |
| Rappel de récupération | 0.906 | 0.906 |
| Précision des citations | 0.756 | 0.913 |
| Réponses avec citation invalide | 0 | 0 |
| Réponses converties en abstention (non sourcées) | 0 | 0 |
| Latence p50 / p95 (s) | 12.55 / 18.61 | 11.63 / 15.48 |
| Débit (tokens/s) | 19.3 | 17.2 |

Discordances : 8 refus nouveaux sur des questions répondables côté adapté (0 corrigé, 0 perdu/gagné côté hors corpus).

Lecture : l'adaptateur v1 améliore nettement la précision des citations (+0.157) mais introduit un refus de répondre sur 8 questions répondables supplémentaires (faux refus multiplié par 5), sans gain sur le rappel de récupération ni la latence. Exécutions : `artifacts/b1/runs/dev-base`, `artifacts/b1/runs/dev-adapte` (hors dépôt). Feuille d'annotation en aveugle préparée pour P1/P2 : `artifacts/b1/annotation/dev-v1/feuille.csv` (clé de correspondance gardée par P4).

## Évaluation finale sur le test scellé (28/11/2026, poste de P4)

Empreinte du test scellé vérifiée avant exécution (sha256 `b82a4dcf…`, conforme à `shared/eval/test_scelle.json`). Deux exécutions appariées sur les 40 questions de test (30 répondables, 10 hors corpus), même serveur avec l'adaptateur v1 chargé, échelle 0 (base) et échelle 1 (adapté).

| Indicateur | Base (échelle 0) | Adapté v1 (échelle 1) |
|---|---|---|
| Abstention correcte (10 hors corpus) | 1.0 | 1.0 |
| Faux refus (30 répondables) | 0.0 | 0.033 |
| Rappel de récupération | 1.0 | 1.0 |
| Précision des citations | 0.837 | 0.966 |
| Réponses avec citation invalide | 0 | 0 |
| Réponses converties en abstention (non sourcées) | 0 | 0 |
| Latence p50 / p95 (s) | 14.0 / 19.81 | 12.99 / 15.46 |
| Débit (tokens/s) | 17.1 | 16.6 |

Discordances : 1 refus nouveau sur une question répondable côté adapté (0 corrigé, 0 perdu/gagné côté hors corpus).

Lecture : sur le test, l'adaptateur v1 confirme le gain de précision des citations observé sur le développement (+0.129) avec un coût en faux refus très inférieur à celui mesuré sur le dev (1 cas contre 8 sur 32 répondables) ; le rappel de récupération et l'abstention restent parfaits dans les deux configurations. Exécutions : `C:\Users\prode\nlp_scelle\runs\test-base`, `C:\Users\prode\nlp_scelle\runs\test-adapte` (hors dépôt, poste de P4, détenteur du test scellé).

## Test scellé - résultats avant/après (06/12/2026, commit du tag b1-config-gelee, poste de P4)

Relecture humaine en aveugle des 40 réponses du test scellé par P1 et P2, grille exactitude/appui (`docs/protocole_evaluation.md`, section 4). 5 désaccords d'exactitude arbitrés conjointement par P1 et P2 : `test-011-Y`, `test-021-Y`, `test-027-Y`, `test-030-X`, `test-030-Y`. Agrégation : `b1/eval/agreger_annotation.py`.

| Indicateur | Base (échelle 0) | Adapté v1 (échelle 1) | Écart |
|---|---|---|---|
| Exactitude correcte / partielle / incorrecte (réponses notées, hors abstentions) | 26 / 2 / 2 sur 30 (86,7 % / 6,7 % / 6,7 %) | 26 / 2 / 1 sur 29 (89,7 % / 6,9 % / 3,4 %) | +3,0 pt correcte |
| Appui moyen des citations (sur 2) | 1.67 | 1.93 | +0.26 |
| Abstention correcte (10 hors corpus) | 1.0 | 1.0 | 0 |
| Faux refus (30 répondables) | 0.0 | 0.033 | +0.033 |
| Précision des citations (automatique) | 0.837 | 0.966 | +0.129 |
| Réponses avec citation invalide | 0 | 0 | 0 |
| Latence p50 / p95 (s) | 14.0 / 19.81 | 12.99 / 15.46 | -1.01 / -4.35 |
| Débit (tokens/s) | 17.1 | 16.6 | -0.5 |

Accord entre annotateurs : kappa 0.87 avant arbitrage, 5 désaccords arbitrés (tous dans le sens P2 plus indulgent que P1, cf. `C:\Users\prode\nlp_scelle\annotation\test-v1\feuille_test_consensus.csv`).
Comparaison appariée (réussite = réponse correcte sur les répondables, ou abstention correcte hors corpus) : adapté meilleur que base sur 3 questions, moins bon sur 3 ; test exact du signe p = 1.000.

Lecture : la relecture humaine confirme le gain d'appui des citations observé par la mesure automatique (+0.26 sur 2, cohérent avec +0.129 sur la précision automatique) et une exactitude légèrement supérieure côté adapté (89,7 % contre 86,7 % de réponses correctes), au prix d'une abstention supplémentaire sur une question répondable. Le test exact du signe ne détecte pas de différence significative entre les deux systèmes sur l'ensemble des 40 questions (p = 1.000, 3 améliorations contre 3 dégradations) : l'écart observé sur les indicateurs agrégés ne se traduit pas en avantage net question par question sur un échantillon de cette taille.

Limites : 40 questions, 12 familles ; annotateurs membres de l'équipe (P1, P2) ; une seule graine d'entraînement pour l'adaptateur v1 ; 5 désaccords sur 40 (kappa 0.87) ont nécessité un arbitrage, chacun en faveur d'une lecture plus indulgente de P2 sur des réponses incomplètes plutôt que fausses.
