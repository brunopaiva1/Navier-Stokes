import matplotlib
matplotlib.use('TkAgg')
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import animation
from scipy.special import zeta

def animate_riemann_zeta():
    T_MAX = 60
    NUM_PONTOS = 3000
    INTERVALO_MS = 1

    t_vals = np.linspace(0, T_MAX, NUM_PONTOS)
    s_vals = 0.5 + 1j * t_vals
    z_vals = zeta(s_vals)
    
    real_full = np.real(z_vals)
    imag_full = np.imag(z_vals)

    fig, ax = plt.subplots(figsize=(9, 9))
    
    ax.set_xlim([-2.5, 3.5])
    ax.set_ylim([-3, 3])

    ax.spines['left'].set_position('zero')
    ax.spines['bottom'].set_position('zero')
    ax.spines['right'].set_color('none')
    ax.spines['top'].set_color('none')
    ax.xaxis.set_ticks_position('bottom')
    ax.yaxis.set_ticks_position('left')
    ax.grid(True, which='both', linestyle='--', linewidth=0.5, alpha=0.7)
    
    ax.set_title(r'Função Zeta: $\zeta(1/2 + it)$', fontsize=14, pad=20)
    ax.set_xlabel(r'Re $\zeta$', fontsize=12, loc='right')
    ax.set_ylabel(r'Im $\zeta$', fontsize=12, loc='top')

    line, = ax.plot([], [], 'r-', linewidth=1.5, alpha=0.8)
    head_point, = ax.plot([], [], 'ro', markersize=6, markeredgecolor='yellow')
    time_text = ax.text(0.05, 0.95, '', transform=ax.transAxes, fontsize=12, bbox=dict(facecolor='white', alpha=0.7))

    def init():
        line.set_data([], [])
        head_point.set_data([], [])
        time_text.set_text('')
        return line, head_point, time_text

    def update(frame):
        line.set_data(real_full[:frame], imag_full[:frame])
        
        current_x = real_full[frame]
        current_y = imag_full[frame]
        head_point.set_data([current_x], [current_y])
        
        current_t = t_vals[frame]
        time_text.set_text(f't = {current_t:.2f}i')
        
        return line, head_point, time_text

    ani = animation.FuncAnimation(
        fig, 
        update, 
        frames=NUM_PONTOS, 
        init_func=init,
        interval=INTERVALO_MS, 
        blit=True,
        repeat=False
    )

    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    animate_riemann_zeta()