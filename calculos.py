import numpy as np

def f_x(t, D, v, phi, Xc):
    """Función de posición X del Proyectil 1 igualada a cero (para buscar raíz)."""
    return (D - v * np.cos(phi) * t) - Xc

def df_x(t, v, phi):
    """Derivada de la función f_x respecto a t."""
    return -v * np.cos(phi)

def metodo_biseccion(a, b, D, v, phi, Xc, tol=1e-5, max_iter=100):
    """Método cerrado para encontrar el tiempo tc."""
    if f_x(a, D, v, phi, Xc) * f_x(b, D, v, phi, Xc) > 0:
        return None # No hay cambio de signo en el intervalo
    
    for _ in range(max_iter):
        c = (a + b) / 2.0
        if (b - a) / 2.0 < tol or f_x(c, D, v, phi, Xc) == 0:
            return c
        if f_x(c, D, v, phi, Xc) * f_x(a, D, v, phi, Xc) < 0:
            b = c
        else:
            a = c
    return (a + b) / 2.0

def metodo_newton_raphson(t0, D, v, phi, Xc, tol=1e-5, max_iter=100):
    """Método abierto para encontrar el tiempo tc (Convergencia cuadrática)."""
    t = t0
    for _ in range(max_iter):
        f_val = f_x(t, D, v, phi, Xc)
        df_val = df_x(t, v, phi)
        
        if abs(f_val) < tol:
            return t
        if df_val == 0:
            return None
            
        t = t - f_val / df_val
    return t