import math
import random

# Función de Himmelblau
def himmelblau(x, y):
    return (x**2 + y - 11)**2 + (x + y**2 - 7)**2


def simulated_annealing(
    temp_inicial=1000,
    temp_min=1e-3,
    alpha=0.99,
    max_iter=1000
):
    # Punto inicial aleatorio
    x = random.uniform(-6, 6)
    y = random.uniform(-6, 6)

    mejor_x, mejor_y = x, y
    mejor_valor = himmelblau(x, y)

    temperatura = temp_inicial
    historial = []

    while temperatura > temp_min:
        for _ in range(max_iter):
            # Generar vecino
            nuevo_x = x + random.uniform(-1, 1)
            nuevo_y = y + random.uniform(-1, 1)

            valor_actual = himmelblau(x, y)
            valor_nuevo = himmelblau(nuevo_x, nuevo_y)

            delta = valor_nuevo - valor_actual

            # Criterio de aceptación
            if delta < 0 or random.random() < math.exp(-delta / temperatura):
                x, y = nuevo_x, nuevo_y

                if valor_nuevo < mejor_valor:
                    mejor_x, mejor_y = nuevo_x, nuevo_y
                    mejor_valor = valor_nuevo

            historial.append(mejor_valor)

        temperatura *= alpha

    return mejor_x, mejor_y, mejor_valor, historial


# PROGRAMA PRINCIPAL
if __name__ == "__main__":
    x_opt, y_opt, f_opt, historial = simulated_annealing()

    print("Resultado del recocido simulado")
    print(f"x óptimo ≈ {x_opt:.4f}")
    print(f"y óptimo ≈ {y_opt:.4f}")
    print(f"f(x,y) ≈ {f_opt:.6f}")
