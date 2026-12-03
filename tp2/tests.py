import sys

from helpers import bucket_exists, lambda_exists, lambda_works, object_exists
from settings import BUCKET_NAME, FUNCTION_NAME, LOCATION, OBJECT_KEY, REGION

# Codes couleur ANSI : OK en vert, KO en rouge
GREEN = "\033[32m"
RED = "\033[31m"
RESET = "\033[0m"


def print_result(name, success):
    # Affichage du resultat d'un test : OK en vert si le test passe, KO en rouge sinon
    status = f"{GREEN}OK{RESET}" if success else f"{RED}KO{RESET}"
    print(f"{name} {status}")
    return success


# Informations sur la region et les ressources testees
print(f"Tests des ressources dans {REGION} ({LOCATION})")
print(f"  Bucket : {BUCKET_NAME}")
print(f"  Objet  : {OBJECT_KEY}")
print(f"  Lambda : {FUNCTION_NAME} (invoquee avec l'uid uid42)")
print()

results = [
    print_result("Bucket exists", bucket_exists(BUCKET_NAME)),
    print_result("Object exists", object_exists(BUCKET_NAME, OBJECT_KEY)),
    print_result("Lambda exists", lambda_exists(FUNCTION_NAME)),
    print_result("Lambda works as expected", lambda_works(FUNCTION_NAME, "uid42")),
]

# Code de sortie different de 0 si un test echoue (utile pour automatiser les tests)
sys.exit(0 if all(results) else 1)