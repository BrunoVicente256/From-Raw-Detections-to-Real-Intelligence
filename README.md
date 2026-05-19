## Pipeline de execução

pip install -r requirements.txt
ollama pull llama3.1:8b
ollama pull mistral

python src/visualizacao.py --input data/zones.json --output output/topologia_loja.png
python src/stitcher.py --input data/events.csv --output output/journeys.csv
python src/analytics.py --input output/journeys.csv --output output/metrics.json

python src/insights.py --input output/metrics.json --output output/insights_llama_zeroshot.json --model llama3.1:8b --prompt prompts/zero_shot.txt
python src/insights.py --input output/metrics.json --output output/insights_llama_fewshot.json --model llama3.1:8b --prompt prompts/few_shot.txt
python src/report.py --metrics output/metrics.json --insights output/insights_llama_fewshot.json --output output/weekly_report_llama.md --model "Llama 3.1:8b"

python src/insights.py --input output/metrics.json --output output/insights_mistral_zeroshot.json --model mistral --prompt prompts/zero_shot.txt
python src/insights.py --input output/metrics.json --output output/insights_mistral_fewshot.json --model mistral --prompt prompts/few_shot.txt
python src/report.py --metrics output/metrics.json --insights output/insights_mistral_fewshot.json --output output/weekly_report_mistral.md --model "Mistral 7B"

# Avaliação do Sistema
python evaluate.py --data events_validation.csv --output evaluation_report.json