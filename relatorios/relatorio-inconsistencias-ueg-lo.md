# Relatório de Inconsistências e Plano de Ajustes — Auditoria UEG / LO

**Projeto:** Hospital Escola Veterinário — São Luís de Montes Belos (SLMB) | **Processo SEI:** `202600020007295`
**Instituição/Carimbo:** Universidade Estadual de Goiás (`UEG | GEINFRA`)
**Escopo Auditado (Google Drive conectado):**
- Pasta `01 - LIBERADO PARA OBRA` (`1U52krTLCVNzjJpO06pd9MZ51dVw8swnP`)
- `PRANCHAS_D20_D21_UEG_A0_R07_REV04.dxf` e `PRANCHARIO_A0_D20_D21_R07_REV04.pdf`
- `UEG_SLMB_VO05C3_D-03_DIAGNOSTICO_REDE_VO05_C3___PLANTA_LO.dxf`
- `UEG_R07_PRANCHARIO_A0_D14_D16.pdf` e `UEG_SLMB_VO05C3_R01_PRANCHARIO_A0_18_FOLHAS.pdf`
- `00_LEIA_ME_HID_R05_LIBERACAO_RESTRITA.txt` e `PARECER_VERIFICACAO_LIBERACAO_OBRA`

**Resultado da Triagem LO (Liberado para Obra):** **❌ BLOQUEADO — NENHUM ARQUIVO EFETIVAMENTE LIBERADO PARA OBRA ENCONTRADO NO GOOGLE DRIVE**
**Resumo:** 🔴 Críticos: **4** | 🟠 Altos: **3** | 🟡 Médios: **2** | 🟢 Conformes: **1**

---

## Tabela de Inconsistências Identificadas

| ID | Prancha / Elemento | Severidade | Norma / Diretriz Violada | Descrição da Inconsistência | Ação Corretiva Exata (CAD/BIM/Gestão) |
|---|---|---|---|---|---|
| **INC-01** | Pasta `01 - LIBERADO PARA OBRA` | 🔴 Crítico | ISO 19650 / Controle Documental | A pasta `01 - LIBERADO PARA OBRA` contém apenas a subpasta `RVT` **vazia (0 arquivos)**. Nenhum projeto LO oficial foi publicado nela. | Publicar os arquivos finais assinados e aprovados em `01 - LIBERADO PARA OBRA` (ou fornecer o token do OneDrive `Josejane – Pessoal` para sincronizar os arquivos LO de lá). |
| **INC-02** | `PRANCHAS_D20_D21_UEG_A0_R07_REV04.dxf` e `UEG_SLMB_VO05C3_D-03_PLANTA_LO.dxf` | 🔴 Crítico | ABNT NBR 6492:2021 / Governança UEG | Embora o arquivo `D-03` tenha `PLANTA_LO` no nome (*Planta de Localização*), os banners internos de **todas** as pranchas e pareceres auditados declaram explicitamente **`NAO LIBERADO PARA OBRA`** / **`ESTUDO TECNICO`** / **`COORDENACAO TECNICA`**. | Não emitir para obra estas revisões; concluir as pendências geotécnicas/estruturais/hidráulicas do Parecer e substituir o banner/revisão para `LO` somente após aprovação formal do RT. |
| **INC-03** | Carimbo UEG nos DXFs (`D20/D21` e `D-03`) | 🔴 Crítico | ISO 7200 / NBR 16752:2020 / NBR 6492:2021 | O carimbo apresenta instituição (`UEG | GEINFRA`) e SEI (`202600020007295`), mas **não traz preenchidos** Nome do Responsável Técnico, Título Profissional, Registro CREA/CAU, número da ART/RRT e quadro de revisões completo para emissão LO. | Preencher todos os campos obrigatórios ISO 7200 no bloco `CARIMBO UEG` (largura 180 mm) e vincular ART/RRT antes da liberação para obra. |
| **INC-04** | Textos e Notas em `D20/D21` e `D-03` (`.dxf`) | 🔴 Crítico | ISO 3098-1:2015 / ABNT NBR 16861:2020 | Encontradas **mais de 20 alturas de texto fora da série normalizada ISO** (`2.2, 2.3, 2.35, 2.4, 2.45, 2.55, 2.7, 2.85, 3.0, 3.1, 3.2, 3.3, 3.4, 3.6, 3.7, 3.8, 4.0, 4.2 mm`), gerando falta de padronização visual na plotagem A0. | Padronizar 100% dos textos na série ISO 3098: **2,5 mm** ou **3,5 mm** (notas/cotas em A0), **5,0 mm** (subtítulos/cabeçalhos de quadros) e **7,0 mm** (títulos principais e número da prancha). |
| **INC-05** | `EXTMIN` / `EXTMAX` nos DXFs (`D20/D21` e `D-03`) | 🟠 Alto | Boas práticas CAD / Plotagem | Os limites geométricos (`BBox`) dos DXFs estão corrompidos/não inicializados em `±1e20`, o que causa falha ou zoom infinito ao plotar por `Extents`. | Executar `AUDIT`, `PURGE`, `ZOOM Extents` e salvar novamente cada DXF/DWG antes da plotagem. |
| **INC-06** | Page Setup por aba (`LAYOUT` nos DXFs) | 🟠 Alto | ISO 5457 / ABNT NBR 16752:2020 | As entidades de texto não possuem atributo explícito de vínculo de aba (`410`) padronizado e é necessário validar o `PAGESETUP` individual de cada uma das 2 a 4 abas `LAYOUT` para garantir `ISO full bleed A0 (1189 × 841 mm)` em `1:1`. | Abrir `PAGESETUP` em cada aba de layout, fixar `ISO full bleed A0 (1189.00 x 841.00 MM)`, Paisagem, escala `1:1` (`1 mm = 1 unit`), desmarcar `Fit to paper` e conferir `PREVIEW`. |
| **INC-07** | Compatibilidade com `3dviewer.net` | 🟠 Alto | Fluxo de visualização 3D | Os arquivos UEG encontrados no Drive estão em `.dwg`/`.dxf`/`.pdf`/`.blend` — nenhum em `.ifc`/`.obj`/`.glb` para leitura direta no `3dviewer.net`. | Exportar o modelo consolidado (`.blend`/`.rvt`) para **`.ifc`** ou **`.glb`** antes de abrir em `https://3dviewer.net/index.html`. |
| **INC-08** | Nomenclatura de `PLANTA_LO` | 🟡 Médio | ISO 19650 | O sufixo `PLANTA_LO` (abreviação de *Localização*) gera ambiguidade operacional com o status **`LO` (Liberado para Obra)**. | Renomear para `PLANTA_LOC` ou `IMPL` e reservar a sigla `LO` exclusivamente para o campo de status/revisão de liberação para obra. |
| **INC-09** | Separação de camadas (`D20/D21`) | 🟡 Médio | ISO 128-2 / NBR 16861:2020 | `PRANCHAS_D20_D21_UEG_A0_R07_REV04.dxf` concentra quase todos os elementos em apenas 5 layers (`0`, `UEG_CARIMBO`, `UEG_TEXTO`, `VIEWPORTS`), dificultando controle de penas CTB por hierarquia de espessuras. | Segregar layers por disciplina e hierarquia de traço (Extralarga `0,70`, Larga `0,35–0,50`, Média `0,25`, Estreita `0,13–0,18`). |
| **OK-01** | Dimensões dos PDFs A0 auditados | 🟢 Conforme | ISO 5457 / NBR 16752:2020 | Os 3 cadernos PDF (`PRANCHARIO_A0_D20_D21_R07_REV04.pdf`, `UEG_R07_PRANCHARIO_A0_D14_D16.pdf` e `UEG_SLMB_VO05C3_R01_PRANCHARIO_A0_18_FOLHAS.pdf`, 23 folhas no total) estão exatamente em **A0 Paisagem (`1189,0 × 841,0 mm`)**. | Manter o padrão de exportação A0 `1189 × 841 mm` nas próximas emissões. |
| **OK-02** | Esforços e Armação (Cálculo Estrutural) | 🟢 Verificado (EdiLabs) | ABNT NBR 6118 / Controle Estrutural | **Atualização informada em 14/12/2026:** Esforços e Armação verificados no **EdiLabs**. | Anexar o relatório/memorial exportado do EdiLabs + ART/RRT ao pacote final `01 - LIBERADO PARA OBRA` e refletir o detalhamento final nas pranchas DXF/PDF. |

---

## Checklist "Pronto para Plotagem / Liberação para Obra (LO)"
- [x] Esforços e Armação verificados no **EdiLabs** *(registrado em 14/12/2026 — anexar memorial/ART no pacote LO)*
- [ ] Arquivos finais publicados em `01 - LIBERADO PARA OBRA` sem tarja `NAO LIBERADO PARA OBRA`
- [ ] Carimbo `UEG | GEINFRA` completo com RT, CREA/CAU, ART/RRT e revisão atualizada
- [ ] 100% das notas e textos convertidos para a série ISO 3098 (`2,5 / 3,5 / 5,0 / 7,0 mm`)
- [ ] `PAGESETUP` verificado aba por aba em `ISO full bleed A0 (1189 × 841 mm)` escala `1:1`
- [ ] `EXTMIN`/`EXTMAX` corrigidos (`AUDIT` + `ZOOM Extents`)

**Status Final:** ⚠️ **PENDENTE DE EMISSÃO GRÁFICA/DOCUMENTAL PARA LO** — verificação estrutural no EdiLabs registrada (`OK-02`), restando corrigir `INC-01` a `INC-04` nos arquivos CAD/PDF para liberação oficial.
