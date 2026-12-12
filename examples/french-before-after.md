# Before and after: a dictated message

Same model, same message, with and without ClearMind. Real outputs from the test run (not edited).

## The message (voice dictation, French)

> ok je te balance tout en vrac là, hier j'ai vu mon client il veut la maquette pour vendredi, enfin pour le 18, non le 19 pardon, il a dit 450 euros pour la page d'accueil, pas 540 hein 450. Je dois aussi relancer l'autre client qui a pas payé la facture de 800 euros depuis 5 semaines, je veux un message ferme mais pas menaçant. Ensuite j'ai une idée de nouveau projet, une app de recettes, mais bon c'est juste une idée on verra plus tard. Et ma voiture elle fait un bruit bizarre au freinage je sais pas si je dois m'inquiéter. Ah oui et je me demande si je dois facturer la TVA mais je suis en micro-entreprise donc je pense que non mais j'en suis pas sûr. Bref aide-moi à organiser tout ça

## Without the skill (420 words)

```
# Ton organisation

## 🔴 Urgent (cette semaine)
1. **Maquette page d'accueil, 450 € (pas 540)**
   - ⚠️ Vendredi tombe le **18**, et le 19 est un **samedi**. Confirme par un petit message au client : « Je te livre la maquette le vendredi 18, ça te va ? » (ou le 19 s'il tient vraiment à cette date).
   - Si ce n'est pas déjà fait, envoie-lui un récap écrit : livrable, prix 450 €, date.
2. **Relance de la facture de 800 €** (impayée depuis 5 semaines), message ci-dessous.
3. **Voiture** : fais vérifier les freins rapidement, cette semaine si possible. Un bruit au freinage vient souvent de plaquettes usées, mais ça peut devenir dangereux et plus cher si tu attends. Va au garage tout de suite si le bruit ressemble à du grincement métallique ou du raclement, si la pédale vibre, si la voiture freine moins bien ou si un voyant s'allume.

## 🟡 À vérifier
4. **TVA** : en micro-entreprise, tu es normalement en **franchise en base de TVA**, donc tu ne factures pas de TVA, tant que tu restes sous les seuils de chiffre d'affaires. Tes factures doivent indiquer : **« TVA non applicable, art. 293 B du CGI »**. Vérifie tes seuils actuels sur impots.gouv.fr ou auprès de ton espace pro, surtout si ton CA approche du plafond.

## 🟢 Plus tard
5. **App de recettes** : note l'idée dans un fichier ou une app de notes (« Idées projets ») et n'y touche pas avant janvier. Quand tu y reviendras, tu pourras la cadrer : public visé, ce qui la différencie, version minimale.

## ✉️ Message de relance (à adapter)

> Bonjour [Prénom],
>
> Sauf erreur de ma part, la facture n° [XXX] du [date], d'un montant de 800 €, n'a toujours pas été réglée à ce jour, soit plus de 5 semaines après son émission.
>
> Pourriez-vous procéder au règlement d'ici le [date, par ex. dans 7 jours] ? Si le paiement a déjà été e
[... cut for length ...]
```

## With ClearMind (334 words, pre-release build)

```
1. Maquette : j'ai retenu le 19, ta dernière version. Mais le 19 décembre 2026 est un samedi, le vendredi est le 18. Je garde le 19 par défaut : confirme la date exacte au client.

2. Prix : 450 € pour la page d'accueil, pas 540. Mets ce montant sur le devis et fais-le valider par écrit.

3. Relance de la facture de 800 € : message ci-dessous.

```
Objet : Facture [n°] impayée (800 €)

Bonjour [Prénom],

Sauf erreur de ma part, la facture [n°] du [date], d'un montant de 800 €, est impayée depuis son échéance du [date d'échéance], soit 5 semaines.

Merci de procéder au règlement par virement d'ici le [date, par défaut dans 7 jours]. Si le paiement est déjà parti, indiquez-moi la date pour que je vérifie. Si un point bloque, dites-le-moi cette semaine pour que nous trouvions une solution.

Cordialement,
[Nom]
```

Remplis les [crochets]. J'ai supposé un délai de 7 jours.

4. App de recettes : idée parquée. Reprends-la après le 19.

5. Freins : fais-les contrôler cette semaine, sans attendre. Arrête de rouler et appelle un garage si la pédale est molle, si la voiture tire d'un côté, si ça frotte fort ou si un voyant s'allume.

6. TVA : micro-entreprise sous le seuil, pas de TVA. Écris « TVA non applicable, art. 293 B du CGI » sur la facture. Dépasser le seuil change tout. Seuils non vérifiés : contrôle sur impots.gouv.fr.

7. Ordre conseillé : freins (appel au garage aujourd'hui), envoi de la relance, devis à 450 € et date confirmée, maquette avant le 19, vérification TVA, app en dernier.

Objectifs
- [x] Relance rédigée : message prêt à copier
- [x] Prix noté : 450 €, pas 540
- [x] App de recettes parquée après le 19
- [x] Ordre des tâches donné
- [ ] Date client : confirmer 18 ou 19
- [ ] Freins : contrôle garage cette semaine
- [ ] TVA : seuil à vérifier sur impots.gouv.fr
```

## What to notice

- The date correction ("the 18, no the 19, sorry") is kept as the last version, and the weekday problem is flagged.
- Every request has its own numbered line, in the user's order. The parked idea stays parked.
- Fields the AI cannot know are placeholders in brackets, not invented.
- The reply ends with a checklist: what is done, and what still needs the user.
- Without the skill the answer is longer, uses emojis and heavy formatting, and has no checklist.

The two full answers are in `bench/results/before-after.json`; the other test runs are in `bench/results/`. Scores are in the main README; these excerpts are illustrations, not proof.