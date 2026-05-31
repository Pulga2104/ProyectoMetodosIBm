import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

def ejecutar_simulacion(D, h, v, phi_rad, T, Xc, tc, u_mag, theta_rad, Yc):
    """Ejecuta la animación de los proyectiles con ruido blanco (viento) y panel de datos."""
    g = 9.81
    dt = 0.05
    tiempos = np.arange(0, tc + dt, dt)
    
    x1_sim, y1_sim = [], []
    x2_sim, y2_sim = [], []
    
    # Velocidades iniciales
    v1_x, v1_y = -v * np.cos(phi_rad), v * np.sin(phi_rad)
    v2_x, v2_y = u_mag * np.cos(theta_rad), u_mag * np.sin(theta_rad)
    
    # Posiciones iniciales
    cur_x1, cur_y1 = D, h
    cur_x2, cur_y2 = 0.0, 0.0
    
    ruido_std = 0.8 # Aumentamos ligeramente para que sea más visible en la demo

    # Generación de la trayectoria con el método de Euler
    for t in tiempos:
        # Proyectil 1
        x1_sim.append(cur_x1)
        y1_sim.append(cur_y1)
        v1_x += np.random.normal(0, ruido_std) * dt
        v1_y += (-g + np.random.normal(0, ruido_std)) * dt
        cur_x1 += v1_x * dt
        cur_y1 += v1_y * dt
        
        # Proyectil 2
        if t >= T:
            x2_sim.append(cur_x2)
            y2_sim.append(cur_y2)
            v2_x += np.random.normal(0, ruido_std) * dt
            v2_y += (-g + np.random.normal(0, ruido_std)) * dt
            cur_x2 += v2_x * dt
            cur_y2 += v2_y * dt
        else:
            x2_sim.append(0)
            y2_sim.append(0)

    # Configuración de la figura y ejes
    fig, ax = plt.subplots(figsize=(9, 6))
    ax.set_xlim(-5, D + 15)
    
    # Ajustar límite Y para dar espacio al panel de texto si los proyectiles vuelan bajo
    limite_y = max(max(y1_sim), max(y2_sim))
    ax.set_ylim(0, limite_y + (limite_y * 0.3) + 10) 
    
    ax.set_title("Simulación de Intercepción con Perturbaciones de Viento", fontsize=12, fontweight='bold')
    ax.set_xlabel("Distancia Transversal X (m)")
    ax.set_ylabel("Altitud Y (m)")
    ax.grid(True, linestyle='--', alpha=0.7)

    # Elementos gráficos de la trayectoria
    line1, = ax.plot([], [], 'r-', linewidth=2, label="Proyectil 1 (Amenaza)")
    line2, = ax.plot([], [], 'b-', linewidth=2, label="Proyectil 2 (Interceptor)")
    punto1, = ax.plot([], [], 'ro', markersize=8)
    punto2, = ax.plot([], [], 'bo', markersize=8)
    
    # --- PANELES DE INFORMACIÓN EN PANTALLA ---
    # 1. Panel estático (Datos calculados y configuración del entorno)
    texto_estatico = (
        f"Datos Teóricos de Intercepción:\n"
        f"• Tiempo esperado (tc): {tc:.2f} s\n"
        f"• Punto de impacto: ({Xc:.1f}, {Yc:.1f}) m\n"
        f"• Retraso de disparo (T): {T:.2f} s\n"
        f"• Viento (Ruido Estocástico std): {ruido_std} m/s²"
    )
    ax.text(0.02, 0.95, texto_estatico, transform=ax.transAxes, fontsize=10,
            verticalalignment='top', bbox=dict(boxstyle='round', facecolor='white', alpha=0.8, edgecolor='gray'))

    # 2. Panel dinámico (Cronómetro que se actualizará en la animación)
    texto_tiempo = ax.text(0.02, 0.70, '', transform=ax.transAxes, fontsize=11, fontweight='bold', color='darkred',
                           bbox=dict(boxstyle='round', facecolor='lightyellow', alpha=0.8))

    # Marcador estático del punto de colisión teórico (una "X" verde)
    ax.plot(Xc, Yc, 'gx', markersize=12, markeredgewidth=2, label="Punto de Impacto Teórico")
    
    ax.legend(loc="upper right")

    # --- FUNCIONES DE ANIMACIÓN ---
    def init():
        line1.set_data([], [])
        line2.set_data([], [])
        punto1.set_data([], [])
        punto2.set_data([], [])
        texto_tiempo.set_text('')
        return line1, line2, punto1, punto2, texto_tiempo

    def animate(i):
        line1.set_data(x1_sim[:i], y1_sim[:i])
        punto1.set_data([x1_sim[i]], [y1_sim[i]])
        
        if tiempos[i] >= T:
            line2.set_data(x2_sim[:i], y2_sim[:i])
            punto2.set_data([x2_sim[i]], [y2_sim[i]])
        
        # Actualizar el cronómetro en pantalla
        estado = "ESPERANDO..." if tiempos[i] < T else "INTERCEPTOR EN VUELO"
        texto_tiempo.set_text(f'Reloj de Simulación: {tiempos[i]:.2f} s\nEstado: {estado}')
        
        return line1, line2, punto1, punto2, texto_tiempo

    # Ejecutar animación
    ani = animation.FuncAnimation(fig, animate, init_func=init, frames=len(tiempos), interval=50, blit=True)
    plt.show()