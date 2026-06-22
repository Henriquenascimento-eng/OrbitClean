OrbitClean Edge

Sistema de simulação e análise do crescimento exponencial de detritos espaciais em órbita terrestre, com foco no estudo do Efeito Kessler.

O projeto combina modelagem matemática, análise de dados e visualização gráfica para prever cenários de saturação orbital.

Funcionalidades
1. Simulador Matemático

Modela o crescimento de detritos espaciais usando a equação:

N(t)=N
0
	​

⋅e
k⋅t

Permite configurar:

Número inicial de detritos (N0)
Tempo de projeção (t)
Taxa de propagação (k)

Retorna:

Total de detritos
Novos fragmentos gerados
Fator de crescimento
Classificação de risco orbital
2. Gráfico de Tendência

Geração de gráficos com Matplotlib para visualização da curva exponencial.

Inclui:

Curva de crescimento de detritos
Zona de risco orbital
Limiar de alerta
Representação do domínio e imagem da função
3. Histórico de Simulações

Armazena as simulações realizadas durante a sessão.

Exibe:

Valor inicial (N0)
Tempo (anos)
Resultado final
Fator de crescimento
4. Sobre o Projeto

Explicação do objetivo do sistema e contexto da Síndrome de Kessler.

Conceito Científico

O projeto é baseado na Síndrome de Kessler, um cenário teórico em que colisões em órbita geram uma reação em cadeia de fragmentação, podendo tornar regiões do espaço inutilizáveis.

Tecnologias Utilizadas
Python 3
math
numpy
matplotlib
Como executar
Instalação das dependências
pip install numpy matplotlib
Execução
python main.py
Estrutura do projeto
.
├── main.py
└── README.md
Objetivo

Criar uma ferramenta educacional para demonstrar o crescimento exponencial de detritos espaciais e seus impactos em cenários orbitais.
