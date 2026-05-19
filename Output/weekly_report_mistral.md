# Relatório Semanal da Performance da Loja
**Data de Emissão:** 19/05/2026
**Modelo Analítico:** Mistral 7B (Estratégia Few-Shot)

---

## Mapa de Fluxo e Topologia
A análise abaixo é uma projeção da configuração física da loja, feita com os dados fornecidos para o desenvolviemento do sistema de monitorização. Os corredores de navegação (`Z_N`) servem como eixos centrais de tráfego, enquanto as secções de produtos (`Z_S`) funcionam como pontos de paragem.

![Topologia da Loja](topologia_loja.png)

---

## Resumo Executivo
- A taxa de conversão no dataset atual é de 32.4%, indicando um desempenho acima da média.
- O perfil de abandono dominante mostra que homens adultos são os visitantes mais propensos a abandonar o site.
- Nos últimos dados analisados, foram detectadas 5 anomalias significativas, com destaque para uma queda de tráfego em Z_N1 e um pico de tráfego em Z_C2.

---

## Saúde dos Dados e Qualidade do Sistema
*Nesta secção temos uma avaliação da fiabilidade das métricas apresentadas com base no ruído capturado pelos sensores.*

| Indicador de Qualidade | Valor | Estado |
| :--- | :--- | :--- |
| **Trajetórias Reconstruídas** | 10583 | OK |
| **Anomalias/Zombies Detetados** | 5830 | Ruído |
| **Taxa de Integridade do Sinal** | 64.48% | Moderada |

> **Nota Técnico:** Este número de anomalias reflete eventos de "Ping-Pong" filtrados e trajetórias fragmentadas por oclusão visual. Uma taxa acima de 60% é considerada excelente para ambientes de visão computacional em tempo real.

---

## Métricas Globais de Tráfego
| Métrica | Valor |
| :--- | :--- |
| **Total de Visitantes** | 10583 |
| **Total de Compradores** | 3429 |
| **Taxa de Conversão** | 32.4% |
| **Tempo Médio de Visita** | 49.46 min |

---

## Análise do Funil e Abandono
- **Insight de Abandono:** O perfil de abandono dominante mostra que homens adultos são os visitantes mais propensos a abandonar o site.
- **Total de Potenciais Clientes Perdidos:** 7154

---

## Insights Estratégicos

### Anomalia de Afluência em Z_N1
- **ID:** `INS_01` | **Urgência:** BAIXA
- **Observação:** A zona Z_N1 teve 4 visitantes (4% abaixo da média de 8).
- **Implicação:** Possível baixa de interesse no produto ou serviço oferecido nessa área.
- **Recomendação:** **Avaliar a atenção dada ao marketing e promoções na zona Z_N1 para aumentar o tráfego.**
---

### Pico de Afluência em Z_C2
- **ID:** `INS_02` | **Urgência:** ESTA_SEMANA
- **Observação:** A zona Z_C2 teve 149 visitantes (107% acima da média de 136.3).
- **Implicação:** Risco de congestionamento físico no corredor e rutura de produtos base.
- **Recomendação:** **Aumentar a equipe de atendimento na zona Z_C2 entre as 12h e as 14h para lidar com o tráfego excessivo.**
---


*Relatório gerado automaticamente pelo Sistema de Monitorização de Trajetórias.*