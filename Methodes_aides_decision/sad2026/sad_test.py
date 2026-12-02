"""TP : problème du sac à dos 0/1.
Fichier de tests
Exécution des tests : python sad_tests.py
"""

import unittest
from sad import (Sac_a_dos, glouton, solution_dynamique,
                         calcul_solution_optimale_dyn, sad_exhaustif1)

# ============================================================
# Tests unitaires 
# ============================================================

def creer_instance(W: int, objets: list[tuple[int, int]]) -> Sac_a_dos:
    """Construit une instance à partir de couples (valeur, poids)."""
    s = Sac_a_dos(len(objets), W)
    for i, (valeur, poids) in enumerate(objets):
        s.val[i] = valeur
        s.poids[i] = poids
    return s

def verifier_solution(test, s, sol, valeur_attendue):
    """Vérifie le type, les indices, le poids et la valeur d'une solution."""
    test.assertIsInstance(sol, set)
    test.assertTrue(all(type(i) is int and 0 <= i < s.N for i in sol))
    test.assertLessEqual(sum(s.poids[i] for i in sol), s.W)
    test.assertEqual(s.valeur_solution(sol), valeur_attendue)


def verifier_resultat(test, s, resultat, valeur_attendue):
    """Vérifie un couple (valeur, solution) et renvoie la solution."""
    test.assertIsInstance(resultat, tuple)
    test.assertEqual(len(resultat), 2)
    valeur, sol = resultat
    test.assertIsInstance(valeur, int)
    test.assertEqual(valeur, valeur_attendue)
    verifier_solution(test, s, sol, valeur)
    return sol


class TestGlouton(unittest.TestCase):
    def test_contre_exemple(self):
        s = creer_instance(50, [(60, 10), (100, 20), (120, 30)])
        verifier_resultat(self, s, glouton(s), 160)  # optimum : 220

    def test_objet_trop_lourd(self):
        s = creer_instance(3, [(100, 4), (5, 2), (2, 1)])
        verifier_resultat(self, s, glouton(s), 7)

    def test_egalite_rapports(self):
        s = creer_instance(4, [(6, 3), (8, 4)])
        verifier_resultat(self, s, glouton(s), 6)

    def test_cas_limites(self):
        for W, objets, attendu in [
            (5, [], 0), (0, [(6, 2)], 0), (5, [(6, 2), (4, 3)], 10)
        ]:
            with self.subTest(W=W, objets=objets):
                s = creer_instance(W, objets)
                verifier_resultat(self, s, glouton(s), attendu)


class TestDynamique(unittest.TestCase):
    def test_tableau_complet(self):
        s = creer_instance(5, [(6, 2), (10, 3), (12, 4)])
        attendu = [
            [0, 0, 0, 0, 0, 0],
            [0, 0, 6, 6, 6, 6],
            [0, 0, 6, 10, 10, 16],
            [0, 0, 6, 10, 12, 16],
        ]
        self.assertEqual(solution_dynamique(s), attendu)

    def test_contre_exemple_glouton(self):
        s = creer_instance(50, [(60, 10), (100, 20), (120, 30)])
        self.assertEqual(solution_dynamique(s)[s.N][s.W], 220)

    def test_objet_non_reutilisable(self):
        s = creer_instance(6, [(5, 2)])
        self.assertEqual(solution_dynamique(s), [[0] * 7, [0, 0, 5, 5, 5, 5, 5]])

    def test_cas_limites(self):
        self.assertEqual(solution_dynamique(creer_instance(3, [])), [[0] * 4])
        self.assertEqual(solution_dynamique(creer_instance(0, [(6, 2)])), [[0], [0]])
        self.assertEqual(solution_dynamique(creer_instance(1, [(6, 2)])), [[0, 0], [0, 0]])


class TestReconstruction(unittest.TestCase):
    def verifier_solution(self, s, f, valeur_attendue):
        sol = calcul_solution_optimale_dyn(s, f)
        verifier_solution(self, s, sol, valeur_attendue)

    def test_optimum_unique(self):
        s = creer_instance(5, [(6, 2), (10, 3), (12, 4)])
        # Tableau fourni explicitement : le test ne dépend pas de solution_dynamique.
        f = [[0, 0, 0, 0, 0, 0], [0, 0, 6, 6, 6, 6],
             [0, 0, 6, 10, 10, 16], [0, 0, 6, 10, 12, 16]]
        self.verifier_solution(s, f, 16)

    def test_optima_multiples(self):
        s = creer_instance(2, [(5, 2), (5, 2)])
        self.verifier_solution(s, [[0, 0, 0], [0, 0, 5], [0, 0, 5]], 5)

    def test_solution_vide(self):
        s = creer_instance(1, [(5, 2)])
        self.verifier_solution(s, [[0, 0], [0, 0]], 0)


class TestExhaustif(unittest.TestCase):
    def test_optimum(self):
        s = creer_instance(50, [(60, 10), (100, 20), (120, 30)])
        verifier_resultat(self, s, sad_exhaustif1(s, 0, 0, []), 220)

    def test_choix_imposes(self):
        s = creer_instance(5, [(6, 2), (10, 3), (12, 4)])
        for choix, valeur, poids, attendu in [
            ([True], 6, 2, 16), ([False], 0, 0, 12),
            ([True, False], 6, 2, 6), ([True, True, False], 16, 5, 16),
        ]:
            with self.subTest(choix=choix):
                sol = verifier_resultat(self, s,
                                         sad_exhaustif1(s, valeur, poids, choix),
                                         attendu)
                for i, pris in enumerate(choix):
                    self.assertEqual(i in sol, pris)

    def test_cas_limites(self):
        for W, objets, attendu in [
            (5, [], 0), (0, [(6, 2)], 0), (5, [(6, 2), (4, 3)], 10)
        ]:
            with self.subTest(W=W, objets=objets):
                s = creer_instance(W, objets)
                verifier_resultat(self, s, sad_exhaustif1(s, 0, 0, []), attendu)

    def test_optima_multiples(self):
        s = creer_instance(2, [(5, 2), (5, 2)])
        verifier_resultat(self, s, sad_exhaustif1(s, 0, 0, []), 5)



if __name__ == "__main__":
    unittest.main(verbosity=2)
