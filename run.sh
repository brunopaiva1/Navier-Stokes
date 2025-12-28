#!/bin/bash

EXECUTAVEL="navier_gen"
CODIGO_FONTE="navier_gen.cpp"
SCRIPT_PYTHON="plot_fluido.py"
DADOS="fluido_output.csv"

VERDE='\033[0;32m'
VERMELHO='\033[0;31m'
NC='\033[0m'

echo -e "${VERDE}[1/3] Compilando o código C++...${NC}"

g++ -O3 -o $EXECUTAVEL $CODIGO_FONTE

if [ $? -ne 0 ]; then
    echo -e "${VERMELHO}Erro na compilação! Verifique seu código C++.${NC}"
    exit 1
fi

echo -e "${VERDE}[2/3] Executando a simulação de fluidos...${NC}"
./$EXECUTAVEL

if [ ! -f "$DADOS" ]; then
    echo -e "${VERMELHO}Erro: O arquivo $DADOS não foi gerado.${NC}"
    exit 1
fi

echo -e "${VERDE}[3/3] Iniciando visualização com Python...${NC}"

if ! command -v python3 &> /dev/null; then
    echo -e "${VERMELHO}Python3 não encontrado. Instale para visualizar.${NC}"
    exit 1
fi

python3 $SCRIPT_PYTHON