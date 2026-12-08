# calib.py — tabelas de calibração por corrente de referência (geradas pela planta;
# no equipamento real, substituir pelos valores medidos nos ensaios 4 e 10)
I_SET = [7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]
X_CORTE_MM = [-2.36, -2.88, -3.27, -3.88, -4.39, -4.91, -5.66, -6.36, -6.77, -7.51, -8.17, -8.55, -9.13, -9.63]   # posição de corte: corrente zera 1 mm antes do centro
T_PARTIDA = [14720, 12455, 10846, 9636, 8693, 7933, 7307, 6784, 6339, 5956, 5625, 5334, 5079, 4852]   # us, do disparo até o projétil sair do sensor traseiro
T_ATRASO = [10104, 8518, 7371, 6426, 5691, 5083, 4529, 4064, 3711, 3350, 3040, 2808, 2569, 2366]   # us, da saída do sensor traseiro até a posição de corte
V_IMPACTO = [2.038, 2.61, 3.127, 3.6, 4.046, 4.468, 4.868, 5.239, 5.59, 5.916, 6.228, 6.526, 6.784, 7.007]   # m/s
EFD12 = [0.045, 0.0738, 0.1059, 0.1404, 0.1773, 0.2163, 0.2567, 0.2972, 0.3385, 0.3791, 0.4201, 0.4613, 0.4985, 0.5319]   # mJ/mm², ponteira Ø12
