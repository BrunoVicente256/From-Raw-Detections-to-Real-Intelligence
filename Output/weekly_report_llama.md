# Relatório Semanal da Performance da Loja
**Data de Emissão:** 19/05/2026
**Modelo Analítico:** Llama 3.1:8b (Estratégia Few-Shot)

---

## Mapa de Fluxo e Topologia
A análise abaixo é uma projeção da configuração física da loja, feita com os dados fornecidos para o desenvolviemento do sistema de monitorização. Os corredores de navegação (`Z_N`) servem como eixos centrais de tráfego, enquanto as secções de produtos (`Z_S`) funcionam como pontos de paragem.

![Topologia da Loja](topologia_loja.png)

---

## Resumo Executivo
- A taxa de conversão real do nosso estabelecimento é de 32,4%, o que indica uma eficiência significativa na captura de clientes.
- O perfil de abandono dominante é masculino e adulto, sugerindo que os nossos produtos podem estar atraentes para essa faixa etária.
- As anomalias detectadas mostram um padrão de picos de tráfego em zonas específicas, o que pode indicar uma necessidade de ajustes na nossa estratégia de marketing.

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
- **Insight de Abandono:** O perfil de abandono dominante é masculino e adulto, sugerindo que os nossos produtos podem estar atraentes para essa faixa etária.
- **Total de Potenciais Clientes Perdidos:** 7154

---

## Insights Estratégicos

### Anomalia de Afluência em Z_S2
- **ID:** `INS_01` | **Urgência:** ESTA_SEMANA
- **Observação:** A zona Z_S2 teve 4 visitantes (233% acima da média de 1,2).
- **Implicação:** Risco de congestionamento físico no corredor e rutura de produtos base.
- **Recomendação:** **Mudar layout para melhorar a circulação e evitar congestionamentos entre as 10h e as 12h.**
---

### Anomalia de Afluência em Z_C2
- **ID:** `INS_02` | **Urgência:** ESTA_SEMANA
- **Observação:** A zona Z_C2 teve 149 visitantes (109% acima da média de 136,3).
- **Implicação:** Risco de congestionamento físico no corredor e rutura de produtos base.
- **Recomendação:** **Reforçar a reposição de stock preventivamente entre as 12h e as 14h.**
---

### Anomalia de Afluência em Z_N1
- **ID:** `INS_03` | **Urgência:** ESTA_SEMANA
- **Observação:** A zona Z_N1 teve 4 visitantes (50% acima da média de 8,0).
- **Implicação:** Risco de congestionamento físico no corredor e rutura de produtos base.
- **Recomendação:** **Reforçar a promoção de produtos mais atraentes para essa faixa etária entre as 13h e as 15h.**
---

### Anomalia de Afluência em Z_S6
- **ID:** `INS_04` | **Urgência:** ESTA_SEMANA
- **Observação:** A zona Z_S6 teve 3 visitantes (150% acima da média de 1,2).
- **Implicação:** Risco de congestionamento físico no corredor e rutura de produtos base.
- **Recomendação:** **Mudar layout para melhorar a circulação e evitar congestionamentos entre as 10h e as 12h.**
---

### Anomalia de Afluência em Z_N5
- **ID:** `INS_05` | **Urgência:** ESTA_SEMANA
- **Observação:** A zona Z_N5 teve 2 visitantes (30% acima da média de 6,7).
- **Implicação:** Risco de congestionamento físico no corredor e rutura de produtos base.
- **Recomendação:** **Reforçar a promoção de produtos mais atraentes para essa faixa etária entre as 17h e as 19h.**
---


*Relatório gerado automaticamente pelo Sistema de Monitorização de Trajetórias.*