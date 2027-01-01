# My Garden — Auditoria técnica v0.7
**AU-07-01 | 01/01/2027 | Candidata a versão estável**

## 1. Base e evidência
- Base: ZIP v0.6, Git blob app.js `4c1ecfcefd83ebe1d8ba7ac2cfab5b318787c4e3` (corresponde ao blob publicado consultado na pré-auditoria anterior). O repositório e o deploy atuais não foram alterados.
- Receção anterior: 9/9 critérios aprovados pelo utilizador em 31/12/2026.
- Fontes de trabalho: levantamento comercial JSON v0.7; Biblioteca-Literatura-v07 JSON; Regras-Literatura-R04 JSON; pré-auditorias R01–R04. O ficheiro `botanical.js` conserva referências, proveniência e incerteza. Inclui referências adicionais RHS para Ficus benjamina e Schefflera arboricola.
- Catálogo: 492 entradas, +234 relativamente a 258, 258/258 nomes científicos anteriores preservados, 50 entradas Peperomia (inclui género/cultivares). Sem duplicados científicos textuais normalizados; não é deduplicação taxonómica exaustiva. 261 linhas de pesquisa de literatura e comércio; 22 perfis qualitativos, 43 referências internacionais, 8 fontes técnicas complementares R04. 12 linhas com fonte ao nível da espécie/planta, 17 com perfil-base provisório, 106 de género provisório, 1 habitat apenas, 125 pendentes. Não corresponde a 492 perfis específicos validados.

## 2. Não conformidades
| Código | Tratamento v0.7 | Parecer |
|---|---|---|
| NC-001 | Arquivo independente da associação BLE; remove truncagem, mantém dados estruturados após desassociar; deduplicação e testes de persistência simulada. | Corrigida no código; receção com sensor físico pendente. Dados já eliminados em versões anteriores não são recuperáveis por esta correção. |
| NC-002 | Cálculo de visibilidade solar por janela, incluindo limite inferior/superior e bloqueio lateral; avisa quando faltam medidas. | Corrigida no modelo e testes sintéticos; precisão em divisões reais depende das medidas e validação. |
| NC-003 | 234 entradas adicionais e pesquisa por sinónimos disponíveis; inclui Dracaena marginata e Bicolor. | Parcialmente mitigada; cobertura integral e validação individual pendentes. Meta indicativa 2.000 não atingida. |

## 3. Funcionalidades novas e limites
- Biblioteca e fontes por entrada: implementadas; não extrapolar cuidados a partir de nomes comerciais. Os perfis novos por validar não têm bandas de humidade nem adubação automática. A localização usa classes qualitativas e critérios indicativos (não probabilidades nem limiares científicos universais). A luz indireta é registada pelo utilizador; cálculo sazonal em junho/dezembro não prevê luminosidade real no vaso. A temperatura do sensor é pontual; sem inferência de temperatura mínima diária.
- Importação histórica BLE: implementação experimental baseada em [documentação WatchFlower](https://github.com/emericg/WatchFlower/blob/master/docs/flowercare-ble-api.md), serviço 1206, comandos de seleção 0xa0 e leitura 0xa1, sem comando 0xa2 de eliminação. O relógio do equipamento é convertido a datas aproximadas a partir do instante de leitura. Não ensaiado num dispositivo real. A importação não recupera dados exclusivos da cloud Flower Care. A aplicação oficial pode não disponibilizar exportação direta.
- CSV: parser com colunas obrigatórias timestamp, moisture, temperature, lux, ec e alguns aliases; pré-visualização e confirmação de período/planta, validação de intervalos, deduplicação e opção de confirmar origem no sensor associado. Não foi testado o CSV nativo de WatchFlower ou Flower Care; poderá exigir ajuste de formato.
- Dados: mantida chave mygarden-v1 e estrutura anterior; dados importados históricos não substituem a leitura atual. Leituras do mesmo sensor podem ser comparadas no histórico; aprendizagem preditiva pertence à v0.8. A capacidade do localStorage permanece limitada pelo navegador; a importação reverte se não conseguir guardar. Recomenda-se backup. IndexedDB a avaliar antes de grandes volumes.
- Literatura: regras gerais e informação qualitativa integram a aplicação; não foram implementados todos os campos propostos de origem, toxicidade, propagação e calendários individualizados. Não foi completada a validação de perfis de orquídeas por género; a proteção contra recomendações genéricas é conservadora. Sem novo diagnóstico avançado nem sincronização permanente.

## 4. Testes executados
Sintaxe de app.js, botanical.js e sw.js: aprovada (Node). **36/36 testes de lógica** em Node com DOM/armazenamento simulados. **11/11 verificações de interface** num Chromium real com HTML e scripts inseridos em página de teste, armazenamento e rede simulados. A navegação a servidor local foi bloqueada pelo ambiente, pelo que a publicação, o service worker, instalação PWA, persistência real e hardware não foram ensaiados. Não equivale a teste integral end-to-end.

### Lógica
| Ensaio | Resultado |
|---|---|
| Dracaena por nome histórico | PASS |
| Dracaena pelo nome aceite | PASS |
| Dracaena por nome português | PASS |
| Dracaena Bicolor | PASS |
| 258 entradas anteriores preservadas (quantidade ampliada) | PASS |
| Nomes científicos sem duplicados textuais | PASS |
| Pala superior bloqueia sol alto | PASS |
| Obstáculo frontal bloqueia sol baixo | PASS |
| Proteção lateral direita | PASS |
| Proteção lateral esquerda | PASS |
| Janela sem obstáculo | PASS |
| Geometria incompleta sinalizada | PASS |
| Solstício de verão em Gaia: altitude maior | PASS |
| Janela norte luminosa não penalizada por zero sol | PASS |
| Suculenta em luz fraca desaconselhada | PASS |
| Espécie desconhecida gera incerteza | PASS |
| Orquídea e Lithops excluídos da adubação genérica | PASS |
| Importação CSV valores e fuso | PASS |
| CSV decimal português | PASS |
| CSV rejeita leitura inválida | PASS |
| CSV rejeita campo vazio | PASS |
| Deduplicação CSV | PASS |
| Mais de 120 leituras preservadas | PASS |
| Descodificação histórico BLE | PASS |
| Leitura antiga não é leitura atual | PASS |
| Dois sensores distintos com valores iguais são conservados | PASS |
| Deduplicação de histórico BLE com pequena diferença de relógio | PASS |
| Perfil novo não validado não define limite universal de humidade | PASS |
| Perfil novo não validado sem recomendação de adubação | PASS |
| Leitura seca recente mantém regra indicativa | PASS |
| Leitura húmida recente adia rega | PASS |
| Verificação manual posterior prevalece | PASS |
| Localização com dados insuficientes não impede registo | PASS |
| Ficus benjamina e Schefflera arboricola pesquisáveis | PASS |
| CSV histórico sem leitura atual não substitui rega | PASS |
| Desassociação conserva histórico | PASS |

### Interface
| Ensaio | Resultado |
|---|---|
| Arranque e painel Hoje | PASS |
| Alerta ao adicionar planta | PASS |
| Registo preserva espécie aceite | PASS |
| Ficha botânica na planta | PASS |
| Importação via formulário | PASS |
| Desassociação conserva ambas leituras | PASS |
| Gravação JSON com armazenamento simulado | PASS |
| Pesquisa biblioteca | PASS |
| Novos campos angulares na divisão | PASS |
| Versão 0.7 na interface | PASS |
| Sem erros JS não tratados | PASS |

## 5. Auditoria de receção — a preencher pelo utilizador
- [ ] Exportar cópia JSON da v0.6 antes da atualização, sem publicar dados pessoais.
- [ ] A aplicação apresenta v0.7; inventário, fotografias, histórico anterior e zonas mantidos.
- [ ] Biblioteca apresenta 492 entradas; pesquisar Dracaena marginata e nome aceite, Bicolor, Ficus benjamina e peperómias.
- [ ] Registar planta nova e verificar aviso de localização; confirmar que a gravação não é bloqueada.
- [ ] Editar uma divisão: bússola continua operacional; confirmar limites angulares e redução de sol potencial por pala.
- [ ] Verificar luz indireta abundante numa divisão sem sol direto; não classificar automaticamente como escura.
- [ ] Leitura instantânea Flower Care funciona e mantém recomendações de verificação de rega.
- [ ] Importar CSV de teste, confirmar período, verificar histórico e repetir sem duplicados.
- [ ] Importar histórico diretamente do sensor por Bluetooth; verificar intervalo e valores, confirmar que sensor não foi limpo.
- [ ] Desassociar um sensor com medições guardadas (após backup), confirmar histórico preservado; testar reassociação.
- [ ] Exportar JSON e CSV; confirmar datas e valores e que não há perda de dados.
- [ ] Instalar/abrir PWA no Android, verificar funcionamento offline e atualização da cache sem perda de dados.

## 6. Parecer
Entrega como candidata a versão estável. NC-001 e NC-002 corrigidas tecnicamente, ainda sujeitas a receção; NC-003 permanece aberta com mitigação significativa. A decisão de não preencher a meta indicativa de 2.000 com dados não verificados é uma opção de qualidade, não uma afirmação de conclusão do levantamento. Não aprovar a v0.7 como estável enquanto faltarem os ensaios reais ou houver falhas graves. Guardar os relatórios das versões anteriores; este documento é a revisão técnica da entrega v0.7, não substitui retroativamente a auditoria de receção anterior.


## v0.7.1 — Auditoria técnica local (01/01/2027)

Base: v0.7, SHAs Git dos seis ficheiros técnicos coincidentes com a versão publicada antes das alterações. AR-07-01 no repositório documenta receção.

| Ensaio | Resultado | Método |
|---|---|---|
| Regressão v0.7 | 36/36 | Node, testes-v07.cjs |
| Correções v0.7.1 | 28/28 | Node, testes-v071.cjs; Bluetooth simulado |
| Interface | 17/17 | Chromium/Playwright, about:blank, recursos locais injetados, rede e armazenamento simulados |
| Total | 81/81 | Sem equivalência a receção física |

Interface: título longo e X em 320/360/390/430 CSS px; texto aumentado; registo de nome livre; associação de espécie com preservação de dados; alteração de zona e arquivo de leitura anterior; risco térmico e alternativas; cálculo/armazenamento de ângulo decimal; identificação do sensor e ausência de exceções.

Referências adicionais: RHS Dracaena (https://www.rhs.org.uk/plants/dracaena/how-to-grow-dracaena), RHS Plants D. marginata (https://www.rhsplants.co.uk/plants/_/dracaena-marginata/classid.2000035885/sku.pl30000448/), SANBI Ceropegia (https://pza.sanbi.org/ceropegia-linearis-subsp-woodii), RHS Monstera (https://www.rhs.org.uk/plants/11192/monstera-deliciosa-f/details), RHS Peperomia (https://www.rhs.org.uk/plants/peperomia/how-to-grow-peperomia), RHS Echeveria (https://www.rhs.org.uk/plants/echeveria), MDN Web Bluetooth getDevices/requestDevice. As temperaturas são referências de cultivo, não limites letais.

Limitações: getDevices não é universal; em alternativa, seleção explícita; o MAC manual não é lido do equipamento. A deduplicação entre IDs Bluetooth distintos não pode ser garantida sem identidade física confirmada. Geometria simplificada não mede a luz real no vaso. Dados térmicos ainda indisponíveis em muitas espécies; não inventar tolerâncias. Testes de rede e armazenamento reais, sensor físico, receção da pala e restantes BOT-05/06/07 e CSV pendentes. Não encerrar NC-002/004/005/006/007 antes da receção. NC-003 continua aberta.
