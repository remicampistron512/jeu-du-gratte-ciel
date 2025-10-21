#!/usr/bin/env python
# -*- coding: utf-8 -*-

import random
import time


def is_valid_positive_integer(int_str):
    """Retourne True si int_str représente un nombre entier valide > 0,
    en supprimant les éventuels espaces en début et fin de chaîne."""
    cleaned_int_str = int_str.strip()
    return cleaned_int_str.isdigit() and int(cleaned_int_str) > 0


def input_handling():
    puzzle_size = None
    puzzle_size = input("Rentrer une taille de grille: ")
    if is_valid_positive_integer(puzzle_size):
        puzzle_size = int(puzzle_size)
    else:
        print("Merci d'entrer un entier > 0")

    if puzzle_size is None:
        puzzle_size = input_handling()

    return puzzle_size



def get_skyscraper_hints(position,skyscraper_solution_matrix):
    """
    Génère chaque ligne d'indice selon la grille de solution fournie
    :param position: placement de la ligne d'indice
    :param skyscraper_solution_matrix: une matrice représentant la grille solution
    :return: une matrice d'indice
    """
    # On parcourt la matrice solution pour récupérer les indices se trouvant sur les côtés, le sens de parcours change selon la position
    # des indices. 
    # Les indices du haut se déroulent de colonne en colonne de haut en bas
    # les indices de droite se déroulent de droite a gauche et de haut en bas
    # les indices du bas se déroulent de colonne en colonne de bas en haut
    # les indices de gauche se déroulent de gauche a droite et de bas en haut.
    
    hints = []
    match position:
        case "top":
            for col in range(len(skyscraper_solution_matrix[0])):
                largest_height = 0
                visible_buildings = 0
                for row in range(len(skyscraper_solution_matrix)):
                    if skyscraper_solution_matrix[row][col] > largest_height:
                        visible_buildings += 1
                        largest_height = skyscraper_solution_matrix[row][col]
                hints.append(visible_buildings)


        case "right":
            for row in skyscraper_solution_matrix:
                largest_height = 0
                visible_buildings = 0
                for col in reversed(row):
                    if col > largest_height:
                        visible_buildings += 1
                        largest_height = col

                hints.append(visible_buildings)

        case "bottom":
            for col in range(len(skyscraper_solution_matrix[0])):
                largest_height = 0
                visible_buildings = 0
                for row in reversed(range(len(skyscraper_solution_matrix))):
                    if skyscraper_solution_matrix[row][col] > largest_height:
                        visible_buildings += 1
                        largest_height = skyscraper_solution_matrix[row][col]

                hints.append(visible_buildings)

        case "left":
            for row in skyscraper_solution_matrix:
                largest_height = 0
                visible_buildings = 0
                for col in row:
                    if col > largest_height:
                        visible_buildings += 1
                        largest_height = col
                hints.append(visible_buildings)

    return hints


def create_latin_square(n):
    """
    Permet de générer une grille solution, on utilise une permutation circulaire pour y arriver
    :param n: la largeur de la grille que l'on souhaite créer
    :return: la matrice générée
    """
    matrix = []
    # la premiere ligne est aleatoire
    row = random.sample(range(1,n+1),n)

    for _ in range(n):
        matrix.append(list(row))
        # permutation de la liste : concatène tous les elements sauf le premier avec le dernier element,
        row = row[1:] + row[:1]

    return matrix



def skyscraper_grid():
    start_time = time.time()
    skyscraper_solution_matrix = (create_latin_square(4))

    hints_top = get_skyscraper_hints("top", skyscraper_solution_matrix)
    hints_right = get_skyscraper_hints("right", skyscraper_solution_matrix)
    hints_bottom = get_skyscraper_hints("bottom", skyscraper_solution_matrix)
    hints_left = get_skyscraper_hints("left", skyscraper_solution_matrix)

    row_count = 0
    solution = True

    for row in skyscraper_solution_matrix:

        col_content = ""
        col_count = 0
        col_hint_top_content = ""
        col_hint_left_content = ""
        col_hint_right_content = ""
        col_hint_bottom_content = ""
        col_hint_top_count = 0
        col_hint_bottom_count = 0

        if row_count < 1:
            # on est dans la premiere ligne, on affiche la ligne d'indices du haut
            for col_hint_top in hints_top:
                if col_hint_top_count == 0:
                    # première colonne
                    col_hint_top_content += "    " + str(col_hint_top)  + " | "
                elif col_hint_top_count == len(hints_top)-1:
                    # dernière colonne
                    col_hint_top_content += str(col_hint_top)
                else:
                    col_hint_top_content += str(col_hint_top) + " | "

                col_hint_top_count +=1
            print (col_hint_top_content)

        for col in row:
            #on est dans la première colonne, on affiche l'item n de la ligne d'indices de gauche
            if col_count < 1:
                col_hint_left_content += str(hints_left[row_count])
                col_content += col_hint_left_content

            if not solution:
                #on affiche des cases vides pour la matrice a résoudre
                col_content += "|   "
            else:
                #on affiche le contenu de la matrice solution
                col_content += " | " + str(col)

            # on est dans la dernière colonne, on affiche l'item n de la ligne d'indice de droite
            if col_count == len(row) - 1:
                col_hint_right_content += str(hints_right[row_count])
                col_content += " | " + col_hint_right_content
            col_count += 1



        row_count += 1

        print(col_content)
        if row_count == len(skyscraper_solution_matrix):
            # on est dans la dernière ligne donc on affiche la ligne d'indice du bas

            for col_hint_bottom in hints_bottom:
                if col_hint_bottom_count == 0:
                    col_hint_bottom_content += "    " + str(col_hint_bottom) + " | "
                elif col_hint_bottom_count == len(hints_bottom) - 1:
                    col_hint_bottom_content += str(col_hint_bottom)
                else:
                    col_hint_bottom_content += str(col_hint_bottom) + " | "

                col_hint_bottom_count += 1
            print(col_hint_bottom_content)

    end_time = time.time()
    execution_time = end_time - start_time
    print(f"Execution Time: {execution_time:.6f} seconds")

if __name__ == "__main__":
    while True:
        if input_handling() is not None:
            skyscraper_grid()
            #print (get_arithmetic_sequence_sum(4,1,1))
            break
        else:
            input_handling()