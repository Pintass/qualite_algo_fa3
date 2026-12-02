"""TP : problème du sac à dos 0/1.

Exécution des tests : python sad_tests.py
Les objets sont numérotés de 0 à N-1.
On suppose les poids strictement positifs et les valeurs positives ou nulles.
"""

class Sac_a_dos:
    def __init__(self, N: int, W: int):
        self.N = N
        self.W = W
        self.poids: list[int] = [0] * N
        self.val: list[int] = [0] * N

    def valeur_solution(self, s: set[int]) -> int:
        """Renvoie la somme des valeurs des objets sélectionnés."""
        return sum(self.val[i] for i in s)

    def __str__(self) -> str:
        return (f"W: {self.W} N: {self.N}\n"
                f"poids: {self.poids}\nvaleurs: {self.val}")


def lire_sad(nomfichier: str ) -> Sac_a_dos:
    """Lit une instance : N W, puis N lignes contenant valeur poids."""
    with open(nomfichier, encoding="utf-8") as fichier:
        lignes = fichier.read().splitlines()

    try:
        N, W = map(int, lignes[0].split())
        if N < 0 or W < 0 or len(lignes) != N + 1:
            raise ValueError
        sad = Sac_a_dos(N, W)
        for i in range(N):
            valeur, poids = map(int, lignes[i + 1].split())
            if valeur < 0 or poids <= 0:
                raise ValueError
            sad.val[i] = valeur
            sad.poids[i] = poids
    except (ValueError, IndexError) as erreur:
        raise ValueError(f"Instance au mauvais format : {nomfichier}") from erreur
    return sad


# ============================================================
# Fonctions à compléter
# ============================================================

def glouton(s: Sac_a_dos) -> tuple[int, set[int]]:
    """Renvoie la valeur et l'ensemble des indices des objets sélectionnés.

    Les objets sont examinés par rapport valeur/poids décroissant.
    En cas d'égalité, on conserve l'ordre initial des objets.
    Un objet est pris s'il tient dans la capacité restante.
    Le résultat n'est pas nécessairement optimal.
    """
    efficacite = [s.val[i] / s.poids[i] for i in range(s.N)]
    objets = list(range(s.N))
    objets.sort(key=lambda i: efficacite[i], reverse=True)
    W, val, solution = s.W, 0, set()

    for i in objets:
        if s.poids[i] <=W:
            val += s.val[i]
            W -= s.poids[i]
            solution.add(i)
    return val, solution

def glouton_moi(s: Sac_a_dos) -> tuple[int, set[int]]:
    """Renvoie la valeur et l'ensemble des indices des objets sélectionnés.

    Les objets sont examinés par rapport valeur/poids décroissant.
    En cas d'égalité, on conserve l'ordre initial des objets.
    Un objet est pris s'il tient dans la capacité restante.
    Le résultat n'est pas nécessairement optimal.
    """
    efficacites = []
    valeur_totale = 0
    objets = set()

    for v, p in zip(s.val, s.poids):
        efficacites.append(v/p)

    sac_plein = False #permet de déterminer si le sac est plein car toutes les efficacités ont été utilisés OU si plus rien ne rentre
    while(sac_plein == False):

        poids_precendent = len(objets)
        # on prend le max de l'efficacité
        try:
            idx_courant = efficacites.index(max(efficacites))
        except:
            break
        
        if s.poids[idx_courant] == None: # cas où toutes les efficacités ont été parcourues (faible chance ?)
            sac_plein == True
        if s.poids[idx_courant] <= s.W:
            efficacites[idx_courant] = None # afin de ne pas le réutiliser
            valeur_totale += s.val[idx_courant]
            objets.add(idx_courant) 

        if poids_precendent == len(objets): # si plus rien ne rentre
            sac_plein == True
        

    return (valeur_totale, objets)
            


    



def solution_dynamique(s: Sac_a_dos) -> list[list[int]]:
    """Renvoie le tableau f de dimensions (N+1) x (W+1).

    f[n][w] est la valeur optimale avec les n premiers objets
    et une capacité w (0 <= n <= N, 0 <= w <= W).
    """
    raise NotImplementedError()


def calcul_solution_optimale_dyn(s: Sac_a_dos,
                                 f: list[list[int]]) -> set[int]:
    """Renvoie un ensemble d'indices d'objets formant une solution optimale.

    Le tableau f, fourni en paramètre, est supposé correct.
    Plusieurs ensembles optimaux peuvent exister.
    """
    raise NotImplementedError()

def sad_exhaustif1(s: Sac_a_dos, val_actuelle: int, poids_actuel: int,
                   items_choisis: list[bool]) -> tuple[int, set[int]]:
    """Renvoie la valeur optimale et un ensemble d'indices d'objets
    correspondant à une solution optimale compatible avec les choix fixés.

    items_choisis[i] indique si l'objet i est pris ou exclu.
    Par exemple [True, False, True] impose les objets 0 et 2,
    et interdit l'objet 1. Les autres choix restent libres.
    val_actuelle et poids_actuel sont les totaux des objets imposés.
    Les choix imposés sont supposés réalisables et les totaux cohérents.
    Pour résoudre l'instance entière : sad_exhaustif1(s, 0, 0, []).
    """
    raise NotImplementedError()



def afficher_solution(s: Sac_a_dos, sol: set[int]) -> None:
    """Affiche les objets sélectionnés et leurs caractéristiques globales."""
    print("Objets sélectionnés :", sorted(sol))
    print("Poids total :", sum(s.poids[i] for i in sol))
    print("Valeur totale :", s.valeur_solution(sol))


def main():
    fichiers = [
        "sad_4.txt",
        "sad_10.txt",
        "sad_20.txt",
        "sad_100.txt",
        "sad_500.txt"
    ]

    LIMITE_TAILLE_ALGO_EXHAUSTIF = 20

    for fichier in fichiers:
        s = lire_sad(fichier)

        print("=" * 60)
        print(f"Instance : {fichier}")
        print(f"Nombre d'objets : {s.N}")
        print(f"Capacité du sac : {s.W}")

        val_glouton = None
        val_dyn = None
        val_exhaustif = None

        # Algorithme glouton
        print("\n--- Algorithme glouton ---")
        try:
            val_glouton, sol = glouton(s)
            print("Valeur obtenue :", val_glouton)
            afficher_solution(s, sol)
        except NotImplementedError:
            print("Non implémenté")

        # Programmation dynamique
        print("\n--- Programmation dynamique ---")
        try:
            f = solution_dynamique(s)
            val_dyn = f[s.N][s.W]
            print("Valeur optimale :", val_dyn)

            try:
                sol = calcul_solution_optimale_dyn(s, f)
                afficher_solution(s, sol)
            except NotImplementedError:
                print("Reconstruction non implémentée")

        except NotImplementedError:
            print("Non implémenté")

        # Algorithme exhaustif
        print("\n--- Algorithme exhaustif ---")
        if s.N <= LIMITE_TAILLE_ALGO_EXHAUSTIF:
            try:
                val_exhaustif, sol = sad_exhaustif1(s, 0, 0, [])
                print("Valeur optimale :", val_exhaustif)
                afficher_solution(s, sol)
            except NotImplementedError:
                print("Non implémenté")
        else:
            print("Instance trop grande pour cet algorithme")

        # Comparaison des résultats
        print("\n--- Comparaison ---")

        optimum = val_dyn
        if optimum is None:
            optimum = val_exhaustif

        if val_glouton is not None and optimum is not None:
            if optimum > 0:
                ratio = 100 * val_glouton / optimum
                print(f"Glouton / Optimal : {ratio:.2f} %")
                print(f"Écart à l'optimum : {optimum - val_glouton}")

        if val_dyn is not None and val_exhaustif is not None:
            if val_dyn == val_exhaustif:
                print("Les deux algorithmes exacts concordent.")
            else:
                print("ERREUR : les algorithmes exacts divergent.")

        print()


if __name__ == "__main__":
    main()