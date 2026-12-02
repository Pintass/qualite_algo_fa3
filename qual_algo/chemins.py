#########################################################
# TP INFO BUT3 - Qualité Algo - Programmation Dynamique #
#########################################################

#pcc = plus court chemin

def pcc_ascendant(mat : list[list[int]]) -> list[list[int]]:
    """renvoie la matrice "f" des longueurs optimales
    des chemins de la case (0,0) à la case (n-1,m-1)
    si mat possède n lignes et m colonnes
    procède ligne par ligne, de gauche à droite
    et de haut en bas

    Args:
        mat: matrice d'entiers du coût de chaque case
    """
    matrice_couts = []
    for y_coord in range(len(mat)): #listes verticales
        
        y = mat[y_coord]
        ligne_temp = []
        for coord_x in range(0, len(y), 1): 
            if coord_x == 0:
                if len(ligne_temp) == 0 and len(matrice_couts) == 0: #cas de la cellule (0,0)
                    c = y[coord_x]
                else: # cas des cellules en (x, 0)
                    c = matrice_couts[y_coord-1][0] + y[coord_x]

                ligne_temp.append(c)
                last_nb = c

            else: 
                c_gauche = last_nb + y[coord_x]
                if y_coord == 0:
                    c = c_gauche
                else:
                    c_haut = matrice_couts[y_coord-1][coord_x] + y[coord_x] 
                    if c_gauche > c_haut : # test si la cellule de gauche est moins complète
                        c = c_haut
                    else: 
                        c = c_gauche

                last_nb = c
                ligne_temp.append(c)


        matrice_couts.append(ligne_temp)

    return matrice_couts

            

def chemin_optimal(f : list[list[int]])-> list[tuple[int]]:
    """Renvoie un chemin optimal à partir de la matrice des résultats "f"

    Args:
        f (list[list[int]]): matrice des longueurs optimales,
            déjà calculée

    Returns:
        list[tuple[int]]: suite de sommets 
            du chemin ex: [(0,0),(0,1),(1,1),(2,1),...]
    """
    # simplement pour l'affichage et la relecture)
    print("Chemin optimal de la matrice : \n")
    for i, x in enumerate(f):
        print(i, x)

    nb_lignes = len(f)
    nb_cols = len(f[0])
    point_depart = (nb_cols-1, nb_lignes-1)

    chemin = []
    chemin.append(point_depart)

    point_actuel = point_depart
    while point_actuel != (0,0):
        coord_x = point_actuel[0]
        coord_y = point_actuel[1]
        direction = None

        # on tente de déterminer la direction 
        # cas des bords
        if coord_x == 0:
            direction = "haut"
        elif coord_y == 0:
            direction = "gauche"

        else: # cas où l'on peut aller à gauche ou en haut
            valeur_gauche = f[coord_y][coord_x-1]
            valeur_top = f[coord_y-1][coord_x]

            # cas où l'on va à gauche
            if valeur_gauche < valeur_top:
                print("Valeurs : \n")
                print(valeur_gauche, valeur_top)
                print("Donc direction Gauche", f"- New point : ({coord_x-1}, {coord_y})\n")
                direction = "gauche"

            # cas où l'on va en haut
            else:
                print("Valeurs : \n")
                print(valeur_gauche, valeur_top)
                print("Donc direction Haut", f"- New point : ({coord_x}, {coord_y-1})\n")
                direction = "haut"

        if direction == "gauche": # on applique les redirections
            point_actuel = (coord_x-1, coord_y)
            chemin.append(point_actuel)
        else:
            point_actuel = (coord_x, coord_y-1)
            chemin.append(point_actuel)

    # on reverse la liste après tous les append
    chemin.reverse()
    return chemin


def pcc_descendant(mat, i,j, memo={}):
    """renvoie la longueur du plus court chemin de (0,0) à (i,j)
    calcul descendant avec memoïsation

    Args:
        mat (_type_): matrice entière
        i : entier
        j : entier
        memo (dict, optional): mémoïsation
    """

    if (i, j) in memo:
        return memo[(i,j)]

    if i==0 and j==0:
        res = mat[0][0]
    elif i==0:
        res = mat[0][j] + pcc_descendant(mat, i, j-1, memo)
    elif j==0:
        res = mat[i][0] + pcc_descendant(mat, i-1, j, memo)
    else:
        res = mat[i][j] + min(pcc_descendant(mat, i, j-1, memo), pcc_descendant(mat, i-1, j, memo))
    memo[(i,j)] = res
    return res
  


def pcc_special(mat):
    """Exemple de problème du cours où on peut aller
    une fois vers le haut dans la matrice.
    Renvoie un couple de matrices pour f(i,j,0) et f(i,j,1)
    f(i,j,0) = plus court chemin jusqu'en (i,j) en ayant utilisé le "pouvoir" (aller en haut)
    f(i,j,1) = plus court chemin jusqu'en (i,j) sans avoir utilisé le "pouvoir" (aller en haut)
    
    Args:
        mat list[list[int]]: matrice des coûts
    """
    tab_ss_pouvoir = pcc_ascendant(mat)

    for i in range(len(mat)):
        for j in range(len(mat[0])):

            res = float('inf') # = + l'infini 
            if i == 0 and j == 0:
                res = 0 #chemin trivial
            if i > 0:
                res = min(res, f1[i-1][j])
            if j > 0:
                res = min(res, f1[i][j-1])
            if i < len(mat)-1:
                res = min(res; f0[i+1][j]) #cas d'utilisatioon du pouvoir
    
    return f1



# matrices du cours

mat1 = [[2,-1,3,0,2,1],
    [1,1,1,-2,-2,2],
    [-2,10,7,-1,3,3],
    [4,-3,-1,1,-3,2],
    [2,4,4,12,4,1],
    [-10,1,0,8,-4,0]]


# matrice pour le pcc "spécial"
mat_special = [[1,5,0,1,0],
               [2,1,1,8,1],
               [7,4,3,9,1]]

m = pcc_ascendant(mat1)
m_entier = pcc_descendant(mat1, len(mat1)-1, len(mat1)-1)
print(m_entier)
print("chemin final :\n", chemin_optimal(m)) 


