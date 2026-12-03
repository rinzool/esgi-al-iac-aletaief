# TP2 - Infrastructure as Code avec boto3

**ESGI AL M2 - Infrastructure as Code**
Auteur : Ahmed Letaief (ALetaief)

## Sommaire

- [Partie A - Bucket S3 et code source](#partie-a---bucket-s3-et-code-source)
  - [Q1](#q1) · [Q2](#q2) · [Q3](#q3) · [Q4](#q4) · [Q5](#q5)
- [Partie B - Lambda et multi-régions](#partie-b---lambda-et-multi-régions)
  - [Q6](#q6) · [Q7](#q7) · [Q8](#q8) · [Q9](#q9)
- [Partie C - Mise à jour, suppression et tests](#partie-c---mise-à-jour-suppression-et-tests)
  - [Q10](#q10) · [Q11](#q11) · [Q12](#q12) · [Q13](#q13) · [Q14](#q14) · [Q15](#q15) · [Q16](#q16)

## Structure du projet

```
tp2/
├── config/
│   ├── common.json        # configuration commune à toutes les régions
│   ├── paris.json         # configuration propre à Paris
│   └── frankfurt.json     # configuration propre à Francfort
├── source_code/
│   └── lambda_function.py # code source unique des lambdas
├── settings.py            # lecture de la configuration, constantes, session et clients
├── helpers.py             # fonctions partagées (existence, upload, tests)
├── create.py              # création des ressources
├── update.py              # mise à jour des ressources
├── delete.py              # suppression des ressources
├── tests.py               # tests de l'infrastructure
└── reponses/
    ├── reponses.txt
    ├── reponses.md
    └── captures/
```

Tous les scripts se lancent depuis `tp2/` avec le fichier de configuration de la région en argument :

```
python create.py config/paris.json
python update.py config/paris.json
python delete.py config/frankfurt.json
python tests.py config/paris.json
```

---

## Partie A - Bucket S3 et code source

### Q1

- J'ai d'abord installé l'AWS CLI, puis configuré mes identifiants avec la commande `aws configure --profile esgi`. J'y ai saisi ma clé d'accès (`aws_access_key_id`), ma clé secrète (`aws_secret_access_key`) et la région de Paris (`eu-west-3`).
- Les identifiants sont ainsi stockés dans le fichier `~/.aws/credentials`, en dehors du projet, sous le profil `esgi` : aucune clé AWS n'apparaît dans mon code.
- J'ai ensuite installé la librairie boto3 avec `pip install boto3` et lancé le script `create.py`.

### Q2

Le script crée le bucket `esgi-paris-al-m2-iac-{username}-tp2` en `eu-west-3` (`CreateBucketConfiguration` / `LocationConstraint`), puis lui ajoute les tags `school`, `promotion` et `user` avec `put_bucket_tagging`.

<p align="center">
  <img src="captures/q2-Bucket.png" alt="Bucket esgi-paris-al-m2-iac-aletaief-tp2 créé dans la région Paris (eu-west-3)" width="100%">
  <br>
  <em>Bucket esgi-paris-al-m2-iac-aletaief-tp2 créé dans la région Paris (eu-west-3)</em>
</p>

<p align="center">
  <img src="captures/q2-Tags-bucket.png" alt="Tags school, promotion et user appliqués sur le bucket" width="100%">
  <br>
  <em>Tags school, promotion et user appliqués sur le bucket</em>
</p>

### Q3

J'ai ajouté au script l'upload du fichier `source_code/source_code_paris.zip` sur le bucket avec la méthode `upload_file`, sous la clé `source_code_paris.zip`.

### Q4

Au second lancement, `create_bucket` échoue avec l'erreur `BucketAlreadyOwnedByYou` ("Your previous request to create the named bucket succeeded and you already own it") : le bucket existe déjà et le script essaie de le recréer.

### Q5

Avant de créer le bucket, le script appelle `head_bucket` : une erreur 404 signifie qu'il n'existe pas, on le crée alors ; sinon on passe.

Autres solutions trouvées :

- chercher le nom dans `list_buckets` : fonctionne, mais récupère tous les buckets du compte ;
- un `try/except` sur `BucketAlreadyOwnedByYou` : on provoque l'erreur au lieu de vérifier avant, ce que j'ai trouvé moins propre.

<p align="center">
  <img src="captures/q5-Upload.png" alt="Fichier source_code_paris.zip présent dans le bucket après relance du script sans erreur" width="100%">
  <br>
  <em>Fichier source_code_paris.zip présent dans le bucket après relance du script sans erreur</em>
</p>

---

## Partie B - Lambda et multi-régions

### Q6

Le script crée la lambda `EsgiAlM2ALetaiefTp2Paris` avec `create_function` :

| Paramètre | Valeur |
|---|---|
| Rôle | `arn:aws:iam::815270442346:role/EsgiAlM2LambdaALetaiefParis` |
| Runtime | `python3.13` |
| Handler | `lambda_function.lambda_handler` (fichier `lambda_function.py`, fonction `lambda_handler`) |
| Code | zip sur S3 (`S3Bucket` / `S3Key`) |
| Tags | `school`, `promotion`, `user` |

Invocation depuis la console : succès, réponse `{"age": 50}`.

<p align="center">
  <img src="captures/q6-test-lambda.png" alt="Invocation de la lambda Paris depuis la console : Status Succeeded, réponse {&quot;age&quot;: 50}" width="100%">
  <br>
  <em>Invocation de la lambda Paris depuis la console : Status Succeeded, réponse {"age": 50}</em>
</p>

### Q7

Au second lancement, `create_function` échoue avec `ResourceConflictException` ("Function already exist: EsgiAlM2ALetaiefTp2Paris") : la lambda existe déjà.

Correction : comme pour le bucket, on vérifie son existence avec `get_function` avant de la créer (`ResourceNotFoundException` = elle n'existe pas).

### Q8

L'énoncé parle de Francfort, mais la question demande de créer la configuration de Paris : j'ai donc fait Paris.

Éléments variables d'une région à l'autre :

- la région AWS ;
- le nom de la ville, présent dans les noms du bucket, de la lambda et du rôle ;
- le zip du code source de la région.

Ils sont stockés dans `config/paris.json`, que `create.py` lit maintenant en argument (`python create.py config/paris.json`). Le reste (profil, username, runtime, handler, tags) est commun et reste dans le script.

### Q9

Création de `config/frankfurt.json` (région `eu-central-1`, ville `Frankfurt`, zip `source_code_frankfurt.zip`).

Le script, inchangé, est lancé avec `python create.py config/frankfurt.json` : le bucket `esgi-frankfurt-al-m2-iac-aletaief-tp2` et la lambda `EsgiAlM2ALetaiefTp2Frankfurt` ont bien été créés à Francfort, avec le code appelant `EsgiAlM2UsersFrankfurt` (lambda non invoquée comme demandé).

<p align="center">
  <img src="captures/q9-config-frankfurt.png" alt="Lambda EsgiAlM2ALetaiefTp2Frankfurt créée dans la région Europe (Frankfurt)" width="100%">
  <br>
  <em>Lambda EsgiAlM2ALetaiefTp2Frankfurt créée dans la région Europe (Frankfurt)</em>
</p>

<p align="center">
  <img src="captures/q9-s3-par-region.png" alt="Les deux buckets, chacun dans sa région : eu-central-1 et eu-west-3" width="100%">
  <br>
  <em>Les deux buckets, chacun dans sa région : eu-central-1 et eu-west-3</em>
</p>

---

## Partie C - Mise à jour, suppression et tests

### Q10

Variables de configuration communes à toutes les régions : le profil AWS, le username, l'ID du compte, le runtime (`python3.13`), le handler (`lambda_function.lambda_handler`) et les tags `school` / `promotion`.

Elles sont stockées dans `config/common.json`, lu par `create.py` en plus du fichier de la région. Le script ne contient plus de valeurs en dur, seulement les règles de nommage des ressources (bucket, lambda, rôle).

<p align="center">
  <img src="captures/q10-create.png" alt="Lancement de create.py sur Paris et Francfort sans erreur : toutes les ressources existent déjà" width="100%">
  <br>
  <em>Lancement de create.py sur Paris et Francfort sans erreur : toutes les ressources existent déjà</em>
</p>

### Q11

En créant `update.py`, je me suis rendu compte que beaucoup d'éléments de `create.py` allaient être partagés avec `update.py` : lecture de la configuration, constantes, session, clients et fonctions de vérification d'existence. Je les ai donc extraits dans :

- `settings.py` : constantes, session et clients ;
- `helpers.py` : `bucket_exists`, `lambda_exists`.

`update.py` modifie la configuration de la lambda si elle existe avec `update_function_configuration` (runtime, handler, rôle). Le runtime a été passé à `python3.14` dans `config/common.json` et appliqué aux deux environnements :

```
python update.py config/paris.json
python update.py config/frankfurt.json
```

<p align="center">
  <img src="captures/q11-commandes.png" alt="Mise à jour des deux lambdas en python3.14 avec update.py" width="100%">
  <br>
  <em>Mise à jour des deux lambdas en python3.14 avec update.py</em>
</p>

<p align="center">
  <img src="captures/q11-runtime-paris.png" alt="Lambda Paris : runtime Python 3.14" width="100%">
  <br>
  <em>Lambda Paris : runtime Python 3.14</em>
</p>

<p align="center">
  <img src="captures/q11-runtime-frankfurt.png" alt="Lambda Francfort : runtime Python 3.14" width="100%">
  <br>
  <em>Lambda Francfort : runtime Python 3.14</em>
</p>

### Q12

La lambda de Francfort échouait avec `Sandbox.Timedout` ("Task timed out after 3.00 seconds") : le timeout par défaut de 3 secondes est trop court, car elle attend la réponse d'une autre lambda.

J'ai ajouté `"timeout": 10` dans `config/common.json`, exporté `TIMEOUT` dans `settings.py` et utilisé ce paramètre dans `update.py` et `create.py`. Après `python update.py config/paris.json` et `python update.py config/frankfurt.json`, le timeout est de 10 s et la lambda de Francfort fonctionne (réponse `{"age": 69}`).

<p align="center">
  <img src="captures/q12-tiemout-problem.png" alt="Avant : la lambda Francfort échoue avec Sandbox.Timedout après 3 secondes" width="100%">
  <br>
  <em>Avant : la lambda Francfort échoue avec Sandbox.Timedout après 3 secondes</em>
</p>

<p align="center">
  <img src="captures/q12-timeout-modifié.png" alt="Configuration générale de la lambda : timeout passé à 10 secondes" width="100%">
  <br>
  <em>Configuration générale de la lambda : timeout passé à 10 secondes</em>
</p>

<p align="center">
  <img src="captures/q12-frankfurt-ok.png" alt="Après : la lambda Francfort répond {&quot;age&quot;: 69}" width="100%">
  <br>
  <em>Après : la lambda Francfort répond {"age": 69}</em>
</p>

### Q13

Les deux codes sources ne différaient que par le nom de la lambda Users appelée, et l'user id était écrit en dur.

J'ai créé un code source unique, `source_code/lambda_function.py` :

- l'user id est lu dans l'événement d'entrée (`event["uid"]`) ;
- le nom de la lambda Users de la région est fourni par la variable d'environnement `USERS_FUNCTION_NAME`, définie par les scripts (`EsgiAlM2Users{Location}`).

Les scripts zippent ce fichier unique et l'envoient sur S3 (`upload_source_code` dans `helpers.py`) : `create.py` l'utilise pour créer la lambda, `update.py` pour mettre à jour sa configuration puis son code (`update_function_code`), avec une attente entre les deux mises à jour (waiter `function_updated`).

| Région | Événement | Réponse |
|---|---|---|
| Paris | `{"uid": "uid42"}` | `{"age": 50}` |
| Francfort | `{"uid": "uid1"}` | `{"age": 45}` |

<p align="center">
  <img src="captures/q13-update-zips.png" alt="update.py : configuration, zip du code source unique et mise à jour du code des deux lambdas" width="100%">
  <br>
  <em>update.py : configuration, zip du code source unique et mise à jour du code des deux lambdas</em>
</p>

<p align="center">
  <img src="captures/q13-nouveau-test-paris.png" alt="Lambda Paris avec {&quot;uid&quot;: &quot;uid42&quot;} : réponse {&quot;age&quot;: 50}" width="100%">
  <br>
  <em>Lambda Paris avec {"uid": "uid42"} : réponse {"age": 50}</em>
</p>

<p align="center">
  <img src="captures/q13-francfurt-uid1.png" alt="Lambda Francfort avec {&quot;uid&quot;: &quot;uid1&quot;} : réponse {&quot;age&quot;: 45}, l'uid en entrée est bien utilisé" width="100%">
  <br>
  <em>Lambda Francfort avec {"uid": "uid1"} : réponse {"age": 45}, l'uid en entrée est bien utilisé</em>
</p>

### Q14

`delete.py` supprime toutes les ressources d'une région, dans l'ordre inverse de la création :

1. la lambda (`delete_function`) ;
2. les objets du bucket, listés page par page (paginator `list_objects_v2`) et supprimés (`delete_objects`), car un bucket doit être vide pour être supprimé ;
3. le bucket (`delete_bucket`).

Chaque suppression est précédée d'une vérification d'existence (`lambda_exists`, `bucket_exists`) : le script est idempotent.

Test sur Francfort : `python delete.py config/frankfurt.json` supprime la lambda, 2 objets et le bucket ; un second lancement n'affiche que "rien a supprimer", sans erreur.

<p align="center">
  <img src="captures/q14-supression.png" alt="Suppression des ressources de Francfort, puis second lancement sans erreur" width="100%">
  <br>
  <em>Suppression des ressources de Francfort, puis second lancement sans erreur</em>
</p>

<p align="center">
  <img src="captures/q14-frankfurt-supprime.png" alt="Console Lambda Francfort : seule reste la lambda Tp1 du TP précédent" width="100%">
  <br>
  <em>Console Lambda Francfort : seule reste la lambda Tp1 du TP précédent</em>
</p>

### Q15

Les logs via `print()` étaient déjà présents depuis le début dans les 3 scripts : chaque action (création, mise à jour, suppression) et chaque cas où la ressource existe déjà ou n'existe pas est affiché. L'idempotence était aussi déjà assurée par les vérifications d'existence (`bucket_exists`, `lambda_exists`) avant chaque action.

En testant tous les états possibles des ressources sur AWS, j'ai ajouté les vérifications qui manquaient :

- `create.py` attend que la lambda soit active après sa création (waiter `function_active_v2`), sinon un `update.py` lancé juste après échoue (lambda en état `Pending`) ;
- `update.py` attend la fin de chaque mise à jour (waiter `function_updated`), sinon deux lancements successifs échouent avec `ResourceConflictException` ;
- `update.py` vérifie que le bucket existe avant de mettre à jour le code source, sinon l'upload échoue si le bucket a été supprimé.

Les 3 scripts fonctionnent maintenant sans erreur quel que soit l'état des ressources.

### Q16

`tests.py` prend en argument le même fichier de configuration que les autres scripts (`config/paris.json` ou `config/frankfurt.json`, équivalent du `env.paris.json` de l'énoncé) et vérifie :

| Test | Vérification |
|---|---|
| Bucket exists | le bucket de la région existe (`bucket_exists`) |
| Object exists | le code source est présent sur S3 (`object_exists`) |
| Lambda exists | la lambda existe (`lambda_exists`) |
| Lambda works as expected | invocation avec `{"uid": "uid42"}` : pas de `FunctionError` et un âge entier en réponse (`lambda_works`) |

Les vérifications sont des helpers réutilisables dans `helpers.py`. `tests.py` affiche la région et les ressources testées, puis chaque résultat avec `print_result` : OK en vert, KO en rouge. Le script ne plante jamais si une ressource est absente et se termine avec un code de sortie 1 si un test échoue, ce qui permet d'automatiser les tests.

Paris : tout est OK ; Francfort (supprimé en Q14) : tout est KO.

<p align="center">
  <img src="captures/q16-tests.png" alt="tests.py : Paris entièrement OK, Francfort entièrement KO" width="100%">
  <br>
  <em>tests.py : Paris entièrement OK, Francfort entièrement KO</em>
</p>