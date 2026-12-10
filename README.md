# From Raw Detections to Real Intelligence

Pipeline que transforma o fluxo bruto de deteções de sensores de uma loja de retalho (entradas, saídas e paragens por zona) em **jornadas de clientes**, **métricas de negócio** e **relatórios semanais** com insights gerados por LLMs locais (Ollama).

Trabalho prático da UC *Interação com Modelos de Larga Escala* (Licenciatura em Inteligência Artificial e Ciência de Dados, UBI).

## O que faz

1. **Reconstrução de trajetórias** (`src/stitcher.py`): os sensores só registam eventos anónimos por zona. O stitcher volta a ligá-los em trajetórias individuais usando o grafo da loja (adjacências e tempos mínimos de deslocação em `data/zones.json`), um limite de tempo de trânsito e a distância de Hamming entre perfis demográficos (género e faixa etária). Trajetórias fisicamente implausíveis ficam marcadas como anómalas.
2. **Métricas** (`src/analytics.py`): afluência diária e por hora, tempo médio de visita, funil de conversão, permanência (dwell time) e taxa de paragem por zona, segmentação demográfica e deteção de anomalias de tráfego (regra dos 2 sigmas sobre o histórico).
3. **Insights com LLMs locais** (`src/insights.py`): as métricas são enviadas a `llama3.1:8b` e `mistral` através do Ollama, com duas estratégias de prompt comparáveis, zero-shot e few-shot (`prompts/`).
4. **Relatório semanal** (`src/report.py`): junta métricas, insights, qualidade dos dados e o mapa da loja num relatório Markdown.
5. **Avaliação** (`evaluate.py`): harness que corre o stitcher sobre um dataset de validação e escreve um relatório de notas em JSON.

## Dados e resultados

- **Entrada:** `data/events.csv`, com 250 015 eventos (entry, exit, linger) em 23 zonas, de 10 a 16 de março de 2025.
- **Qualidade da reconstrução:** 10 583 trajetórias completas e 5 830 anómalas (taxa de integridade de 64,48 %).
- **Negócio (exemplo da semana):** taxa de conversão de 32,4 % (3 429 compradores em 10 583 visitantes) e tempo médio de visita de cerca de 49 minutos.
- Os resultados de cada passo ficam versionados em `Output/`, incluindo os relatórios gerados por cada modelo (`weekly_report_llama.md`, `weekly_report_mistral.md`).

## Estrutura

```text
.
├── data/
│   ├── events.csv            # eventos brutos dos sensores
│   └── zones.json            # grafo da loja: zonas, adjacências, tempos de deslocação
├── prompts/
│   ├── zero_shot.txt
│   └── few_shot.txt
├── src/
│   ├── visualizacao.py       # mapa da loja a partir de zones.json
│   ├── stitcher.py           # reconstrução de trajetórias
│   ├── analytics.py          # métricas e anomalias
│   ├── insights.py           # insights via Ollama
│   └── report.py             # relatório semanal em Markdown
├── Output/                   # resultados gerados
├── evaluate.py               # harness de avaliação
└── requirements.txt
```

## Como correr

Requisitos: Python 3 e o [Ollama](https://ollama.com) instalado e a correr.

```bash
pip install -r requirements.txt
ollama pull llama3.1:8b
ollama pull mistral
```

```bash
python src/visualizacao.py --input data/zones.json --output Output/topologia_loja.png
python src/stitcher.py --input data/events.csv --output Output/journeys.csv
python src/analytics.py --input Output/journeys.csv --output Output/metrics.json
```

Insights e relatório com Llama 3.1:

```bash
python src/insights.py --input Output/metrics.json --output Output/insights_llama_zeroshot.json --model llama3.1:8b --prompt prompts/zero_shot.txt
python src/insights.py --input Output/metrics.json --output Output/insights_llama_fewshot.json --model llama3.1:8b --prompt prompts/few_shot.txt
python src/report.py --metrics Output/metrics.json --insights Output/insights_llama_fewshot.json --output Output/weekly_report_llama.md --model "Llama 3.1:8b"
```

Insights e relatório com Mistral:

```bash
python src/insights.py --input Output/metrics.json --output Output/insights_mistral_zeroshot.json --model mistral --prompt prompts/zero_shot.txt
python src/insights.py --input Output/metrics.json --output Output/insights_mistral_fewshot.json --model mistral --prompt prompts/few_shot.txt
python src/report.py --metrics Output/metrics.json --insights Output/insights_mistral_fewshot.json --output Output/weekly_report_mistral.md --model "Mistral 7B"
```

## Avaliação

```bash
python evaluate.py --data data/events_validation.csv --output evaluation_report.json
```

O ficheiro `events_validation.csv` não está incluído no repositório; coloca-o em `data/` (ou indica o caminho em `--data`) antes de correr.

## Tecnologias

Python, pandas, networkx, matplotlib, requests e Ollama (Llama 3.1 8B e Mistral 7B).
