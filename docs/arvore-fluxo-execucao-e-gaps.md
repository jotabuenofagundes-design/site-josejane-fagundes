# Árvore de Fluxo de Execução do Agente (Horizontal & Vertical) e Mapa de Gaps

**Escopo:** Agente `padronizacao-pranchas-iso` (`v2.1`) + Plugins (`Google Drive`, `Office/OneDrive`, `3DViewer`, `GitHub`)
**Projeto de Referência:** Hospital Escola Veterinário SLMB — UEG / GEINFRA (`SEI 202600020007295`)
**Base Normativa:** `ISO 5457`, `ISO 7200`, `ISO 3098-1:2015`, `ISO 128-1/2/3`, `ISO 129-1`, `ISO 5455`, `ISO 19650`, `ISO 16739-1:2024 (IFC 4.3)`, `ABNT NBR 16752:2020`, `NBR 16861:2020`, `NBR 17006:2021`, `NBR 17068:2022`, `NBR 6492:2021`, `NBR 16636`.

---

## 1. Árvore Horizontal — Fluxo Macro de Execução (`Left → Right`)

Visão de ponta a ponta da cadeia de valor do agente, da coleta obrigatória até a publicação controlada (`Atual` / `LO` / GitHub).

```mermaid
flowchart LR
    F1["FASE 1: Gate de Entrada<br/>Instituicao/Carimbo + Disciplinas<br/>Etapa/Status LO + Software"]
    F2["FASE 2: Ingestao Multidisciplinar<br/>Google Drive + OneDrive + Upload<br/>ARQ + EST + HID + ELE + PPCI + PAV"]
    F3["FASE 3: Padronizacao ISO/ABNT<br/>Folhas A0-A4 + Page Setup/Aba<br/>Notas ISO 3098 + Quadros + Carimbo"]
    F4["FASE 4: Auditoria Modelo Completo<br/>DXF/PDF + IFC 3D (3dviewer.net)<br/>Matriz de Completude + Inconsistencias"]
    F5["FASE 5: Correcao Normativa<br/>IFC Semantico + Cores/Disciplina<br/>DXF ISO 3098 + EXTMIN/EXTMAX"]
    F6["FASE 6: Publicacao e Governanca<br/>Pasta Atual (RF.00 -> RF.XX)<br/>Relatorio + Mapa 3D + GitHub + LO"]

    F1 --> F2 --> F3 --> F4 --> F5 --> F6
    F4 -. "Gaps Criticos / Dados Legais (RT/ART)" .-> G["Escalonamento Humano<br/>Projetista / RT / Orgao"]
    G -. "Reenvio Validado" .-> F2
```

---

## 2. Árvore Vertical — Hierarquia Detalhada de Decisão, Subtarefas e Gates (`Top → Down`)

Estrutura ramificada de todas as decisões, validações normativas, correções automáticas e bloqueios de liberação para obra (`LO`).

```mermaid
flowchart TD
    START(["INICIO: Solicitacao do Usuario"]) --> G1{"GATE 1: Instituicao do Carimbo,<br/>Disciplinas, Etapa e Software informados?"}

    G1 -- "Nao" --> ASK["Solicitar Formulario Curto (5 itens)<br/>Ex.: UEG/GEINFRA, SEI, Etapa LO, CAD/BIM"]
    ASK --> G1
    G1 -- "Sim" --> ING["FASE 2: Coleta de Fontes Conectadas"]

    ING --> SRC1["Google Drive (gdrive CLI)<br/>Pranchas, IFC, Pasta LO"]
    ING --> SRC2["OneDrive / Office (MS_GRAPH_TOKEN)<br/>DOCX, XLSX, PPTX, CAD"]
    ING --> SRC3["Uploads Locais / GitHub<br/>DWG, DXF, IFC, Skills"]

    SRC1 --> TRI["FASE 3: Triagem do Modelo Completo (ARQ + Complementares)"]
    SRC2 --> TRI
    SRC3 --> TRI

    TRI --> D_ARQ["ARQ: Plantas, Cortes, Fachadas,<br/>Quadros Areas/Esquadrias, NBR 9050"]
    TRI --> D_EST["EST: Edificacao + Muro + Fundacoes<br/>Validacao Esforcos/Armacao (EdiLabs)"]
    TRI --> D_HID["HID/DRE: Predial Interno +<br/>Drenagem Externa (CF/CT, Manning)"]
    TRI --> D_ELE["ELE/SPDA/ILU: Unifilares, Cargas,<br/>SPDA, Postes/Engaste"]
    TRI --> D_PCI["PPCI: Rotas de Fuga, Hidrantes,<br/>Sinalizacao, Aprovacao CBMGO"]
    TRI --> D_PAV["PAV/TER: Calcadas, Acessos,<br/>Terraplenagem, Rotatoria"]

    D_ARQ --> AUD["FASE 4: Motor de Auditoria ISO/ABNT + BIM"]
    D_EST --> AUD
    D_HID --> AUD
    D_ELE --> AUD
    D_PCI --> AUD
    D_PAV --> AUD

    AUD --> A_LAY["Layout e Plotagem (ISO 5457 / NBR 16752)<br/>Margens 20/10mm, Quadro 0.7mm,<br/>Page Setup por aba 1:1, Dobra A4"]
    AUD --> A_TXT["Escrita e Linhas (ISO 3098 / NBR 16861)<br/>Alturas 1.8 a 20mm, Penas CTB,<br/>Segregacao de Layers, EXTMIN/EXTMAX"]
    AUD --> A_CAR["Carimbo e Quadros (ISO 7200 / NBR 6492)<br/>Largura 180mm, RT/CREA/CAU/ART,<br/>Processo SEI, Status LO vs Estudo"]
    AUD --> A_BIM["Modelo 3D IFC (ISO 16739-1 / ISO 19650)<br/>Semantica IFC, Materiais/Disciplina,<br/>Renderizacao no 3dviewer.net"]

    A_LAY --> G2{"GATE 2: Inconsistencias<br/>Automaticamente Corrigiveis?"}
    A_TXT --> G2
    A_CAR --> G2
    A_BIM --> G2

    G2 -- "Sim (Auto-Correcao)" --> FIX["FASE 5: Correcao Normativa Automatica"]
    FIX --> FIX1["Gerar IFC RF.XX Corrigido<br/>Classes IFC reais + Cores/Disciplina + Metadados"]
    FIX --> FIX2["Gerar DXF ISO Corrigido<br/>Snap ISO 3098 + EXTMIN/EXTMAX + PLANTA_LOC"]
    FIX --> FIX3["Gerar Mapa 3D Anotado<br/>Circulos + Caixas de Observacao"]

    G2 -- "Nao (Dependencia Externa/Legal)" --> BLK["Registrar Bloqueio Critico LO<br/>Disciplinas Ausentes, RT/ART, Aprovacoes"]

    FIX1 --> REP["FASE 6: Relatorio Consolidado + Publicacao"]
    FIX2 --> REP
    FIX3 --> REP
    BLK --> REP

    REP --> PUB1["Google Drive: Pasta Atual<br/>Sequencia RF.00 -> RF.XX"]
    REP --> PUB2["GitHub: Skill, Prompt,<br/>Plugins, DXFs e Relatorios"]
    REP --> G3{"GATE 3: Zero Criticos<br/>no Modelo Completo?"}

    G3 -- "Sim" --> OK(["LIBERADO PARA OBRA: Publicar em 01 - LIBERADO PARA OBRA"])
    G3 -- "Nao" --> HOLD(["RETIDO EM COORDENACAO: Emitir Plano de Acao de Gaps"])
```

---

## 3. Mapa Completo de Gaps para Resolver (Priorizado por Severidade)

Abaixo estão todos os **11 gaps** identificados no fluxo do agente e no projeto real **UEG / SLMB**, classificados por impacto e com solução técnica objetiva:

| ID | Categoria | Gap Identificado | Impacto no Fluxo / Projeto | Ação de Resolução Recomendada | Prioridade |
|---|---|---|---|---|---|
| **GAP-01** | **Disciplinas LO** | **Ausência de projetos complementares LO no repositório** (`ELE/SPDA` = 0 arq., `PPCI` = 0 arq., `HID` predial interno e `ARQ`/`EST` completos da edificação ausentes no Drive). | Impede federação real do modelo completo e bloqueia emissão `LO`. | Reunir e subir os pacotes `ARQ-LO`, `EST-Edificação-LO`, `HID-Interno-LO`, `ELE/SPDA-LO` e `PPCI-LO` (em `.ifc` + `.dxf`/`.pdf`) para federação no `RF.13`. | 🔴 **P0 — Crítico** |
| **GAP-02** | **Integração Nuvem** | **OneDrive (`Josejane – Pessoal`) ainda desconectado** (`MS_GRAPH_TOKEN` não configurado no cofre). | Projetos e versões mais recentes que estejam apenas no OneDrive não entram na auditoria nem na sincronização automática da pasta `Atual`. | Salvar o token OAuth `MS_GRAPH_TOKEN` (escopo `Files.ReadWrite` para `graph.microsoft.com`) no cofre seguro e habilitar sincronização bidirecional Drive ↔ OneDrive no plugin `office_onedrive_cli.py`. | 🔴 **P0 — Crítico** |
| **GAP-03** | **Motor CAD Nativo** | **Falta de conversão/edição nativa de `.dwg` e `.rvt` no ambiente Linux** (o agente edita `.dxf` e `.ifc` diretamente, mas `.dwg` proprietário como `CARIMBO UEG (2).dwg` e `.rvt` não são parseados nativamente). | Impede ler atributos internos de `.dwg`/`.rvt` e gravar `PAGESETUP` diretamente dentro de arquivos `.dwg`. | Integrar conversor **ODA File Converter** / **LibreDWG** (no container) ou API **Autodesk Platform Services (APS)** para pipeline automático `DWG ↔ DXF` e `RVT → IFC 4.3`. | 🔴 **P0 — Crítico** |
| **GAP-04** | **Governança Legal** | **Ausência de preenchimento legal de Carimbo e Assinatura RT** (sem nome do RT, CREA/CAU, nº da ART/RRT e sem o PDF do memorial **EdiLabs** anexado à pasta `01 - LIBERADO PARA OBRA`). | Bloqueia a remoção normativa da tarja `NAO LIBERADO PARA OBRA` mesmo com cálculos verificados (`OK-02`). | Criar um JSON de metadados institucionais (`projeto_ueg_metadados.json`) validado pelo RT contendo CREA/CAU/ART e anexar o memorial EdiLabs assinado ao pacote LO. | 🔴 **P0 — Crítico** |
| **GAP-05** | **Automação `Page Setup`** | **Aplicação de `Page Setup` por aba ainda manual no CAD** (o agente especifica e audita cada aba `ISO full bleed A0–A4` em `1:1`, mas não executa dentro do AutoCAD/Revit do usuário). | Risco de erro humano ao configurar abas com formatos mistos (ex.: A0 + A1 + A3) antes da plotagem. | Gerar automaticamente junto ao relatório um script **AutoLISP (`.lsp`) / Script (`.scr`)** + macro **pyRevit** que configura todas as abas (`PAGESETUP` + `CTB` + `1:1`) em 1 comando. | 🟠 **P1 — Alto** |
| **GAP-06** | **Schema IFC 4.3 & Psets** | **Modelo `RF.12` corrigido ainda em schema `IFC2X3` sem `PropertySets` (`Pset_*`) completos nem `IfcBuildingStorey` por pavimento** (mantido em `IFC2X3` para preservar 100% dos 1.000 `IfcFacetedBrep`). | Limita interoperabilidade BIM avançada conforme **ISO 16739-1:2024 (IFC 4.3)** e extração automática de quantitativos/orçamento (SINAPI/GOINFRA). | Instalar `ifcopenshell` em Python no pipeline do agente para migrar `IFC2X3 → IFC4X3_ADD2`, estruturar árvore `Site → Building → Storeys` e injetar `Pset_*` + materiais normalizados. | 🟠 **P1 — Alto** |
| **GAP-07** | **Clash Detection 3D** | **Verificação de interferências geométricas e divergências hidráulicas (ex.: `iCF R23-04 = 4,45%`, engaste de postes, calçadas vs. drenagem) ainda documental.** | Inconsistências físicas entre disciplinas podem passar despercebidas até a obra. | Adicionar módulo Python de **Clash Detection 3D** (bounding-box + interseção de malhas por disciplina sobre o IFC federado) e parser automático de cotas/declividades nos DXFs. | 🟠 **P1 — Alto** |
| **GAP-08** | **Layers & CTB Oficial** | **DXFs legados com poucas layers (ex.: `D20/D21` com 5 layers) e sem arquivo `.ctb` versionado da UEG/GEINFRA.** | Impede controle rigoroso de espessuras de pena (ISO 128-2: `0,13` a `0,70 mm`) na plotagem. | Criar e versionar no GitHub o **Template `.dwt` + Tabela de Penas `UEG_ISO128.ctb`** e um remapeador automático de layers DXF. | 🟠 **P1 — Alto** |
| **GAP-09** | **Visualização 3D Sandbox** | **Upload direto em `browser_sandbox/uploads/` indisponível na sessão remota**, exigindo servidor HTTP CORS temporário para carregar no `3dviewer.net`. | Aumenta latência e dependência de serviço externo para gerar o mapa visual 3D anotado. | Empacotar um **visualizador 3D offline/embarcado** (Three.js + `web-ifc` ou renderizador headless Python/Trimesh/PyVista) para gerar vistas ortográficas, isométricas e anotações de clash instantaneamente sem depender do `3dviewer.net`. | 🟡 **P2 — Médio** |
| **GAP-10** | **Registro de `.skill`** | **Timeout na ferramenta `save_skill` da plataforma** (a skill ficou salva em artefato e no GitHub, mas não registrada no catálogo nativo interno). | Exige referenciar manualmente o arquivo `SKILL.md` em novas conversas caso o catálogo não sincronize. | Reexecutar `save_skill` quando o serviço estabilizar ou manter carregamento automático via `skills/padronizacao-pranchas-iso/SKILL.md` no repositório GitHub do projeto. | 🟡 **P2 — Médio** |
| **GAP-11** | **Rastreabilidade `Atual` / `LO`** | **Falta de Manifesto de Versões (`MANIFESTO_ATUAL.json`) na pasta `Atual`** ligando `RF.00..RF.12` às disciplinas, hashes SHA-256 e promoções para `01 - LIBERADO PARA OBRA`. | Dificulta auditoria de qual arquivo `RF.XX` gerou cada prancha plotada (exigência ISO 19650). | Gerar e atualizar automaticamente um `MANIFESTO_ATUAL.json` + `INDICE_PRANCHAS_LO.csv` a cada novo incremento `RF.XX` salvo no Drive e GitHub. | 🟡 **P2 — Médio** |

---

## 4. Ordem Sugerida de Execução para Fechar os Gaps (Roadmap em 3 Ondas)

1. **Onda 1 — Desbloqueio Imediato do Projeto SLMB (P0):**
   - Configurar `MS_GRAPH_TOKEN` (OneDrive) + reunir os arquivos `ARQ-LO`, `EST-Edificação-LO`, `HID-Interno-LO`, `ELE/SPDA-LO` e `PPCI-LO` (`GAP-01`, `GAP-02`);
   - Fornecer dados de RT/CREA/CAU/ART + memorial **EdiLabs** para emissão oficial (`GAP-04`).
2. **Onda 2 — Automação CAD/BIM de Produção (P1):**
   - Gerar script **AutoLISP (`.lsp`) de `PAGESETUP` por aba** + tabela **`UEG_ISO128.ctb`** (`GAP-05`, `GAP-08`);
   - Ativar pipeline `IfcOpenShell` para **IFC 4.3 + Clash Detection 3D** (`GAP-06`, `GAP-07`) e conversor `DWG ↔ DXF` (`GAP-03`).
3. **Onda 3 — Governança Contínua ISO 19650 (P2):**
   - Implantar `MANIFESTO_ATUAL.json` automático para `RF.00 → RF.XX` (`GAP-11`) e renderizador 3D local para auditoria visual instantânea (`GAP-09`).
