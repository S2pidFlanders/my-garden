# My Garden — Roadmap
Revisão: 01/01/2027

| Versão | Objetivo | Estado |
|---|---|---|
| 0.1–0.5 | Inventário, zonas, meteorologia, PWA e ligação manual Flower Care | Entregues; zonas e Bluetooth confirmados pelo utilizador |
| 0.6 | Sensor inteligente | Receção 9/9; reservas técnicas NC-001/002/003 |
| 0.7 | Biblioteca botânica, compatibilidade de localização, importação pontual do histórico | Aceitação condicionada; AR-07-01: 21 conformes, 6 não conformes, 4 pendentes (31 testes formais; Flower Care separado) |
| 0.7.1 | Corrective & Usability Update: NC-004 a NC-007; melhoria NC-002 | Candidata: implementação e testes locais concluídos, receção pendente |
| 0.8 | Aprendizagem adaptativa: ciclos de secagem, gráficos, previsões e correções individuais | Planeada; depende de históricos confirmados |
| 0.9 | Calendário inteligente de cuidados | Planeada; validar notificações PWA e adequação sazonal |
| 1.0 | Consolidação, desempenho e estabilidade | Planeada |

## Âmbito permanente
- Interface minimalista; preservar módulo de zonas e dados anteriores.
- Biblioteca por nomes comuns, científicos e comerciais, com rastreabilidade das fontes. Catálogo não exaustivo; qualidade acima da meta indicativa de 2.000 entradas.
- Identificação externa Google Lens, confirmação manual; sem motor próprio de IA.
- Bluetooth manual e importação pontual; sem Connected Garden, NAS, sincronização permanente ou gateway.
- Manter o diagnóstico básico legado, sem desenvolver o Plant Doctor avançado.
- Sem afirmar limites universais de humidade ou EC. Separar medições e estimativas; validar os algoritmos e a interface por versão.

## Dependências para v0.8
Concluir receção v0.7.1 e resolver falhas graves. Histórico BLE, deduplicação no intervalo fechado e preservação do arquivo aprovados em v0.7; validar reconhecimento/reassociação na v0.7.1, exportação CSV e pala superior em dispositivo real. Prosseguir com a revisão botânica prioritária, incluindo a correspondência entre nomes comerciais e táxones e o preenchimento de perfis específicos. Avaliar armazenamento local e eventual migração para IndexedDB antes de históricos extensos.
