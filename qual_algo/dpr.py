import random
import unittest


def maximum_naif(tab):
    max = tab[0]
    for elt in tab:
        if elt > max:
            max = elt
    return max

def maximum_dpr(tab):
    if len(tab)==1:
        return tab[0]
    
    m = len(tab)//2
    max1 = maximum_dpr(tab[:m])
    max2 = maximum_dpr(tab[m:])

    if max1 > max2:
        return max1
    else:
        return max2
    
def somme_naif(tab):
    somme = 0
    for elt in tab:
        somme += elt
    return somme

def somme_dpr(tab):
    if len(tab)==1:
        return tab[0]

    m = len(tab)//2
    sum1 = somme_dpr(tab[:m])
    sum2 = somme_dpr(tab[m:])

    return sum1 + sum2

def somme_maximale_naif(tab):
    """
    Proposer un algorithme de type Diviser pour Régner pour trouver, étant donné un tableau
    d'entiers positifs tab, le sous-tableau (en un seul bloc) tab[i:j] dont la somme est maximale.
    Donner la complexité et comparer avec l'algorithme naïf.
    """
    somme = []
    for d in range(len(tab)):
        somme_temp = [tab[d]]
        for f in range(d+1, len(tab)):
            if sum(somme_temp) + tab[f] < sum(somme_temp):
                break
            somme_temp.append(tab[f])
        if sum(somme_temp) > sum(somme):
            somme = somme_temp
    return sum(somme)
        

def somme_max_st_dpr(tab):
    """Complexité O(n log(n))"""
    
    if len(tab) == 0:
        return 0

    if len(tab) == 1:
        return tab[0]

    moitie = len(tab)//2
    tab2 = tab[moitie:]
    tab1 = tab[:moitie]
    m1 = somme_max_st_dpr(tab1)

    #ST Type2
    m2 = somme_max_st_dpr(tab2)

    #ST type 3
    somme_temporaire = tab[moitie-1] 
    for i in range(moitie, -1, -1):
        if sum(tab[moitie:i]) > somme_temporaire:
            somme_temporaire = sum(tab[moitie:i])
    max_part1 = somme_temporaire

    somme_temporaire = tab[moitie] 
    for k in range(moitie, len(tab)):
        if sum(tab[moitie:k]) > somme_temporaire:
            somme_temporaire = sum(tab[moitie:k])
    max_part2 = somme_temporaire

    max_st3 = max_part1 + max_part2
    print(m1, m2, max_st3)
    return max(m1, m2, max_st3)

# Utilitaire binaire 
def completer_binaire(binaire:list, longueur:int):
    """Complète une liste binaire avec des zéros à gauche pour atteindre une longueur donnée."""
    if len(binaire) > longueur:
        return binaire
    return [0] * (longueur - len(binaire)) + binaire

def decimal_vers_binaire(nombre):
    """Convertit un entier positif ou nul en liste de bits, du plus fort au plus faible."""
    if nombre < 0:
        raise ValueError("Le nombre doit etre positif ou nul")
    if nombre < 2:
        return [nombre]

    bits = decimal_vers_binaire(nombre // 2)
    bits.append(nombre % 2)
    return bits

def mult_puissance_2(b:list, k:int) -> list:
    """Multiplie une liste binaire par 2^k en ajoutant k zéros à droite."""
    if k < 0:
        raise ValueError("k doit être un entier positif ou nul")
    return b + [0] * k

def multiplication_basique_binaire(binaire1:list, binaire2: list) -> list:
    """Multiplication de binaires d'ordre O(n²)"""
    if any(bit not in (0, 1) for bit in binaire1 + binaire2):
        raise ValueError("Les binaires doivent contenir uniquement des 0 ou des 1")

    if len(binaire1) > len(binaire2):
        binaire2 = completer_binaire(binaire2, len(binaire1))
    elif len(binaire2) > len(binaire1):
        binaire1 = completer_binaire(binaire1, len(binaire2))

    resultat = [0]
    for i in range(len(binaire2)):
        if binaire2[-(i + 1)] == 1:
            resultat = addition_binaire_dpr(resultat, mult_puissance_2(binaire1, i))
    return resultat


# addition binaire avec Diviser pour Régner
def addition_binaire_dpr(binaire1, binaire2):
    """Additionne deux listes binaires ecrites"""
    if any(bit not in (0, 1) for bit in binaire1 + binaire2):
        raise ValueError("Les listes doivent contenir uniquement des 0 ou des 1")

    longueur = max(len(binaire1), len(binaire2), 1)
    binaire1 = [0] * (longueur - len(binaire1)) + binaire1
    binaire2 = [0] * (longueur - len(binaire2)) + binaire2

    def additionner_parties(bits1, bits2, retenue):
        if len(bits1) == 1:
            total = bits1[0] + bits2[0] + retenue
            return [total % 2], total // 2

        milieu = len(bits1) // 2
        partie_droite, retenue_droite = additionner_parties(
            bits1[milieu:], bits2[milieu:], retenue
        )
        partie_gauche, retenue_finale = additionner_parties(
            bits1[:milieu], bits2[:milieu], retenue_droite
        )
        return partie_gauche + partie_droite, retenue_finale

    resultat, retenue = additionner_parties(binaire1, binaire2, 0)
    if retenue:
        resultat = [retenue] + resultat

    while len(resultat) > 1 and resultat[0] == 0:
        resultat.pop(0)
    return resultat






    



def normaliser(b: list) -> list:
    """Supprime les zéros inutiles en tête.
    Le résultat contient toujours au moins un bit.
    """
    i = 0

    while i < len(b) - 1 and b[i] == 0:
        i += 1

    return b[i:]

#6) multiplication DPR "naïve"
def multiplication_dpr_naive(a: list, b: list)-> list:
    """effectue la multiplication entre a et b"""

    #si a et b pas de même taille on complète
    n = max(len(a),len(b))
    a = completer_binaire(a,n)
    b = completer_binaire(b,n)
    
    #cas d'arrêt
    if n==1:
        resultat:list = [ a[0] * b[0] ]
        return resultat

    n1 = n//2
    n0 = n - n//2
    a1, a0 = a[:n1], a[n1:]
    b1, b0 = b[:n1], b[n1:]

    a1b1 = multiplication_dpr_naive(a1, b1)
    resultat = mult_puissance_2(a1b1, 2*n0)
    a0b1 = multiplication_dpr_naive(a0,b1)
    a1b0 = multiplication_dpr_naive(a1,b0)
    somme = addition_binaire_dpr(a0b1, a1b0)
    temp = mult_puissance_2(somme, n0)
    resultat = addition_binaire_dpr(resultat, temp)
    a0b0 = multiplication_dpr_naive(a0,b0)
    resultat = addition_binaire_dpr(resultat, a0b0)

    return resultat




    

# 7) soustraction de binaires

def sub(b1: list, b2:list)-> list:
    """renvoie la soustraction b1 - b2
    on suppose que b1 >= b2
    """
    #on les met à la même longueur
    n = max(len(b1),len(b2))
    b1 = completer_binaire(b1,n)
    b2 = completer_binaire(b2,n)

    retenue = 0
    resultat:list = [0]*n
    for i in range(n-1,-1,-1):
        res = b1[i] - b2[i] - retenue
        if res < 0:
             res += 2
             retenue = 1
        else:
             retenue = 0
        resultat[i] = res
    return normaliser(resultat)


#8) multiplication Karatsuba

def multiplication_karatsuba(a: list, b: list)-> list:
    """effectue la multiplication entre a et b avec la technique 
    karatsuba"""
    
    """effectue la multiplication entre a et b"""

    #si a et b pas de même taille on complète
    n = max(len(a),len(b))
    a = completer_binaire(a,n)
    b = completer_binaire(b,n)
    
    #cas d'arrêt
    if n==1:
        resultat:list = [ a[0] * b[0] ]
        return resultat

    n1 = n//2
    n0 = n - n//2
    a1, a0 = a[:n1], a[n1:]
    b1, b0 = b[:n1], b[n1:]

    a1b1 = multiplication_karatsuba(a1, b1)
    a0b0 = multiplication_karatsuba(a0,b0)
    
    grand_A = multiplication_karatsuba(addition_binaire_dpr(a0,a1), addition_binaire_dpr(b0, b1))
    grand_A = sub(grand_A, a0b0)
    grand_A = sub(grand_A, a1b1)

    resultat = addition_binaire_dpr(mult_puissance_2(a1b1, 2*n0), a0b0)
    resultat = addition_binaire_dpr(resultat, mult_puissance_2(grand_A, n0))

    return resultat













class TestFile(unittest.TestCase):
    def test_maxi_dpr(self):
        for N in [1, 2, 5, 10, 50, 100, 500, 1000]:
            for elt in range(100):
                tab = [random.randint(1, 10000) for i in range(N)]
                self.assertEqual(maximum_dpr(tab), max(tab))
    def test_somme_dpr(self):
        for N in [1, 2, 5, 10, 50, 100, 500, 1000]:
            for elt in range(100):
                tab = [random.randint(1, 10000) for i in range(N)]
                self.assertEqual(somme_dpr(tab), sum(tab))     
            
    def test_addition(self):
        for i in range(1000):
            for j in range(1000):
                b = addition_binaire_dpr(decimal_vers_binaire(i), decimal_vers_binaire(j))
                self.assertEqual(decimal_vers_binaire(i + j), b)
    
    def test_multiplication(self):
        for i in range(100):
            for j in range(100):
                b = multiplication_dpr_naive(decimal_vers_binaire(i), decimal_vers_binaire(j))
                self.assertEqual(decimal_vers_binaire(i * j), b)

    def test_multiplication_karatsuba(self):
        for i in range(100):
            for j in range(100):
                b = multiplication_karatsuba(decimal_vers_binaire(i), decimal_vers_binaire(j))
                self.assertEqual(decimal_vers_binaire(i * j), b)
    
    """def test_somme_max_dpr(self):
            for N in [1, 2, 5, 10, 50, 100, 500, 1000]:
                for elt in range(100):
                    tab = [random.randint(1, 10000) for i in range(N)]
                    self.assertEqual(somme_maximale_naif(tab), somme_max_st_dpr(tab))  """



    

tab = [-4, 3, -1, 5, -10, 2, 1, -3]

if __name__ == '__main__':
    unittest.main()
