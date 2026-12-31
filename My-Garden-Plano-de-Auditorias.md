# My Garden — Plano de auditorias e controlo de versões

Revisão 01 · 31/12/2026 · Âmbito: v0.1 a v1.0

## 1. Regras de aceitação

Cada versão tem auditoria prévia (requisitos, riscos, dados e compatibilidade), auditoria técnica (testes unitários e regressão), ensaio funcional (Chrome Android, PWA e equipamento, se aplicável) e aprovação do utilizador. Uma versão entregue não é automaticamente uma versão aprovada.

Estados: P = passou; NC = não conformidade; PV = por validar; NA = não aplicável; PL = planeado. Severidade: crítica (perda de dados ou recomendação potencialmente danosa), alta (função principal incorreta), média (degradação com alternativa), baixa (apresentação). Não publicar como estável com NC crítica ou alta em aberto. NC média/baixa requer aceitação explícita ou plano de correção. Resultados devem identificar versão, data, cenário, resultado esperado/obtido e evidência.

## 2. Evidência disponível — auditoria inicial

Foram inspecionados os HTML das v0.1–0.3 e os ZIP das v0.4–0.6 entregues nesta conversa. A sintaxe dos scripts das seis versões e dos service workers das v0.4–0.6 passou no Node.js. As versões v0.4–0.6 usam a mesma chave de armazenamento local (`mygarden-v1`); isto não prova uma migração integral sem perdas. Não foi comparado o código publicado no GitHub com estes pacotes, nem efetuado um teste integral em navegador. Os ensaios seguintes executam funções JavaScript reais com DOM e armazenamento simulados; não certificam Bluetooth, permissões, instalação, visualização ou integração meteorológica reais.

### Auditorias retrospetivas

| Versão | Ensaios de lógica executados | Resultado | Validação prática e pendências |
|---|---|---|---|
| 0.1 | Diferença da altura solar verão/inverno; transição de ano | 2/2 P | Inventário, meteorologia, exportação e regas a validar de ponta a ponta. Bússola falhou no uso inicial. |
| 0.2 | Repetição dos ensaios de base | 2/2 P | Bússola local continuou problemática; não aprovar o módulo local. |
| 0.3 | Base + janela sul + obstáculo exterior | 4/4 P | Abertura local não resolveu a bússola; confirmação manual de zonas e sombras incompleta. |
| 0.4 | Base + janela sul + obstáculo exterior; inspeção do pacote PWA e sintaxe SW | 4/4 P | Utilizador aprovou adição de divisões; publicação configurada; confirmar bússola absoluta, offline, instalação e migração. |
| 0.5 | Base + geometria + catálogo de 50 entradas + descodificação BLE sintética | 6/6 P | Utilizador confirmou leitura física Flower Care; reportou interpretação insuficiente e catálogo reduzido. |
| 0.6 | 19 ensaios específicos abaixo; sintaxe JS e SW | 17/19 P | 2 NC; confirmação funcional do novo painel e catálogo ainda pendente. |

### v0.6 — resultados específicos

| ID | Teste | Resultado |
|---|---|---|
| A01 | 258 entradas no catálogo | P |
| A02 | Pesquisa por nome comum sem acento e nome científico | P |
| A03 | Peperómia florestal e suculenta com perfis diferentes | P |
| A04 | Janela norte não recebe sol a sul no cenário ensaiado | P |
| A05 | Obstáculo exterior bloqueia sol abaixo da altura angular | P |
| A06 | Obstáculo exterior não bloqueia sol acima da altura angular | P |
| A07 | Leitura seca recente gera verificação | P |
| A08 | Leitura molhada recente adia rega | P |
| A09 | Leitura de 25 h não decide rega | P |
| A10 | Verificação manual posterior prevalece | P |
| A11 | Espécie desconhecida não recebe limite automático | P |
| A12 | Vaso sem drenagem gera retenção da recomendação | P |
| A13 | Descodificação BLE sintética: 21,5 °C; 3250 lux; 28%; 420 µS/cm | P |
| A14 | Resposta BLE incompleta rejeitada | P |
| A15 | Limite de 120 leituras (ensaio de comprimento do histórico) | P |
| A16 | Preservação de uma leitura estruturada após desassociar | NC-001 |
| A17 | Sombra interior forte descontada no cálculo geométrico | NC-002 |
| A18 | Temperatura de 8 °C numa peperómia gera alerta | P |
| A19 | Nomes científicos normalizados sem duplicados exatos | P |

Contagem adicional: 34 entradas Peperomia. A17 representa uma necessidade de evolução do modelo geométrico, não prova que toda a sombra forte bloqueia todo o sol. Os perfis de humidade são provisórios, não foram validados botanicamente para cada espécie.

## 3. Registo de não conformidades

| ID | Severidade | Evidência | Correção esperada | Reteste |
|---|---|---|---|---|
| NC-001 | Alta | `unlinkSensor` elimina `p.sensor`, incluindo `reading` e `history`. Os logs textuais persistem. | Separar associação de histórico estruturado por planta e preservar medições antigas identificando o sensor de origem. | Desassociar, reassociar, trocar sensor, exportar/importar; histórico anterior permanece sem contaminar novas leituras. |
| NC-002 | Alta para v0.7 | `sunVisible` interior usa orientação da janela sem descontar palas; cálculo não mede luminosidade efetiva. | Modelar obstáculos quando conhecidos, distinguir sol potencial, observado e luz indireta; quando faltar geometria, devolver incerteza e não classificar como adequado por defeito. | Comparar janela livre, janela obstruída, ausência de sol direto mas luz difusa suficiente, verão/inverno e dados em falta. |

## 4. Auditorias por versão futura

Todos os critérios seguintes estão PL (não implementados nem aprovados nesta auditoria).

### v0.7 — Botanical Library & Location Advisor

| ID | Critério de aceitação | Tipo |
|---|---|---|
| 07-01 | Resolver NC-001 e NC-002 e repetir os ensaios A01–A19. | Regressão |
| 07-02 | Nome comum, científico, sinónimos e cultivares distinguíveis; espécie desconhecida admissível. | Catálogo |
| 07-03 | Ficha identifica fontes, grupo/perfil e nível de confiança; não inventa limites individuais quando só existe informação genérica. | Botânico |
| 07-04 | Pesquisa Google/Google Lens externa e confirmação manual; sem motor próprio de IA. | Funcional |
| 07-05 | Selecionar espécie e zona mostra avaliação imediatamente, antes de guardar. | Funcional |
| 07-06 | Classificar adequada, condicionada, desaconselhada ou dados insuficientes, com motivo por parâmetro. | Algoritmo |
| 07-07 | Distinguir luz indireta, sol direto potencial e observado; considerar janelas, obstáculos, estação e posição do vaso quando conhecida. | Algoritmo |
| 07-08 | Uma Echeveria num local comprovadamente escuro recebe aviso; uma peperómia com luz indireta suficiente não é penalizada apenas por zero horas de sol direto. | Botânico |
| 07-09 | Temperatura inadequada ou risco de geada gera aviso segundo espécie; meteorologia exterior não substitui temperatura interior. | Algoritmo |
| 07-10 | Leitura lux noturna ou isolada não decide a localização; dados insuficientes explicitados. | Sensor |
| 07-11 | Alternativas ordenadas por adequação fundamentada, sem percentagens de precisão fictícia; nenhuma alternativa segura é um resultado válido. | Funcional |
| 07-12 | Alerta não bloqueia registo; decisão do utilizador respeitada. | UX |
| 07-13 | Mudança de zona e estação reavaliam as condições, sem alterar a localização automaticamente. | Funcional |
| 07-14 | Importação/exportação conserva inventário, zonas, fotos, históricos e limites; versão do esquema documentada. | Dados |

### v0.8 — Adaptive Intelligence

| ID | Critério de aceitação | Tipo |
|---|---|---|
| 08-01 | Registos reais, manuais e estimados distinguíveis, com data/hora e origem. | Dados |
| 08-02 | Gráfico de humidade, temperatura, luz e EC sem interpolação apresentada como medição. | UX |
| 08-03 | Calcular secagem usando leituras suficientes do mesmo vaso, sem cruzar rega, chuva efetiva, transplante ou troca de sensor sem reavaliar. | Algoritmo |
| 08-04 | Sem histórico suficiente, usar verificação conservadora e declarar que previsão é provisória. | Algoritmo |
| 08-05 | Exemplo sintético linear 40→30→20% em intervalos de 2 dias: 5 p.p./dia; limiar 10% atingido em aproximadamente 2 dias se condições constantes. | Teste unitário |
| 08-06 | Uma rega, leitura posterior, alteração de substrato ou localização atualiza/reinicia o modelo conforme aplicável. | Algoritmo |
| 08-07 | Leitura antiga/inválida não prevalece sobre observação recente; humidade elevada ou drenagem insuficiente impede indicação direta de rega. | Segurança |
| 08-08 | EC só indica tendências comparáveis; não deduz dose de adubo nem carência específica automaticamente. | Botânico |
| 08-09 | Testar casos secos, húmidos, dormência, planta desconhecida, chuva e conflito de medições. | Regressão |
| 08-10 | Validar previsão em vasos reais com comparação entre previsão e verificação posterior; registar erro, não alegar precisão antes da validação. | Utilizador |

### v0.9 — Smart Calendar

| ID | Critério de aceitação | Tipo |
|---|---|---|
| 09-01 | Painel diário separa ações, verificações, adiamentos e alertas. | UX |
| 09-02 | Regas e adubação registadas recalculam tarefas; impedir duplicação por atualização. | Funcional |
| 09-03 | Adubação segundo espécie, crescimento, condições e histórico; não adubar automaticamente por EC baixa. | Botânico |
| 09-04 | Poda, transplante e dormência com critérios por espécie e possibilidade de corrigir. | Botânico |
| 09-05 | Alertas meteorológicos limitados às plantas efetivamente expostas; ignorar precipitação como rega interior. | Algoritmo |
| 09-06 | Exportar ICS sem eventos inválidos, testar fuso Europe/Lisbon, mudança de hora e viragem de ano. | Integração |
| 09-07 | Demonstrar comportamento com aplicação fechada; se apenas ICS ou calendário externo suportado, declarar limite e não prometer alertas automáticos dinâmicos. | PWA |
| 09-08 | Tarefa concluída, adiada ou cancelada permanece coerente no histórico e após reabrir. | Dados |

### v1.0 — Consolidação

| ID | Critério de aceitação | Tipo |
|---|---|---|
| 10-01 | Todos os testes de regressão anteriores passam; zero NC críticas ou altas. | Qualidade |
| 10-02 | Atualizar de v0.4/0.5/0.6 e versão imediatamente anterior com dados de teste; conservar campos, fotos, zonas e leituras. | Dados |
| 10-03 | Exportação/restauro JSON íntegro; ficheiro inválido não destrói dados; falha de quota visível. | Dados |
| 10-04 | PWA instalada e aberta online/offline no Chrome Android; testar atualização de cache e versão visível. | PWA |
| 10-05 | GPS, bússola, Bluetooth e meteorologia com permissões recusadas, timeout, ausência de rede e recuperação. | Integração |
| 10-06 | Testar layout móvel, legibilidade, navegação e operação de listas com 100 plantas e histórico realista, medir desempenho no equipamento. | UX |
| 10-07 | Auditar privacidade: inventário e fotografias locais, nenhum segredo ou dados pessoais no repositório público, escapamento e validação de importações. | Segurança |
| 10-08 | Manual curto de instalação, atualização, backup e limitações; aprovação final do utilizador. | Entrega |

## 5. Bateria transversal obrigatória em cada entrega

- Sintaxe, carregamento, versão visível, manifesto e cache PWA.
- Inventário: criar, editar, localizar, eliminar, fotografar e pesquisar.
- Zonas: várias janelas, orientação manual, bússola, obstáculos, estações.
- Sensores: ligação, erro, leitura, calibração, histórico e desassociação.
- Rega: ausência de leituras, valores extremos, medições antigas e contraditórias, rega recente, drenagem, chuva e ciclo.
- Persistência: fechar/reabrir, backup, restauro, atualização e dados inválidos.
- Privacidade e usabilidade: não enviar inventário para repositório público, interface mínima, mensagens compreensíveis, sem bloquear registo.
- Âmbito: Plant Doctor avançado, Connected Garden, NAS e motor próprio de reconhecimento fotográfico excluídos. Manter BLE manual e backup JSON.

## 6. Modelo de relatório de cada release

Versão / commit / data: ____

Objetivo e alterações: ____

Testes previstos / executados / aprovados / falhados / não executados: ____

NC e severidade: ____

Migração e backup: ____

Ensaios no Chrome Android e Flower Care: ____

Limitações conhecidas: ____

Decisão: [ ] Aprovada [ ] Aprovada com reservas [ ] Reprovada [ ] Em validação

Validação do utilizador: ____

## 7. Próximo marco

v0.7: corrigir NC-001 e NC-002, aprofundar biblioteca botânica e implementar avaliação de localização com explicação e confiança. Não declarar v0.6 integralmente validada até ensaio funcional. Este plano define critérios propostos e não representa testes já executados nas versões futuras.
