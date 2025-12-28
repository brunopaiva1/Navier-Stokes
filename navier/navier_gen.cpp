#include <iostream>
#include <vector>
#include <cmath>
#include <fstream>
#include <iomanip>

const int N = 12;
const double L = 2.0 * M_PI; 
const double VISCOSIDADE = 0.01;
const double TEMPO = 1.0; 

struct Ponto3D {
    double x, y, z;
    double u, v, w;
};

int main() {
    std::vector<Ponto3D> grid;
    double dx = L / N;

    std::cout << "Iniciando Solver Navier-Stokes (Taylor-Green)\n";
    std::cout << "Gerando malha " << N << "x" << N << "x" << N << "\n";

    double decaimento = std::exp(-2.0 * VISCOSIDADE * TEMPO);

    for (int i = 0; i < N; ++i) {
        for (int j = 0; j < N; ++j) {
            for (int k = 0; k < N; ++k) {
                double x = i * dx;
                double y = j * dx;
                double z = k * dx;

                double u = std::sin(x) * std::cos(y) * std::cos(z) * decaimento;
                double v = -std::cos(x) * std::sin(y) * std::cos(z) * decaimento;
                double w = 0.0; 
                w = 0.5 * std::sin(x) * std::sin(y) * std::sin(z); 

                grid.push_back({x, y, z, u, v, w});
            }
        }
    }

    std::cout << "Escrevendo dados para 'fluido_output.csv'\n";
    std::ofstream arquivo("fluido_output.csv");
    
    arquivo << "x,y,z,u,v,w\n";
    
    if (arquivo.is_open()) {
        for (const auto& p : grid) {
            arquivo << p.x << "," << p.y << "," << p.z << ","
                    << p.u << "," << p.v << "," << p.w << "\n";
        }
        arquivo.close();
        std::cout << "Sucesso! " << grid.size() << " pontos exportados.\n";
    } else {
        std::cerr << "Erro ao abrir o arquivo para escrita.\n";
        return 1;
    }

    return 0;
}