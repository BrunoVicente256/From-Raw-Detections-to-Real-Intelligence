import json
import requests
import os
import argparse

def call_ollama(prompt, model):
    url = "http://localhost:11434/api/generate"
    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False,
        "format": "json",  # A tua excelente jogada para forçar output JSON
        "options": {
            "temperature": 0,  
            "seed": 42,
            "num_ctx": 4096,     
            "num_predict": 1024  
        }
    }
    
    try:
        response = requests.post(url, json=payload, timeout=None)
        response.raise_for_status()
        return response.json()['response']
    except Exception as e:
        return json.dumps({"error": f"Erro ao contactar Ollama: {str(e)}"})

def limpar_json(texto_bruto):
    texto = texto_bruto.strip()
    if texto.startswith("```json"):
        texto = texto[7:]
    if texto.startswith("```"):
        texto = texto[3:]
    if texto.endswith("```"):
        texto = texto[:-3]
    return texto.strip()

def montar_prompt(metrics_data, prompt_path):
    taxa_conv = metrics_data['funil']['taxa_conversao_percentagem']
    perfil_churn = metrics_data['funil']['perfil_abandono']
    
    # CORTE DE TOKENS: O Python só envia as 5 piores anomalias para não asfixiar a IA
    anomalias = metrics_data['anomalias'][:5] 

    try:
        with open(prompt_path, 'r', encoding='utf-8') as f:
            template = f.read()
    except FileNotFoundError:
        print(f"[ERRO] Ficheiro de prompt '{prompt_path}' não encontrado!")
        exit(1)

    # A string final é super limpa: O template do TXT + Os dados puros
    prompt_final = f"""
{template}

### DADOS REAIS DO DATASET (metrics.json) ###
- Taxa de Conversão: {taxa_conv}%
- Perfil de Abandono: {json.dumps(perfil_churn)}
- Lista de Anomalias (Top 5): {json.dumps(anomalias)} 
"""
    return prompt_final

if __name__ == "__main__":
    script_dir = os.path.dirname(os.path.abspath(__file__))
    root_dir = os.path.dirname(script_dir)
    
    caminho_input_default = os.path.join(root_dir, "output", "metrics.json")
    caminho_output_default = os.path.join(root_dir, "output", "insights.json")
    caminho_prompt_default = os.path.join(root_dir, "prompts", "few_shot.txt") 
    
    parser = argparse.ArgumentParser(description="Módulo 3: Retail Insights (LLM)")
    parser.add_argument("--input", type=str, default=caminho_input_default)
    parser.add_argument("--output", type=str, default=caminho_output_default)
    parser.add_argument("--model", type=str, default="llama3.1:8b")
    parser.add_argument("--prompt", type=str, default=caminho_prompt_default)
    args = parser.parse_args()

    if not os.path.exists(args.input):
        print(f"[ERRO] Ficheiro {args.input} não encontrado.")
        exit(1)
        
    with open(args.input, 'r', encoding='utf-8') as f:
        metrics = json.load(f)

    estrategia = "Zero-Shot" if "zero" in args.prompt.lower() else "Few-Shot"

    print(f"\nA invocar o Ollama ({args.model}) | Estratégia: {estrategia}")
    print("Aguarde, por favor...\n")
    
    final_prompt = montar_prompt(metrics, prompt_path=args.prompt)
    raw_response = call_ollama(final_prompt, model=args.model)
    texto_limpo = limpar_json(raw_response)

    try:
        json_response = json.loads(texto_limpo)
        
        os.makedirs(os.path.dirname(args.output) if os.path.dirname(args.output) else ".", exist_ok=True)
        with open(args.output, 'w', encoding='utf-8') as f:
            json.dump(json_response, f, indent=4, ensure_ascii=False)
            
        print(f"Sucesso Total! Insights gerados em: {args.output}")
        
    except json.JSONDecodeError:
        print("[ERRO] O modelo não devolveu um JSON válido.")
        with open("error_log_llm.txt", "w", encoding='utf-8') as f:
            f.write(raw_response)