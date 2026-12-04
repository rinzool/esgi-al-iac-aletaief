# TP3 - Terraform

**ESGI AL M2 - Infrastructure as Code**
Ahmed Yahya Letaief (ALetaief)

---

## Exercice 1 - Création de ressources

### Q1

Création de `exo1/version.tf` avec le contenu fourni :

- Terraform en version `~> 1.0` ;
- provider `hashicorp/aws` en version `~> 6.0` (6 est la version majeure la plus récente) ;
- provider instancié à Paris (`eu-west-3`) avec le profil `esgi` défini dans `~/.aws/credentials` : aucune clé AWS dans le code.

### Q2

Création de `exo1/iam.tf` avec une ressource `aws_iam_role` :

- nom : `EsgiAlM2LambdaALetaiefTp3Exo1` ;
- `assume_role_policy` : le rôle peut être assumé par le service Lambda (`Principal` = `lambda.amazonaws.com`, `Action` = `sts:AssumeRole`, `Effect` = `Allow`), politique écrite en HCL et convertie en JSON avec `jsonencode` ;
- tags `school = esgi`, `promotion = al-m2`, `user = ALetaief`.

Le code est ensuite reformaté avec `terraform fmt`.

### Q3

`terraform apply` affiche d'abord le plan (`Plan: 1 to add, 0 to change, 0 to destroy`), puis crée le rôle après confirmation (`yes`). Le rôle `EsgiAlM2LambdaALetaiefTp3Exo1` est bien visible dans IAM, avec Lambda comme entité de confiance.

<p align="center">
  <img src="captures/q3-role-iam.png" alt="Rôle IAM EsgiAlM2LambdaALetaiefTp3Exo1 créé par Terraform, entité de confiance AWS Service : lambda" width="100%">
  <br>
  <em>Rôle IAM EsgiAlM2LambdaALetaiefTp3Exo1 créé par Terraform, entité de confiance : AWS Service lambda</em>
</p>

### Q4

Création de `exo1/app.py` avec le contenu fourni (fonction `handler` qui renvoie `{"message": "It works!"}`), puis de l'archive `exo1/app.zip` qui contient uniquement ce fichier, à sa racine .

### Q5

Création de `exo1/lambda.tf` avec une ressource `aws_lambda_function` :

- nom : `EsgiAlM2ALetaiefTp3Exo1` 
- rôle : `aws_iam_role.lambda_role.arn` 
- handler `app.handler`, runtime `python3.13` 
- code source : l'archive `app.zip` (`filename`) 
- tags `school = esgi`, `promotion = al-m2`, `user = ALetaief`.

`terraform apply` ne crée que la lambda (`Plan: 1 to add`). La lambda est bien visible sur AWS.

<p align="center">
  <img src="captures/q5-lambda.png" alt="Lambda EsgiAlM2ALetaiefTp3Exo1 créée par Terraform à Paris" width="100%">
  <br>
  <em>Lambda EsgiAlM2ALetaiefTp3Exo1 créée par Terraform à Paris</em>
</p>

J'ai ajouté `source_code_hash = filebase64sha256("app.zip")` : sans cette empreinte, car de ce que j'ai compris Terraform ne compare que le nom `app.zip` et ne redéploierait pas le code si le contenu du zip changeait :) 


### Q6

Ajout des tags habituels dans `default_tags` du provider (`version.tf`) et suppression des blocs `tags` de la lambda et du rôle IAM.

- `tags` : les tags déclarés directement dans la ressource. Ils passent bien de 3 tags à aucun, d'où la différence affichée par le plan 
- `tags_all` : tous les tags effectifs de la ressource, y compris ceux hérités des `default_tags` du provider. Il reste identique, car les mêmes tags sont maintenant fournis par le provider.

<p align="center">
  <img src="captures/q6-plan.png" alt="Plan Terraform : suppression des tags de la ressource, tags_all inchangé" width="100%">
  <br>
  <em>Plan Terraform : suppression des tags de la ressource, tags_all inchangé</em>
</p>

<p align="center">
  <img src="captures/q6-tags.png" alt="Tags toujours présents sur AWS après l'apply" width="100%">
  <br>
  <em>Tags toujours présents sur AWS après l'apply</em>
</p>


### Q7

Passage de la lambda en Python 3.14 en modifiant uniquement `runtime = "python3.14"` dans `lambda.tf`, puis `terraform apply`.

<p align="center">
  <img src="captures/q7-runtime.png" alt="Lambda EsgiAlM2ALetaiefTp3Exo1 passée en Python 3.14" width="100%">
  <br>
  <em>Lambda EsgiAlM2ALetaiefTp3Exo1 passée en Python 3.14 par terraform apply</em>
</p>