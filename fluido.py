import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import axes3d
import pandas as pd
import numpy as np

def plotar_fluido_3d():
    print("--- Visualizador Navier-Stokes Python ---")
    
    try:
        df = pd.read_csv('fluido_output.csv')
        print(f"Dados carregados: {len(df)} pontos.")
    except FileNotFoundError:
        print("Erro: Arquivo 'fluido_output.csv' não encontrado.")
        print("Execute o código C++ primeiro!")
        return

    x = df['x'].values
    y = df['y'].values
    z = df['z'].values
    u = df['u'].values
    v = df['v'].values
    w = df['w'].values

    fig = plt.figure(figsize=(12, 10))
    ax = fig.add_subplot(111, projection='3d')

    ax.set_title(r"Simulação Navier-Stokes: Vórtice de Taylor-Green" + "\n" +
                 r"$\mathbf{u}(x,y,z)$ gerado em C++", fontsize=15)

    magnitude = np.sqrt(u**2 + v**2 + w**2)
    
    magnitude[magnitude == 0] = 1 
    
    cores = plt.cm.jet(magnitude / np.max(magnitude)) 

    q = ax.quiver(x, y, z, u, v, w, 
                  color=cores, 
                  length=0.4, 
                  normalize=True,
                  alpha=0.7)

    ax.set_xlabel('X')
    ax.set_ylabel('Y')
    ax.set_zlabel('Z')

    print("Gerando janela gráfica...")
    plt.show()

if __name__ == "__main__":
    plotar_fluido_3d()