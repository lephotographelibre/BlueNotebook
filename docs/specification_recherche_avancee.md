# Spécification : recherche avancée dans le journal

| | |
|---|---|
| Date | 29 décembre 2026 |
| Point de départ | BlueNotebook V5.1.2, recherche plein texte introduite en V5.1.0 |
| Statut | Étape 1 prête à développer. Étape 2 à lancer ensuite. Étape 3 optionnelle, à confirmer. |

## 1. Objectif

Permettre de combiner plusieurs mots-clés (ET, OU, SAUF, expression exacte) dans le champ de recherche existant, en gardant un code simple.

### Décisions prises

| Sujet | Décision |
|---|---|
| Espace entre deux mots | Équivaut à ET |
| Opérateurs | `AND`/`ET`, `OR`/`OU`, `NOT`/`SAUF`, en majuscules, quelle que soit la langue de l'interface |
| Portée du ET | Le document entier |
| Accents | Ignorés par défaut |
| Mode de saisie | Syntaxe dans le champ unique, sans formulaire |
| Index | Aucun : les fichiers sont relus à chaque recherche, la vitesse actuelle convient |

### Hors périmètre

- Parenthèses, expressions régulières, jokers (`pain*`), recherche approximative.
- Index, cache ou base de données.
- Contenu des PDF, EPUB et HTML : la recherche porte toujours sur leur nom.
- Recherche de tags du panneau Navigation (`perform_search`, `tag_indexer.py`), recherche de fichiers du panneau Notes et recherche du Lecteur : inchangées.

### Découpage

| Étape | Contenu |
|---|---|
| 1 | Combinaison de mots, accents ignorés, cases à cocher « casse » et « accents » |
| 2 | Mot entier, nombre d'occurrences, tri des colonnes |
| 3 (optionnelle) | Filtres par période et par type, historique |

Chaque étape est livrable seule.

## 2. Étape 1 : combiner les mots

### 2.1 Syntaxe

| Saisie | Documents trouvés |
|---|---|
| `pain levain` | Contiennent les deux mots, dans n'importe quel ordre |
| `pain ET levain` | Idem |
| `pain OU brioche` | Contiennent au moins un des deux |
| `"pain au levain"` | Contiennent l'expression |
| `pain -levain` | Contiennent « pain » mais pas « levain » |
| `pain SAUF levain` | Idem |
| `pain -"au levain"` | Contiennent « pain » mais pas l'expression |
| `pain levain OU brioche` | (pain ET levain) OU brioche |
| `@@TODO pain` | Contiennent le tag et le mot |
| *(vide)* ou `*` | Tous les documents |

Un mot est cherché n'importe où dans le texte, y compris à l'intérieur d'un autre : `art` trouve « partir ». L'étape 2 ajoute l'option « Mot entier ».

### 2.2 Règles d'analyse

**Découpage**

1. Les espaces de début et de fin de saisie sont retirés. Si le reste est vide ou vaut exactement `*`, tous les documents sont renvoyés.
2. Tout caractère d'espacement, y compris l'espace insécable, sépare deux éléments.
3. Un guillemet placé en début d'élément, ou juste après le `-` d'exclusion, ouvre une expression. Elle se termine au guillemet suivant. Les caractères `"`, `“` et `”` sont équivalents.
4. Un guillemet à l'intérieur d'un mot est un caractère ordinaire.
5. Le texte qui suit un guillemet fermant commence un nouvel élément : `"a"b` équivaut à `"a" b`.
6. Une expression n'est jamais un opérateur : `"ET"` cherche le texte « ET ».

**Opérateurs**

7. Un opérateur est un élément entier, en majuscules : `AND`, `ET`, `OR`, `OU`, `NOT`, `SAUF`. Les formes `et`, `Et` ou `ETE` sont des mots ordinaires.
8. OU sépare des groupes. Dans un groupe, tous les termes sont reliés par ET. ET est donc prioritaire sur OU.
9. SAUF et `-` ne portent que sur le terme qui suit.
10. Le `-` n'exclut que s'il débute un élément et précède immédiatement un mot ou une expression. `peut-être` est un mot ordinaire.
11. Un élément composé uniquement de tirets (`-`, `---`) est un mot ordinaire.
12. Répéter SAUF, ou écrire `SAUF -mot`, équivaut à une seule exclusion.

**Tolérance** : une saisie incomplète ne provoque jamais de message d'erreur.

13. Un guillemet non fermé s'étend jusqu'à la fin de la saisie.
14. Une expression vide ou composée d'espaces est ignorée.
15. Un ET superflu est ignoré. `SAUF ET pain` équivaut à `SAUF pain`.
16. Un OU en début, en fin ou répété est ignoré, car les groupes vides sont supprimés.
17. Un SAUF suivi de OU ou de la fin de la saisie est ignoré.
18. S'il ne reste aucun terme (`OU`, `""`), la saisie entière est cherchée telle quelle, comme un seul terme.

### 2.3 Correspondance

- Un document est retenu si **au moins un groupe** est satisfait. Un groupe est satisfait si tous ses termes positifs sont présents et tous ses termes exclus absents.
- Le texte examiné est le **contenu** pour `.md`, `.markdown` et `.txt`, et le **nom du fichier avec extension** pour `.pdf`, `.epub`, `.html` et `.htm`.
- Une recherche uniquement négative est valide : `-pain` liste tous les documents sans « pain », y compris les PDF et EPUB dont le nom ne le contient pas.
- Un fichier illisible n'est jamais retenu, même par une recherche négative. Le message console actuel est conservé.
- Dans une expression, un espace correspond à un ou plusieurs caractères d'espacement. `"pain au levain"` est donc trouvé malgré un retour à la ligne ou une espace insécable.
- Les fichiers et répertoires cachés restent ignorés. Le tri par répertoire puis par nom est conservé.

### 2.4 Casse et accents

Les deux options sont indépendantes et décochées par défaut.

| Option | Décochée | Cochée |
|---|---|---|
| Respecter la casse | `pain` trouve « Pain » | `pain` ne trouve que « pain » |
| Respecter les accents | `meteo` trouve « météo », et inversement | `meteo` ne trouve que « meteo » |

- Quand les accents sont ignorés, `œ` équivaut à `oe` et `æ` à `ae` : `coeur` trouve « cœur ».
- Quand ils sont respectés, le texte est comparé tel qu'il est enregistré.

### 2.5 Interface

**Fenêtre de recherche** ([search_windows.py](../bluenotebook/gui/search_windows.py))

- Les deux boutons radio sont remplacés par deux cases à cocher, dans le même cadre « Paramètres de recherche : ».
- Une ligne d'aide permanente est placée sous le champ de saisie.
- Comme aujourd'hui, modifier une option ne relance pas la recherche : il faut valider avec Entrée ou le bouton.

```text
Rechercher :
[ pain levain OU brioche                                        x ]
Syntaxe : pain levain (les deux) · pain OU brioche · "pain au levain" · pain -levain
[                          Rechercher                             ]
+- Paramètres de recherche : -------------------------------------+
| [ ] Respecter la casse    [ ] Respecter les accents             |
+-----------------------------------------------------------------+
```

**Barre d'outils** ([main_window.py](../bluenotebook/gui/main_window.py)) : le champ accepte la même syntaxe. Seule son infobulle change.

**Surlignage de l'aperçu**

- Toutes les occurrences de tous les termes positifs sont surlignées, y compris ceux d'un groupe OU non satisfait.
- Les termes exclus ne sont jamais surlignés pour eux-mêmes.
- Les couleurs ne changent pas : la première occurrence du document en vert, les suivantes en rouge, tous termes confondus. La limite `MAX_HIGHLIGHTS` est conservée.
- Une recherche uniquement négative ne surligne rien : l'aperçu reste en haut du document.

**Ouverture d'un résultat** : le curseur se place sur la première occurrence, tous termes positifs confondus. Sans occurrence, il n'est pas déplacé.

### 2.6 Textes d'interface

| Emplacement | Français (texte source) | Anglais |
|---|---|---|
| Case 1 | `Respecter &la casse` | `&Match case` |
| Case 2 | `Respecter les &accents` | `Match &accents` |
| Ligne d'aide | `Syntaxe : pain levain (les deux) · pain OU brioche · "pain au levain" · pain -levain` | `Syntax: bread yeast (both) · bread OR cake · "sourdough bread" · bread -yeast` |
| Infobulle de la barre d'outils | `Entrée : lancer la recherche - Ctrl+R : rappeler la fenêtre\nmot1 mot2 : les deux - mot1 OU mot2 - "expression" - -mot : exclure` | `Enter: run the search - Ctrl+R: show the window again\nword1 word2: both - word1 OR word2 - "phrase" - -word: exclude` |

Les lettres de raccourci anglaises sont à vérifier avec celles des autres libellés de la fenêtre.

### 2.7 Conception

L'essentiel du changement se trouve dans [search_engine.py](../bluenotebook/core/search_engine.py), qui reste indépendant de Qt.

**Structures**

| Élément | Rôle |
|---|---|
| `SearchCriteria` | `query` (saisie brute), `match_case` (remplace `exact`), `match_accents`. Les deux options valent `False` par défaut. |
| `Term` | Nouveau, immuable : `text` et `negated` |
| `parse_query(query)` | Nouveau : renvoie les groupes OU, chacun étant une suite de `Term`. Le résultat est mémorisé avec `functools.lru_cache`, pour ne pas analyser la saisie à chaque fichier. |
| `matches(text, criteria)` | Nouveau : indique si le texte satisfait la recherche. Utilisé par `SearchEngine._is_match`. |
| `find_matches(text, criteria)` | Signature inchangée : positions (début, fin) des termes positifs. Utilisé pour le surlignage et le curseur. |

`_is_match` ne doit plus s'appuyer sur `find_matches`, qui ne tient compte ni du ET ni des exclusions.

**Contrat de `find_matches`** : les positions se rapportent au texte **d'origine**, sont triées et ne se chevauchent pas. Les plages qui se chevauchent sont fusionnées, car `_highlight` suppose des positions croissantes et disjointes.

**Suppression des accents**

1. Remplacer `œ`, `Œ`, `æ` et `Æ` par leurs équivalents en deux lettres.
2. Décomposer avec `unicodedata.normalize("NFD", ...)`, puis retirer les caractères pour lesquels `unicodedata.combining()` est non nul.
3. Appliquer le même traitement aux termes. Si un terme devient vide, conserver sa forme d'origine : un motif vide correspondrait partout.

Cette transformation peut changer la longueur du texte. `find_matches` doit donc conserver, pour chaque caractère transformé, l'indice du caractère d'origine :

- début = indice d'origine du premier caractère trouvé ;
- fin = la plus grande valeur entre « indice d'origine du dernier caractère trouvé + 1 » et « indice d'origine du caractère suivant » (ou la longueur du texte en fin de document).

Cette règle inclut un accent stocké séparément de sa lettre et surligne « œ » en entier.

`matches` n'a pas besoin des positions et peut transformer le texte d'un bloc, ce qui est plus rapide. Les deux chemins doivent donner le même texte transformé.

**Motif d'un terme** : `re.escape` sur chaque fragment séparé par des espaces, puis assemblage avec `\s+`. Ajouter `re.IGNORECASE` si la casse n'est pas respectée.

**Appelants à adapter**

| Fichier | Changement |
|---|---|
| `gui/search_windows.py` | Cases à cocher, ligne d'aide, construction de `SearchCriteria` |
| `gui/main_window.py` | Infobulle. `_go_to_first_match` fonctionne sans modification. |

### 2.8 Compatibilité

- **Changement d'habitude** : `pain au levain` sans guillemets trouve désormais les documents contenant les trois mots séparément. À signaler dans l'aide et le changelog.
- Une recherche Markdown comme `- [ ]` doit être mise entre guillemets.
- Aucun réglage n'est enregistré aujourd'hui pour cette fenêtre : aucune migration n'est nécessaire.

### 2.9 Critères d'acceptation

À vérifier manuellement, le projet ne générant pas de tests automatiques.

Journal d'essai :

| Fichier | Contenu ou nature |
|---|---|
| `A.md` | `Pain au levain` |
| `B.md` | `Le pain blanc` |
| `C.md` | `Une brioche, peut-être` |
| `D.md` | `Météo : cœur de l'été` |
| `E.md` | `pain au`, retour à la ligne, `levain` |
| `pain.pdf` | PDF, cherché par son nom |

| Saisie | Résultat attendu (options décochées) |
|---|---|
| `pain levain` | A, E |
| `levain ET pain` | A, E |
| `pain OU brioche` | A, B, C, E, pain.pdf |
| `"pain au levain"` | A, E |
| `pain -levain` | B, pain.pdf |
| `pain SAUF levain` | B, pain.pdf |
| `pain levain OU brioche` | A, C, E |
| `-pain` | C, D |
| `peut-être` | C |
| `meteo coeur` | D |
| `ETE` | D |
| `"pain au` | A, E |
| `OU pain OU` | A, B, E, pain.pdf |
| `pain SAUF` | A, B, E, pain.pdf |
| `OU` | Aucun document |
| *(vide)* ou `*` | Les six documents |

À vérifier également :

- « Respecter la casse » cochée : `Pain` ne trouve que A.
- « Respecter les accents » cochée : `meteo` ne trouve rien, `météo` trouve D.
- Aperçu de A avec `pain levain` : « Pain » en vert, « levain » en rouge.
- Aperçu de D avec `coeur` : « cœur » est surligné exactement, même précédé d'un emoji.
- Double-clic sur B avec `pain -levain` : le curseur est placé sur « pain ».
- Une recherche lancée depuis la barre d'outils donne le même résultat que depuis la fenêtre.
- La durée d'une recherche sur le journal réel reste comparable à celle d'aujourd'hui.

## 3. Étape 2 : affiner les résultats

### 3.1 Mot entier

- Troisième case : `&Mot entier` (anglais : `&Whole word`), décochée par défaut.
- Nouveau champ `whole_word` dans `SearchCriteria`.
- L'option s'applique à tous les termes, y compris les expressions et les exclusions.
- Un terme est retenu s'il n'est ni précédé ni suivi d'une lettre, d'un chiffre ou de `_`. Le motif est encadré par `(?<!\w)` et `(?!\w)`. Ne pas utiliser `\b`, qui échoue sur un terme commençant par un symbole, comme `@@TODO`.
- `art` trouve « l'art » et « art-déco », mais pas « partir ».
- Limite acceptée : si les accents sont respectés et stockés séparément de leur lettre dans le fichier, la fin de mot peut être mal détectée.

### 3.2 Nombre d'occurrences

- Troisième colonne : `Occurrences` (anglais : `Matches`).
- Valeur : nombre de plages renvoyées par `find_matches`, dans le contenu des notes ou dans le nom des autres documents.
- La cellule est vide si la recherche n'a aucun terme positif.
- Nouveau champ `count` dans `SearchResult`, calculé seulement pour les documents retenus.

### 3.3 Tri des colonnes

- Un clic sur un en-tête trie la colonne, un second clic inverse l'ordre.
- Chaque nouvelle recherche revient à l'ordre par défaut, répertoire puis nom.
- Les occurrences sont triées comme des nombres, et les textes sans tenir compte de la casse.
- **Point d'attention** : le code utilise aujourd'hui le numéro de ligne du tableau comme indice dans `self.results`. Avec le tri, cette correspondance disparaît. L'indice doit être stocké dans la ligne (`Qt.UserRole`) et relu par `show_file` et `open_file`.
- Désactiver le tri pendant le remplissage du tableau.

### 3.4 Critères d'acceptation

- `art` avec « Mot entier » ne trouve pas une note contenant seulement « partir ».
- `@@TODO` avec « Mot entier » trouve « @@TODO: acheter du pain ».
- Une note contenant 10 occurrences est classée après une note qui en contient 9, en ordre croissant.
- Après un tri, l'aperçu et le double-clic concernent bien la ligne sélectionnée.

## 4. Étape 3 (optionnelle) : filtrer

Cette étape est à confirmer après usage des deux premières. Les choix ci-dessous sont des propositions.

### 4.1 Période

- Une case « Période » active deux champs de date, « du » et « au », bornes incluses. Elle est décochée par défaut.
- La date vient des huit premiers caractères du nom de fichier (`AAAAMMJJ`), s'ils forment une date valide et ne sont pas suivis d'un autre chiffre. La date de modification du fichier n'est pas utilisée.
- Quand le filtre est actif, les documents sans date dans leur nom sont écartés.
- Si la date de début est postérieure à la date de fin, les deux sont inversées.
- Le filtre est appliqué avant la lecture des fichiers.

### 4.2 Type de document

- Liste déroulante : « Tous » (par défaut), « Notes » (`.md`, `.markdown`, `.txt`), « Documents » (`.pdf`, `.epub`, `.html`, `.htm`).
- Le filtre est également appliqué avant la lecture.

### 4.3 Historique

- Les 10 dernières saisies distinctes sont proposées dans le champ de la fenêtre, la plus récente en premier.
- Seule la saisie est conservée, sans les options ni les résultats.
- L'historique est enregistré par `SettingsManager`. Une commande permet de l'effacer, car un journal est personnel.

### 4.4 Critères d'acceptation

- Une période du 1er au 31 janvier 2026 inclut `20260101.md` et `20260131.md`, et exclut `20260201.md` et `idees.md`.
- Les filtres se combinent avec la syntaxe de l'étape 1.
- Une saisie répétée n'apparaît qu'une fois dans l'historique, qui est conservé après redémarrage.

## 5. Consignes de réalisation

Valables pour chaque étape :

- Ne pas générer de tests automatiques.
- Tout nouveau fichier Python commence par l'en-tête GPL du projet. L'étape 1 ne nécessite pas de nouveau fichier.
- Les textes d'interface suivent les [règles de traduction](../bluenotebook/i18n/000_Règles_de_traduction_Claude.md) : `self.tr()`, `.format()` avec marqueurs nommés, pas de f-string.
- Mettre à jour les fichiers `.ts` et `.qm` français et anglais.
- Mettre à jour la section « Recherche Plein Texte dans le Journal » de `aide_en_ligne.html` et son équivalent dans `online_help.html`, puis régénérer les versions `.md` avec `html_to_md_converter_v2.py`.
- Mettre à jour les commentaires de `search_engine.py` et ajouter une entrée dans `docs/changelog.md`.
- Ne pas ajouter de dépendance : la bibliothèque standard et PyQt5 suffisent.
