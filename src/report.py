import json
import os
import argparse
from datetime import datetime

def carregar_dados(caminho):
    try:
        with open(caminho, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        return None

def gerar_markdown(metrics, insights, health, img_path, nome_modelo):
    data_relatorio = datetime.now().strftime("%d/%m/%Y")
    img_rel_path = os.path.basename(img_path)

    md = f"""# Relatório Semanal da Performance da Loja
**Data de Emissão:** {data_relatorio}
**Modelo Analítico:** {nome_modelo} (Estratégia Few-Shot)

---

## Mapa de Fluxo e Topologia
A análise abaixo é uma projeção da configuração física da loja, feita com os dados fornecidos para o desenvolviemento do sistema de monitorização. Os corredores de navegação (`Z_N`) servem como eixos centrais de tráfego, enquanto as secções de produtos (`Z_S`) funcionam como pontos de paragem.

![Topologia da Loja]({img_rel_path})

---

## Resumo Executivo
{chr(10).join([f"- {item}" for item in insights.get('resumo_executivo', [])]) if insights else "- Dados de insights não disponíveis."}

---

## Saúde dos Dados e Qualidade do Sistema
*Nesta secção temos uma avaliação da fiabilidade das métricas apresentadas com base no ruído capturado pelos sensores.*

| Indicador de Qualidade | Valor | Estado |
| :--- | :--- | :--- |
| **Trajetórias Reconstruídas** | {health.get('trajetorias_sucesso', 'N/A') if health else 'N/A'} | OK |
| **Anomalias/Zombies Detetados** | {health.get('trajetorias_anomalas', 'N/A') if health else 'N/A'} | Ruído |
| **Taxa de Integridade do Sinal** | {health.get('taxa_integridade', 'N/A') if health else 'N/A'}% | Moderada |

> **Nota Técnico:** Este número de anomalias reflete eventos de "Ping-Pong" filtrados e trajetórias fragmentadas por oclusão visual. Uma taxa acima de 60% é considerada excelente para ambientes de visão computacional em tempo real.

---

## Métricas Globais de Tráfego
| Métrica | Valor |
| :--- | :--- |
| **Total de Visitantes** | {health.get('trajetorias_sucesso', 'N/A') if health else 'N/A'} |
| **Total de Compradores** | {metrics['funil']['total_compradores'] if metrics else 'N/A'} |
| **Taxa de Conversão** | {metrics['funil']['taxa_conversao_percentagem'] if metrics else 'N/A'}% |
| **Tempo Médio de Visita** | {metrics['trafego']['tempo_medio_visita_minutos'] if metrics else 'N/A'} min |

---

## Análise do Funil e Abandono
- **Insight de Abandono:** {insights.get('resumo_executivo', [])[1].lstrip('- ') if insights and len(insights.get('resumo_executivo', [])) > 1 else 'Consulte o Resumo Executivo.'}
- **Total de Potenciais Clientes Perdidos:** {metrics['funil']['perfil_abandono'].get('total_perdidos', 0) if metrics else 0}

---

## Insights Estratégicos
"""
    if insights:
        for ins in insights.get('insights', []):
            md += f"""
### {ins.get('titulo', 'Sem Título')}
- **ID:** `{ins.get('id', 'N/A')}` | **Urgência:** {ins['urgencia'].upper()}
- **Observação:** {ins.get('observacao', '')}
- **Implicação:** {ins.get('implicacao', '')}
- **Recomendação:** **{ins.get('recomendacao', '')}**
---
"""

    md += f"\n\n*Relatório gerado automaticamente pelo Sistema de Monitorização de Trajetórias.*"
    return md

if __name__ == "__main__":
    script_dir = os.path.dirname(os.path.abspath(__file__))
    root_dir = os.path.dirname(script_dir)
    
    parser = argparse.ArgumentParser(description="Módulo 4: Gerador de Relatório (Markdown)")
    parser.add_argument("--metrics", default=os.path.join(root_dir, "output", "metrics.json"))
    parser.add_argument("--insights", default=os.path.join(root_dir, "output", "insights.json"))
    parser.add_argument("--health", default=os.path.join(root_dir, "output", "stitching_stats.json"))
    parser.add_argument("--img", default=os.path.join(root_dir, "output", "topologia_loja.png"))
    parser.add_argument("--output", default=os.path.join(root_dir, "output", "weekly_report.md"))
    parser.add_argument("--model", type=str, default="Llama 3.1:8b", help="Nome do modelo analítico para o cabeçalho")
    args = parser.parse_args()

    m = carregar_dados(args.metrics)
    i = carregar_dados(args.insights)
    h = carregar_dados(args.health)
    
    if m and i:
        conteudo = gerar_markdown(m, i, h, args.img, args.model)
        with open(args.output, 'w', encoding='utf-8') as f:
            f.write(conteudo)
        print(f"[SUCESSO] Relatório Markdown gerado: {args.output}")
    else:
        print("[ERRO] Falha ao carregar metrics.json ou insights.json.")