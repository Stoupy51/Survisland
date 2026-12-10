
# Cérémonie des awards en jeu

Les résultats du formulaire s'affichent sur un panneau dans le monde : titre, nominés, puis les barres qui se remplissent et le gagnant qui apparaît en mannequin sur un podium.

## Préparer les données

1. Exporte les réponses du Google Form en CSV.
2. Dans `awards_config.json`, associe chaque réponse au pseudo Minecraft exact, pour les têtes et les skins :
   ```json
   "players": {"Guill": "TheGuill84", "Martin (Ponk)": "MartinPonk"}
   ```
   Le script liste à la fin les noms sans pseudo valide : ils s'affichent sans tête ni mannequin.
3. Génère la commande (le script lit `awards_config.json` à côté de lui, un autre fichier se passe en second argument) :
   ```
   python others/awards_command.py "<réponses.csv>" > command.txt
   ```
   Si le formulaire demande quel streamer chaque votant a suivi, les votes sont pondérés pour que chaque communauté pèse autant. Sans cette question, chaque vote compte pour un.
4. En jeu, colle le contenu de `command.txt` dans un command block et active-le une fois.

Options de `awards_config.json` :
- `top` : nombre de nominés gardés par award (5 par défaut), parmi les plus votés.
- `nominees` : impose la liste et l'ordre des nominés d'un award, par son titre, par exemple `{"Héros de la saison": ["Guill", "Mathox"]}`. Utile pour montrer un nominé à 0 %, absent du CSV.

Les lignes suivent la numérotation des choix du formulaire (`7 - Guill`), jamais les votes, pour ne pas trahir le gagnant.

## Installer la scène

- Place-toi au pied du panneau, au milieu, en regardant le public : `/function survisland:awards/place/panel`.
- Place-toi là où le gagnant doit apparaître, en regardant le public : `/function survisland:awards/place/podium`.
- Donne une télécommande à chaque host : `/loot give @s loot survisland:i/awards_remote`.

## Pendant la cérémonie

Chaque clic droit avec la télécommande passe à l'étape suivante :

1. Titre et description de l'award.
2. Les nominés, barres vides.
3. La révélation : les barres se remplissent, le gagnant s'illumine et son mannequin apparaît.
4. L'award suivant, ou une carte « Fin » après le dernier. Sur la carte « Fin », deux clics droits referment le panneau en douceur.

Accroupi + clic droit revient d'une étape, affichée directement sans animation. Toutes les télécommandes pilotent le même panneau, les hosts peuvent donc alterner. Un clic pendant une animation est ignoré.

Jeter la télécommande (touche Q) la remet en main et ouvre un menu des awards sur trois colonnes : le survol d'un bouton montre la description et les nominés, le clic affiche cet award depuis son titre.

Sans télécommande, `/function survisland:awards/next` et `/function survisland:awards/prev` font la même chose. `/function survisland:awards/show {i:3}` saute au 4e award, `/function survisland:awards/clear` vide le panneau.

