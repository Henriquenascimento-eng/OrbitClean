# OrbitClean Edge

Sistema de simulação e análise do crescimento exponencial de detritos espaciais em órbita terrestre, com foco no estudo do Efeito Kessler.

O projeto combina modelagem matemática, análise de dados e visualização gráfica para prever cenários de saturação orbital.

---

## Funcionalidades

### Simulador Matemático
Modela o crescimento de detritos espaciais usando a equação:

N(t) = N0 × e^(k × t)

Permite configurar:
- Número inicial de detritos (N0)
- Tempo de projeção (t)
- Taxa de propagação (k)

Retorna:
- Total de detritos ao final da simulação
- Novos fragmentos gerados
- Fator de crescimento
- Classificação do nível de risco orbital

---

### Gráfico de Tendência
Geração de gráficos utilizando Matplotlib para visualização da evolução exponencial.

Inclui:
- Curva de crescimento de detritos
- Limiar de alerta orbital
- Zona de alto risco
- Representação do domínio e imagem da função

---

### Histórico de Simulações
Armazena todas as simulações realizadas durante a execução do sistema.

Exibe:
- N0 (valor inicial)
- Tempo (anos)
- Resultado final
- Fator de crescimento

---

### Sobre o Projeto
Apresenta o objetivo do sistema e o contexto da Síndrome de Kessler.

---

## Conceito Científico

O projeto é baseado na Síndrome de Kessler, um cenário teórico em que colisões em órbita geram uma reação em cadeia de fragmentação, podendo tornar regiões do espaço inutilizáveis.

---

## Tecnologias Utilizadas

- Python 3
- math
- numpy
- matplotlib

---

## Como executar

### Instalação das dependências

```bash
pip install numpy matplotlib
