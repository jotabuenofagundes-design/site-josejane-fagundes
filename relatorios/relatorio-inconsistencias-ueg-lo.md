# Relatório Consolidado de Inconsistências do Modelo Completo (ARQ + Complementares LO)

**Projeto:** Hospital Escola Veterinário — São Luís de Montes Belos (SLMB) | **Processo SEI:** `202600020007295`
**Instituição/Carimbo:** Universidade Estadual de Goiás (`UEG | GEINFRA`)
**Modelo 3D Referência:** `RF.11_SLMB_VO05_C3_MODELO_IFC2X3_COORDENACAO.ifc` (`197.242` vértices | `89.444` triângulos | `1.000` objetos | `205,40 × 15,19 × 180,00`)
**Inventário Auditado no Google Drive:** 200 arquivos SLMB (`ARQ`, `EST`, `HID/DRE`, `ELE/SPDA`, `PPCI`, `PAV/TER`, `BIM/IFC/RVT`, `Gestão/SEI`) + pasta `01 - LIBERADO PARA OBRA`.

**Resultado da Triagem do Modelo Completo (LO — Liberado para Obra):** **❌ NÃO LIBERADO PARA OBRA — Faltam disciplinas Arquitetônica e Complementares LO federadas no modelo completo**
**Resumo:** 🔴 Críticos: **8** | 🟠 Altos: **5** | 🟡 Médios: **2** | 🟢 Conformes/Verificados: **2**

---

## 1. Mapa Visual de Inconsistências no Modelo 3D Completo (`RF.11` no `3dviewer.net`)

![Modelo 3D completo RF.11 no 3dviewer.net com todas as inconsistências circuladas (ARQ + Complementares LO)](/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/b3d61cd6-3f01-458d-ac0a-aa06ec51360e/rf11_3dviewer_inconsistencias_anotado.png)

---

## 2. Matriz de Completude Multidisciplinar do Modelo Completo (Pré-requisito LO)

| Disciplina | Arquivos no Drive (SLMB) | Situação no Modelo Completo | Status LO |
|---|---|---|---|
| **ARQ — Arquitetura** | 5 arquivos (`D-14`, `D-15`, pranchas `HV_SLMB_22..26`) | Apenas verificação parcial de cobertura/edificação; falta pacote executivo completo LO (plantas baixas gerais, cortes, fachadas, esquadrias, acessibilidade NBR 9050) federado no IFC. | 🔴 **INCOMPLETO** |
| **EST — Estrutural (Edificação + Muro/Fundações)** | 51 arquivos (foco Muro/Gradil `VO05-C3`, `A-01..A-05`, `E-01..E-08`) | **Esforços e Armação verificados no EdiLabs (`OK-02`)**, porém sem emissão LO assinada (ART/RT), sem o estrutural completo da edificação federado no IFC e com engaste de postes pendente. | 🟠 **PARCIAL (EdiLabs OK)** |
| **HID/DRE — Hidrossanitário e Drenagem** | 52 arquivos (drenagem externa `VO05-C3`, `D-01..D-16`, `H-01..H-03`) | Drenagem externa em coordenação (`iCF R23-04 = 4,45%` divergente); **faltam instalações hidrossanitárias prediais internas LO** (AF, ES, AP internas) no modelo completo. | 🔴 **INCOMPLETO** |
| **ELE/SPDA/ILU — Elétrico, Iluminação e SPDA** | **0 arquivos executivos LO** (apenas postes `ENGASTE_PENDENTE` e zip em análise) | Ausência total de projeto elétrico predial, entrada de energia, quadros de cargas, diagramas unifilares e SPDA LO federados no modelo completo. | 🔴 **AUSENTE** |
| **PPCI — Prevenção e Combate a Incêndio** | **0 arquivos LO** | Ausência total de projeto PPCI aprovado pelo CBMGO (rotas de fuga, hidrantes, extintores, alarme, iluminação de emergência) no modelo completo. | 🔴 **AUSENTE** |
| **PAV/TER — Pavimentação, Calçadas e Terraplenagem** | 2 arquivos (`UEG_SLMB_R07_REV05_CORRECAO_CALCADA.zip`) | Calçadas/pavimentação em revisão isolada, sem consolidação LO compatibilizada com drenagem e acessibilidade. | 🟠 **EM REVISÃO** |
| **BIM/IFC — Federação 3D (`RF.11`)** | 48 arquivos IFC/RVT/BLEND (`RF.00` a `RF.11` na pasta `Atual`) | Modelo `RF.11` em `IFC2X3`, 100% `IfcBuildingElementProxy` (sem classes BIM), 1 único material e sem federação de `ARQ + EST + HID + ELE + PPCI + PAV`. | 🔴 **NÃO FEDERADO** |
| **CAD / ISO / Governança LO** | Pasta `01 - LIBERADO PARA OBRA` + pranchas A0 DXF/PDF | Pasta LO vazia; textos fora ISO 3098; `EXTMIN`/`EXTMAX` `±1e20`; `PLANTA_LO` ambíguo; carimbo sem RT/CREA/ART; PDFs A0 OK (`1189 × 841 mm`). | 🔴 **BLOQUEADO** |

---

## 3. Tabela Consolidada de Inconsistências do Modelo Todo

| ID | Disciplina / Escopo | Severidade | Norma / Diretriz Violada | Descrição da Inconsistência | Ação Corretiva Exata (CAD/BIM/Gestão) |
|---|---|---|---|---|---|
| **INC-ARQ-01** | **ARQ** — Projeto Arquitetônico Completo | 🔴 Crítico | ABNT NBR 6492:2021 / NBR 16636 | Faltam pranchas executivas LO completas da edificação (plantas baixas gerais, cortes, fachadas, quadro de áreas/esquadrias/acabamentos, acessibilidade NBR 9050) integradas ao modelo completo. | Emitir e federar o pacote **ARQ-LO** completo no modelo BIM/IFC e nas pranchas A0 oficiais. |
| **INC-ELE-01** | **ELE/SPDA** — Instalações Elétricas e Iluminação | 🔴 Crítico | NBR 5410 / NBR 5419 / NBR 6492 | **0 arquivos executivos LO** de Elétrico/SPDA da edificação no Drive; iluminação/postes externos ainda constam com `ENGASTE_PENDENTE` e em análise. | Incluir pacote **ELE/SPDA-LO** completo (plantas, unifilares, quadros de cargas, SPDA e engaste dos postes) e compatibilizar no modelo federado. |
| **INC-PPCI-01** | **PPCI** — Prevenção e Combate a Incêndio | 🔴 Crítico | Normas Técnicas CBMGO / NBR 9077 | **0 arquivos LO** de PPCI encontrados no Drive (sem rotas de fuga, hidrantes, sinalização, alarme e aprovação CBMGO integrados ao modelo). | Inserir o projeto **PPCI-LO** aprovado pelo CBMGO e federá-lo no modelo 3D completo. |
| **INC-HID-01** | **HID/DRE** — Instalações Prediais + Drenagem Externa | 🔴 Crítico | NBR 5626 / NBR 8160 / NBR 10844 | Faltam instalações hidrossanitárias prediais internas LO (AF/ES/AP) no modelo completo, além da divergência na drenagem externa (`iCF R23-04 = 4,45%` vs. texto da prancha e cotas CF/CT na rotatória). | Integrar **HID interno LO** + resolver divergência `R23-04`/cotas CF-CT na drenagem externa e compatibilizar com estrutura e pavimentação. |
| **INC-BIM-01** | **BIM/IFC** — Modelo 3D `RF.11` (`1.000` objetos) | 🔴 Crítico | ISO 16739-1:2024 / ISO 19650 | Todos os `1.000` elementos do `RF.11` foram exportados como `IfcBuildingElementProxy` genérico (sem `IfcWall`, `IfcColumn`, `IfcBeam`, `IfcPipeSegment`), impedindo clash detection automático e quantificação por disciplina. | Reexportar cada disciplina com mapeamento semântico correto em **IFC 4.3 (`ISO 16739-1:2024`)** e federar o modelo completo (`ARQ + EST + HID + ELE + PPCI + PAV`). |
| **INC-GOV-01** | **Governança LO** — Pasta `01 - LIBERADO PARA OBRA` | 🔴 Crítico | ISO 19650 / Controle Documental | A pasta `01 - LIBERADO PARA OBRA` contém apenas a subpasta `RVT` vazia (0 arquivos), e todas as pranchas auditadas ainda exibem tarja **`NAO LIBERADO PARA OBRA`**. | Publicar o pacote completo LO assinado em `01 - LIBERADO PARA OBRA` (e sincronizar do OneDrive se houver versões lá) removendo tarjas de estudo. |
| **INC-CAD-01** | **Carimbo UEG** — Campos Obrigatórios ISO 7200 | 🔴 Crítico | ISO 7200 / NBR 16752:2020 | Carimbo `UEG | GEINFRA` (SEI `202600020007295`) sem preenchimento de RT, Título Profissional, CREA/CAU, ART/RRT e quadro de revisões LO em todas as disciplinas. | Preencher 100% dos campos obrigatórios ISO 7200 no bloco `CARIMBO UEG` (largura 180 mm) com ART/RRT de cada disciplina. |
| **INC-CAD-02** | **Escrita e Notas** — Alturas nos DXFs (`D20/D21`, `D-03`) | 🔴 Crítico | ISO 3098-1:2015 / NBR 16861:2020 | Mais de 20 alturas de texto fora da série normalizada ISO (`2.2` a `4.2 mm` quebrados), comprometendo legibilidade e padrão gráfico nas pranchas A0. | Padronizar 100% dos textos na série ISO 3098 (`2,5 / 3,5 / 5,0 / 7,0 mm` no papel 1:1). |
| **INC-EST-01** | **EST** — Estrutural Edificação + Emissão LO | 🟠 Alto | NBR 6118 / NBR 6122 | Embora esforços e armação do muro/gradil tenham sido verificados no **EdiLabs (`OK-02`)**, falta incorporar o estrutural completo da edificação ao modelo federado e emitir pranchas finais assinadas com ART. | Federar `EST-Edificação` + `EST-Muro/Postes` no IFC completo e anexar memorial EdiLabs + ART ao pacote LO. |
| **INC-PAV-01** | **PAV/TER** — Pavimentação, Calçadas e Acessibilidade | 🟠 Alto | NBR 9050 / NBR 6492 | Correção de calçadas (`R07_REV05`) ainda isolada e sem compatibilização final LO com drenagem superficial, portões e rotas acessíveis. | Consolidar `PAV/TER-LO` compatibilizado com `ARQ` (NBR 9050) e `HID/DRE`. |
| **INC-BIM-02** | **BIM/IFC** — `Materials (1)` no `RF.11` | 🟠 Alto | ISO 19650 / Coordenação Visual | Apenas 1 material monocromático aplicado aos 1.000 objetos no `RF.11`, impossibilitando distinção visual rápida entre disciplinas no `3dviewer.net`. | Atribuir cores/materiais padronizados por disciplina (`ARQ`, `EST`, `HID`, `ELE`, `PPCI`, `PAV`) na exportação IFC. |
| **INC-CAD-03** | **Page Setup por Aba** + `EXTMIN`/`EXTMAX` | 🟠 Alto | ISO 5457 / NBR 16752:2020 | Limites `EXTMIN`/`EXTMAX` em `±1e20` nos DXFs e necessidade de travar `PAGESETUP` aba por aba em `ISO full bleed A0 (1189 × 841 mm)` escala `1:1`. | Executar `AUDIT`, `PURGE`, `ZOOM Extents` e configurar `PAGESETUP` individual em cada aba (sem `Fit to paper`). |
| **INC-CAD-04** | **Segregação de Layers** (`D20/D21`) | 🟠 Alto | ISO 128-2 / NBR 16861:2020 | Apenas 5 layers no DXF `D20/D21`, impedindo hierarquia correta de espessuras CTB (`0,13` a `0,70 mm`). | Segregar layers por disciplina e espessura de pena ISO 128-2. |
| **INC-ISO-01** | **Nomenclatura Ambígua** (`PLANTA_LO`) | 🟡 Médio | ISO 19650 | Sufixo `PLANTA_LO` (*Localização*) conflita com o status oficial **`LO` (Liberado para Obra)**. | Renomear para `PLANTA_LOC` ou `IMPL` e reservar `LO` apenas para liberação de obra. |
| **INC-BIM-03** | **Metadados IFC2X3** (`IfcOpenShell 0.8.4`) | 🟡 Médio | ISO 16739-1:2024 | Cabeçalho IFC sem autor, organização, número SEI e PropertySets técnicos. | Preencher metadados institucionais (`UEG / GEINFRA`, SEI `202600020007295`, RT) na exportação IFC 4.3. |
| **OK-01** | **Dimensões dos PDFs A0** | 🟢 Conforme | ISO 5457 / NBR 16752:2020 | Os 3 pranchários PDF auditados (23 folhas) estão corretamente em **A0 Paisagem (`1189,0 × 841,0 mm`)**. | Manter padrão A0 `1189 × 841 mm`. |
| **OK-02** | **Esforços e Armação (EdiLabs)** | 🟢 Verificado | NBR 6118 / Controle Estrutural | **Atualização 14/12/2026:** Esforços e Armação verificados no **EdiLabs**. | Anexar memorial EdiLabs + ART no pacote LO final e refletir nos desenhos executivos. |

---

## 4. Checklist Global "Modelo Completo Pronto para Obra (LO)"
- [x] Esforços e Armação verificados no **EdiLabs** (`OK-02`)
- [x] Pranchários PDF A0 no formato exato `1189 × 841 mm` (`OK-01`)
- [ ] Pacote **ARQ-LO** completo federado no modelo 3D e nas pranchas
- [ ] Pacotes **Complementares LO** completos e federados (**EST Edificação + Muro**, **HID/DRE interno e externo**, **ELE/SPDA**, **PPCI/CBMGO**, **PAV/TER**)
- [ ] Modelo 3D reexportado em **IFC 4.3** com classes semânticas reais e cores por disciplina
- [ ] Todos os arquivos LO publicados em `01 - LIBERADO PARA OBRA` com carimbo `UEG | GEINFRA` completo (RT/CREA/CAU/ART), textos ISO 3098 e `PAGESETUP` validado aba por aba
