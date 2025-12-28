CXX = g++
CXXFLAGS = -O3 -Wall -std=c++17
TARGET = navier_gen
SRC = navier_gen.cpp
DATA_FILE = fluido_output.csv
PYTHON_SCRIPT = fluido.py

all: $(TARGET)

$(TARGET): $(SRC)
	@echo "--- Compilando C++ com otimizacao O3 ---"
	$(CXX) $(CXXFLAGS) -o $(TARGET) $(SRC)

run: $(TARGET)
	./$(TARGET)

plot: run
	python3 $(PYTHON_SCRIPT)

clean:
	rm -f $(TARGET) $(DATA_FILE)