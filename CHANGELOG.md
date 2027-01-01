# My Garden — Histórico de alterações

## 0.7.1 — 01/01/2027 — candidata a versão corretiva
- NC-004: reutilização do dispositivo Bluetooth autorizado, em memória de sessão ou por getDevices quando suportado; seletor explícito como alternativa. A associação pede acesso aos serviços 1204 e 1206; reatribuição requer confirmação, bloqueia dispositivos associados a outra planta e conserva histórico e calibração por vaso. Nome e MAC de referência manual; ID Web Bluetooth parcial (não é MAC). Ao mudar de ID, nome/MAC anteriores são limpos para evitar identificação enganadora. Sem recolha automática em segundo plano. Deduplicação entre identificadores diferentes não assumida.
- NC-005: cabeçalhos de planta e formulários com botão X circular de 44 px, título flexível e rótulo acessível.
- NC-006: avaliação por luz, temperatura, chuva e exposição sazonal; indicação de humidade ambiente quando registada; riscos meteorológicos dos próximos três dias e referências térmicas fundamentadas (Dracaena, Ceropegia woodii, Monstera deliciosa, Peperomia e Echeveria com âmbito explícito). Comparação entre zonas sem sugerir alternativas sem vantagem demonstrada. Separação de medições com proveniência de zona e arquivo; leitura atual é arquivada/inativada ao mudar de zona.
- NC-007: ações explícitas de registo de nome livre e associação de espécie à ficha existente; conserva nome personalizado, identificador, foto, localização, cuidados e sensor. Nome livre não altera catálogo validado.
- NC-002: secção Obstáculos e palas em cada janela; valores manuais ou cálculo angular aproximado por duas dimensões, com ponto de referência explícito e suporte a decimais. Sem obstáculos pode ser confirmado numa ação; em branco continua por medir.
- Conserva 492 entradas, dados locais mygarden-v1 e navegação. Cache v071 atualizada.
- Testes: 36 regressões + 28 testes corretivos (incluem seleção Bluetooth simulada) + 17 testes de interface Chromium com dados simulados. Receção física pendente.

## 0.7 — 01/01/2027 — candidata a versão estável
- Biblioteca: 492 entradas (258 anteriores conservadas, +234), 50 entradas de Peperomia; pesquisa de Dracaena marginata / Dracaena reflexa var. angustifolia / Dracena-de-Madagáscar e Bicolor. Inclusão de Ficus benjamina, Schefflera arboricola e outros nomes da amostra comercial.
- Novo menu Mais > Biblioteca; informação e referências da literatura disponíveis nas fichas. Grupo de cultivo por validar separado de espécie por identificar. Dados qualitativos provisórios não geram limites novos de humidade ou EC.
- Localização: alerta não bloqueante ao selecionar espécie/zona, alternativas e comparação sazonal. Luz indireta e sol direto observados separados. Medições Flower Care recentes complementam a avaliação pontual.
- Geometria interior: limites angulares por janela para obstáculos frontais, palas e proteções laterais. Aviso de incerteza em zonas antigas ou com geometria incompleta.
- Histórico Flower Care: arquivo por planta, sem corte de 120 leituras, preservação após desassociação, deduplicação por data/valores/identidade, importação e exportação CSV, importação experimental BLE não destrutiva e filtro temporal. Reversão da importação quando falta espaço de armazenamento.
- Perfis especiais: não aplicar automaticamente bandas gerais de sensor e adubação genérica a plantas com ciclos/regimes particulares; manter verificações manuais.
- Google Lens externo em lugar do antigo link Pl@ntNet; conservar navegação, design, armazenamento mygarden-v1 e leituras Bluetooth instantâneas.
- Atualização do manifesto de cache do service worker e inclusão de botanical.js; publicação e teste PWA reais pendentes.
- Relatório de auditoria e roteiro de receção em AUDITORIAS.md.

## 0.6 — 31/12/2026
258 entradas; interpretação experimental da humidade, temperatura, luz e EC. Receção 9/9 aprovada. NC-001/002/003 identificadas.

## 0.5
Catálogo de 50 entradas; nome personalizado opcional; leitura manual Flower Care validada pelo utilizador.

## 0.4
Reformulação minimalista e PWA no GitHub Pages. Divisões aprovadas pelo utilizador.

## 0.1–0.3
Inventário, meteorologia, cuidados, bússola e configuração diferenciada de zonas.
