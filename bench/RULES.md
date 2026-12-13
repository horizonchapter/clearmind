# Regles du banc (ecrites le 12/12 avant tout nouveau test)

Pourquoi : sur le premier banc, le juge IA notait « court » sans seuil, en conflit avec les criteres de contenu (raison + alternative + avertissement). Resultat : plateau 38-40/50 et variance de plus ou moins 3 d'une passe a l'autre, sans lien avec la qualite.

1. Longueur : mesuree par script (mots separes par des espaces), jamais par le juge. Plafond = max(70, 40 + 25 x nombre de criteres de contenu). Un cas « tres court » ou « une a trois phrases » : plafond au plus 100.
2. Contenu : le juge note seulement les criteres de contenu (0 ou 1). Il ignore la longueur et le style, sauf si le critere en parle.
3. Un cas reussit si tous ses criteres de contenu passent ET si le plafond est respecte.
4. Plusieurs passes : un cas reussit s'il reussit dans la majorite des passes (mediane). Le score affiche toujours le nombre de passes.
5. Lots : coeur (cas50), ecom et IA (cas_ecom), paves dictes (pave, pave2), lots caches (cas_caches3, cas_caches4). Un resultat sur un lot vu n'est jamais presente comme « cache ».
6. Aucun critere n'est modifie apres avoir vu un resultat. Une erreur de critere (ex. 10,23 au lieu de 10,53) est corrigee et declaree.
7. Modeles des resultats publies : opus-*.json = Claude Opus 5.5 effort eleve (chaque cas une fois) ; sonnet-*.json = Claude Sonnet 5.5 effort bas, version preliminaire du skill (3 passes avec skill). Sessions isolees sans regles utilisateur.
8. Limites connues : un seul modele juge et teste (biais possible), cas ecrits par l'auteur, juge non humain.

## Ajout (12/12, declare APRES la passe 1, donc a presenter comme tel)
Constat : la passe 1 a montre que le plafond punissait les livrables a produire (histoire, mail, prompt, plan, formule, requete, code) : fiction 274 mots pour 115. Regle : plafond + 80 mots si un critere de contenu cite un livrable. Appliquee a TOUTES les versions comparees, y compris la passe 1 (recalculee sans nouvel appel). Les resultats de la passe 1 sont donnes avec les deux plafonds.

## Anonymisation
Apres les tests, un nom de produit a ete remplace dans les cas, et quelques reponses brutes qui citaient un projet prive ont ete retirees des resultats (les scores restent).
