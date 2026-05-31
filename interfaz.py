import tkinter as tk
from tkinter import messagebox
import numpy as np

# Importamos las funciones de nuestros otros módulos
from calculos import metodo_newton_raphson, metodo_biseccion
from simulacion import ejecutar_simulacion

def iniciar_interfaz():
    root = tk.Tk()
    root.title("Simulador de Intercepción")
    root.geometry("350x520")
    root.configure(padx=20, pady=20)

    # --- Elementos de la GUI ---
    tk.Label(root, text="Posición inicial X (D):").pack()
    entry_D = tk.Entry(root)
    entry_D.insert(0, "100")
    entry_D.pack(pady=5)

    tk.Label(root, text="Altura inicial Y (h):").pack()
    entry_h = tk.Entry(root)
    entry_h.insert(0, "50")
    entry_h.pack(pady=5)

    tk.Label(root, text="Velocidad v:").pack()
    entry_v = tk.Entry(root)
    entry_v.insert(0, "30")
    entry_v.pack(pady=5)

    tk.Label(root, text="Ángulo ϕ (grados):").pack()
    entry_phi = tk.Entry(root)
    entry_phi.insert(0, "45")
    entry_phi.pack(pady=5)

    tk.Label(root, text="Tiempo de retraso T:").pack()
    entry_T = tk.Entry(root)
    entry_T.insert(0, "1.5")
    entry_T.pack(pady=5)

    tk.Label(root, text="Coord. X de colisión (Xc):", font=("Arial", 9, "bold")).pack()
    entry_Xc = tk.Entry(root)
    entry_Xc.insert(0, "40")
    entry_Xc.pack(pady=5)

    lbl_resultado = tk.Label(root, text="Ingrese parámetros para simular.", justify=tk.LEFT)

    # --- Lógica de cálculo al presionar el botón ---
    def procesar_datos():
        try:
            D = float(entry_D.get())
            h = float(entry_h.get())
            v = float(entry_v.get())
            phi_deg = float(entry_phi.get())
            T = float(entry_T.get())
            Xc = float(entry_Xc.get())
        except ValueError:
            messagebox.showerror("Error", "Ingrese valores numéricos válidos.")
            return

        g = 9.81
        phi_rad = np.radians(phi_deg)

        if Xc > D or Xc < 0:
            messagebox.showerror("Error", "La coordenada X de colisión debe estar entre 0 y D.")
            return

        # 1. Llamada al módulo de cálculos
        t_inicial_estimado = (D - Xc) / (v * np.cos(phi_rad) + 1e-5)
        
        tc_nr = metodo_newton_raphson(t_inicial_estimado, D, v, phi_rad, Xc)
        tc_bisec = metodo_biseccion(0, t_inicial_estimado + 10, D, v, phi_rad, Xc)
        
        tc = tc_nr if tc_nr is not None else tc_bisec
        
        if tc is None or tc <= T:
            messagebox.showerror("Error", "Colisión imposible con estos parámetros.")
            return

        # 2. Cálculos físicos dependientes de tc
        Yc = h + v * np.sin(phi_rad) * tc - 0.5 * g * tc**2
        
        if Yc < 0:
            messagebox.showerror("Error", "La colisión ocurriría bajo tierra (Y < 0). Pruebe otra Xc.")
            return

        u_x = Xc / (tc - T)
        u_y = (Yc + 0.5 * g * (tc - T)**2) / (tc - T)
        
        u_mag = np.sqrt(u_x**2 + u_y**2)
        theta_rad = np.arctan2(u_y, u_x)
        theta_deg = np.degrees(theta_rad)

        # 3. Mostrar resultados
        lbl_resultado.config(text=f"Resultados:\nAltura Yc: {Yc:.2f} m\nVeloc. inicial u: {u_mag:.2f} m/s\nÁngulo θ: {theta_deg:.2f}°\nTiempo intercepción: {tc:.2f} s")

        # 4. Llamada al módulo de simulación
        ejecutar_simulacion(D, h, v, phi_rad, T, Xc, tc, u_mag, theta_rad, Yc)

    btn_calcular = tk.Button(root, text="Calcular y Simular", command=procesar_datos, bg="#4CAF50", fg="white")
    btn_calcular.pack(pady=15)
    
    lbl_resultado.pack()

    root.mainloop()