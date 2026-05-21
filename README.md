# ROS2 Controller Navigation Analysis

Projeto de TCC focado na análise comparativa de controladores de navegação no ROS2/Nav2.

## Objetivo

Comparar desempenho de controladores locais utilizados no Navigation2, analisando métricas como:

- tempo de navegação
- suavidade da trajetória
- distância percorrida
- consumo computacional
- taxa de sucesso
- comportamento em obstáculos

## Controladores analisados

- TEB Controller
- MPPI Controller
- DWB Controller
- Regulated Pure Pursuit

## Tecnologias

- ROS2 Humble
- Navigation2 (Nav2)
- Gazebo
- Python
- YAML
- RViz2

## Estrutura

```text
configs/ -> parâmetros dos controladores
scripts/ -> automações
results/ -> resultados dos testes
plots/ -> gráficos
docs/ -> documentação do TCC
```

## Como executar

```bash
colcon build
source install/setup.bash

python3 src/auto_navigator/scripts/run_batch_tests.py
```

## Métricas avaliadas

- Tempo total
- Erro de trajetória
- Oscilação
- Número de colisões
- Suavidade
- Uso de CPU

## Autor

Milena Melo
