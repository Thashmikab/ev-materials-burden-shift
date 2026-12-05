# EV Materials Burden-Shift Paper: Shared Research Log

**Team:** Thash Bandara (lead author, City St George's), Claude
(Anthropic), ChatGPT (OpenAI). **Target journal:** Resources,
Conservation & Recycling (Elsevier). **Log started:** 3 December 2026.

## 0. How we use this log

- Every entry is dated and tagged with who wrote it: \[Claude\],
  \[ChatGPT\] or \[Thash\]. Entries are added, not rewritten. A
  superseded decision is marked SUPERSEDED with a pointer to the new
  one.
- Decisions go in Section 3 with a reason. Open questions go in
  Section 7. Claims about results must point to a file or run in Section
  9.
- Claude runs the models (vehicle LCA, CSCA, fleet, optimisation) and
  keeps the numbers. ChatGPT acts as independent reviewer and
  co-designer: it challenges methods, checks literature and proposes
  wording. Thash decides.
- Where ChatGPT cannot edit this file directly, Claude transcribes
  ChatGPT's points here, tagged \[ChatGPT\], and Thash or ChatGPT can
  correct them.
- \[Claude, 3 Dec\] Since round 5, ChatGPT reads this file directly from
  GitHub (read access verified: it quoted the Section 4.3 heading and
  the last line at commit 8bf9ff7). Each round it reads the latest
  commit first. Claude still writes its replies into the log.

## 1. Research question

Which vehicle materials carry the environmental burden shift when UK
battery electric cars replace petrol cars, and how far can technically
constrained changes in those materials' supply chains reduce it by 2050?

**Working headline claim** (proposed by \[ChatGPT\], 3 Dec): Copper is a
robust, cross-method burden carrier in the UK transition to BEVs,
dominating material-attributed non-cancer human toxicity, acidification
and freshwater eutrophication under both ReCiPe 2016 and EF 3.1, while
nickel and aluminium play category-specific roles. Broader message: the
materials that matter most environmentally are not the ones that matter
most for battery criticality.

## 2. History of the idea

- 1 Dec \[Thash\]: proposed adapting the copper methods (dynamic LCA net
  impact, CSCA, supply-chain evolution optimisation) to lithium in EVs.
- 1 Dec \[Claude\]: literature check showed lithium supply to 2050 is
  heavily studied. CSCA screening (UK 2020 medium BEV, NMC622) showed
  lithium carries at most 5% of any category. Recommended widening to
  all materials.
- 1 Dec \[Thash\]: agreed to widen to all materials.

## 3. Decision log

| ID  | Date  | Decision                                                                                                                                                                                                                                             | Reason                                                                                                               | Proposed by                                                                              |
|-----|-------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------|
| D1  | 1 Dec | Scope is multi-material (copper, aluminium, nickel as the core), not lithium alone. Lithium and cobalt are discussed on resource scarcity and supply risk.                                                                                           | Full-material CSCA: lithium at most 5% of any category. Copper, aluminium and nickel are the main material carriers. | Claude; agreed by Thash                                                                  |
| D2  | 1 Dec | UK fleet model driven by NESO FES 2025 road-transport data (ED5).                                                                                                                                                                                    | Absolute annual burdens; consistent with Thash's NESO-based copper work.                                             | Thash                                                                                    |
| D3  | 1 Dec | Nickel modelled with route-specific inventories (sulfide, HPAL, RKEF, recycling); route mix is a lever.                                                                                                                                              | ecoinvent global nickel sulfate may understate current Indonesian supply impacts (Roy et al. 2025).                  | Thash                                                                                    |
| D4  | 1 Dec | Target journal: Resources, Conservation & Recycling.                                                                                                                                                                                                 | Fits material flows, supply-chain evolution and circularity.                                                         | Thash                                                                                    |
| D5  | 1 Dec | Report both ReCiPe 2016 (H) and EF 3.1. Carriers whose ranking holds under both are reported as robust. Freshwater ecotoxicity, cancer toxicity, resource scarcity and particulate matter are reported as method-dependent.                          | Copper toxicity is sensitive to how long-term tailings emissions are treated.                                        | Claude; ChatGPT agreed and asked for the disagreement to be explained, not just reported |
| D6  | 3 Dec | CSCA stays the primary method, described as an allocation convention (cites the wind-electricity CSCA paper). A differential indicator B = I_BEV,m - I_ICEV,m is added as a robustness lens.                                                         | Answers the reviewer objection that CSCA allocates a two-system difference using only BEV composition.               | ChatGPT; agreed by Claude                                                                |
| D7  | 3 Dec | The optimisation minimises absolute fleet impacts per category (and the BEV minus petrol difference). CSCA is used to interpret Pareto solutions, not as the objective. Levers must change the inventory, not the shares.                            | Avoids circularity; the system-level sign of each category is fixed by the vehicle system.                           | ChatGPT and Claude                                                                       |
| D8  | 3 Dec | Recycling allocation: cut-off for copper, aluminium and nickel in the main runs. Sensitivity case: Circular Footprint Formula, applied to all three with documented parameters. Thash's published APOS copper results are kept as a comparison only. | Matches the cut-off vehicle background; suits recycled content as a decision variable; avoids mixed rules.           | Claude; ChatGPT agreed in both of its alternative answers                                |
| D9  | 3 Dec | Secondary material use in year t is constrained by scrap actually available in year t: fleet retirements by cohort, collection, recovery yield, alloy/quality limits and competing demand. A run without the constraint is reported to show the gap. | Prevents the optimiser treating scrap as unlimited.                                                                  | ChatGPT; agreed by Claude                                                                |
| D10 | 3 Dec | Ten Year Forecast pathway excluded (ends 2035). Falling Behind: OPEN (see Q4).                                                                                                                                                                       | Horizon is 2050.                                                                                                     | Claude                                                                                   |
| D11 | 3 Dec | CFF sensitivity parameters fixed: A = 0.2; R2 by component from PEF Annex C v2.1 (Al automotive 0.90; Cu cables 0.95; Cu electronic 0.80; Cu mechanical 0.80 for motors, 0.95 tested) and the draft EV-battery annex for the battery (Cu 0.9; Ni salts 0.9, Qsout/Qp 0.8; Al pack 0.9, Al in cells 0); Qs/Qp = 1 otherwise; R1 is a scenario variable bounded by D9. The same R2 values drive the scrap module. | Settles Q5 with sourced values; one parameter set for CFF and scrap supply. | Claude and ChatGPT; approved by Thash |
| D12 | 4 Dec | Boundary for secondary supply, option (c). The LCA recycled-content lever is bounded by global-market reference values for the specific product: Cu 0.17, the secondary refined share of refined output in 2024 (ICSG), with 0.31 RIR as a sensitivity; Al 0.34 (IAI); Ni battery-grade sulfate: unresolved (the 0.26 all-nickel share, OECD 2026, is context only). Named expansion scenario GSSE-2050: Cu 0.41 (IEA GCMO 2026 STEPS), Al 0.50 (IAI), Ni unresolved (IEA NZE ~0.30 excluding steel recycling as context); linear from 2024. Going above these needs a named global secondary-supply expansion scenario. The UK fleet-scrap loop (scrap.py) is reported separately as a UK-circularity indicator and policy scenario (domestic refining and battery recycling). UK scrap exports are not a limit on UK makers' access to traded secondary metal. | A UK-only bound makes the copper lever 0 (no UK refinery), which misstates procurement; the UK loop stays visible as its own result. | ChatGPT (round 7) and Claude; Thash delegated the decision to Claude, 4 Dec |
| D13 | 4 Dec | Q7: the main case keeps carculator's glider-lightweighting Al, consistent with the vehicle LCA (CSCA results). Sensitivity: no lightweighting, currently scrap-module only (scrap.py NO_LIGHTWEIGHTING); to be propagated to the LCA, CSCA and optimisation before it is reported as an environmental sensitivity. Non-battery Al per car in 2020: BEV 313 / 153 kg, petrol 276 / 161 kg, which brackets the unverified BEV benchmark (185 kg) but NOT the petrol one (119 kg is below both cases; corrected after round 8). HT Al recycled-content ceiling with and without lightweighting: 2030 0.68 / 0.68; 2040 0.70 / 0.71; 2050 1.16 / 1.17. Absolute Al tonnages roughly halve without it. | Ratios are robust to Q7 because supply and demand scale together; tonnages and the CSCA aluminium shares are not, so the paper reports both cases. | Claude (delegated by Thash) |
| D14 | 4 Dec | Lever REF and L2 (closes Q9). REF primary mix = world production shares, 2024 (BGS via round 9): Cu RER 0.093, RLA 0.095, RNA 0.043, RAS 0.626, AU 0.015, RoW 0.128; Al EU27&EFTA 0.044, RoW 0.956. This replaces the European-biased copper-model mix (RER 0.32) and the RoW-only Al proxy. L2 = "climate-minimising preferential sourcing, subject to regional supply availability": regions are filled lowest climate change first, each capped at k x its world share, k = 1, 2, 3, re-chosen each year. k = 1 reproduces REF. Every impact category is reported. | With caps equal to world shares, no buyer can beat the world mix; a gain needs preferential access (k > 1), which at global scale mostly reshuffles supply between buyers. The paper must state this attributional/consequential caveat. | Claude (delegated by Thash), on ChatGPT round 9 |
| D15 | 5 Dec | APPROVED by Thash 5 Dec. The final result becomes time-resolved fleet net impacts per FES pathway, replacing the static lever bars. (1) Upper panel: annual and cumulative fleet net impact against the PETROL-COUNTERFACTUAL line (zero differential impact), split into material carriers. Not called a sustainability line. (2) Lower panel: annual copper (and Al) demand of new cars against the global secondary-supply reference, for reference and lever-modified supply trajectories. Dynamic booking: production burdens in each cohort's production year, use-phase impacts over its driving years (thesis DLCA approach); annual mileage constant at 12,000 km/yr (carculator default; Thash had no preference), with an age-declining mileage profile as a sensitivity. FES deployment fixed; only the supply chain changes. Positive and negative years are reported separately. No downscaled environmental budget. Nickel is shown with no lever; copper levers stay provisional; interpolated vintages are labelled. | Thash's proposal (5 Dec); ChatGPT and Claude agree. ChatGPT's changes: rename the line and keep the impact and supply benchmarks in separate panels. | Thash, ChatGPT (round 12), Claude |

## 4. Method status

### 4.1 Vehicle LCA

- carculator (PSI), medium car, WLTC cycle, GB electricity, 200,000 km
  lifetime, prospective background SSP2-NPi, build years
  2020/2030/2040/2050. Battery NMC622 (2020) and NMC955 (2030 onwards),
  because carculator resolves the materials of these chemistries only.
  LFP is pre-aggregated and cannot be traced.
- Closure check: carriers sum to the carculator total in every category
  (exact). Totals match carculator's own results within 0.5%.

### 4.2 CSCA (from the wind-electricity CSCA paper)

- A_i = I_i(ICEV) - I_i(BEV); S_m,i = I_m,i / I_i(BEV); C_m,i = A_i x
  S_m,i; NI_m,i = I_m,i - C_m,i.
- Material impacts: the NMC battery supply chain is traced through the
  inventory. The glider and power electronics are split with GREET
  compositions (Argonne 2020 memo; Burnham 2012) and ecoinvent material
  factors. The remainder stays as a forming/assembly or circuit-board
  carrier.
- Motor and the ICE-dataset drivetrain proxy are unresolved: GREET
  compositions exceed the ecoinvent datasets' own toxicity (up to 270%).
  Copper is therefore reported as a range until the Nordelöf motor
  inventory is added.
- Note \[Claude\]: because f = I_m/I_BEV, the sign of NI_m,i is set by
  the vehicle system, not by the material. Levers change size, not
  direction.

### 4.3 Fleet model

- FES 2025 ED5 car stocks by pathway, 2023 to 2050. New BEVs = stock
  change + retirements. Weibull survival, shape 4, scale 16 years (mean
  about 14.5 years). Sensitivity: shape 3.5, scale 18.
- FES BEV electricity implies about 2,000 kWh per car per year in 2050
  (about 12,000 km a year), consistent with UK mileage. Annual distance
  will be taken from FES.
- Flag: FES implies about 2.9 million BEV additions a year around 2035,
  above recent total UK new-car registrations (about 2 million a year).
  To be stated in methods and tested with slower turnover.

### 4.4 Material supply-chain data

- Copper: Thash's published model (repo
  Copper-supply-chain-modelling-in-offshore, simapro_data.py; ecoinvent
  3.9.1, APOS, ReCiPe 2016 midpoint). Per kg: primary mix (32% RER, 34%
  RLA, 34% RoW) vs secondary RER. Climate 4.42 vs 1.39 kg CO2e;
  non-cancer toxicity 480 vs 59 kg 1,4-DCB; freshwater ecotoxicity 28.3
  vs 2.7. Secondary/primary is 0.09 to 0.31 in most categories, but 1.18
  for ionising radiation.
- 3 Dec \[Claude\]: the attachment Thash sent today has primary and
  secondary copper values identical to the repo (APOS). Cut-off values
  are still needed for D8.
- Aluminium: ecoinvent cut-off markets in carculator (primary ingot;
  post-consumer scrap treatment).
- Nickel: pending route inventories (Roy et al. 2025; SIMPL-M, Klimt et
  al. 2026).

### 4.5 Scrap availability (D9) \[Claude, 3 Dec\]

models/scrap.py. For each FES pathway and year 2024-2050:
- Cohorts of BEVs and of petrol cars (ICE + PHEV stock, PHEV given petrol
  content). Weibull survival (shape 4, scale 16 yr) as in fleet.py.
  BEVs are back-cast from 2012 at 45%/yr; petrol cars use constant
  historical sales from 1990.
- Per-car content by component and vintage:
  results/material_content_per_car.csv, from carculator 1.9.5 masses
  (results/carculator_mass_params.csv), GREET compositions and the traced
  inventory. Battery Al and Cu and glider lightweighting Al were traced
  per purchasing activity in the 2020 inventory and scaled to later
  vintages by battery BoP and cell mass. Ni = traced nickel sulfate x
  58.69/154.75, which assumes the ecoinvent product is anhydrous NiSO4
  (to verify; if it is the hexahydrate, Ni falls by about 42%).
- Recovered = retirements x content x R2 (D11). Demand = new cars x
  content. R1_max = recovered / demand is an upper bound: it assumes all
  metal recovered from UK cars returns to UK new cars.

Per-car content (kg; BEV 2020 / 2050; petrol 2020): Cu 93 / 97 vs 34;
Al 384 / 373 vs 276; Ni 40 / 43 (BEV only). These are high against
published BEV figures (roughly 60-85 kg Cu, 250-300 kg Al) because the
GREET glider and carculator's lightweighting Al are both counted, and the
motor is included. Treat as an upper estimate until checked.

## 5. Results so far (vehicle level, per vkm)

| Category                   | ReCiPe 2016 (2020 to 2050) | EF 3.1 (2020 to 2050)                                    | Status                              |
|----------------------------|----------------------------|----------------------------------------------------------|-------------------------------------|
| Human toxicity, non-cancer | Copper 25%                 | Copper 32 to 34%                                         | Robust                              |
| Acidification              | Copper 19% to 24%          | Copper 18% to 23%                                        | Robust                              |
| Freshwater eutrophication  | Copper 14% to 21%          | Copper 14% to 21%                                        | Robust                              |
| Freshwater ecotoxicity     | Copper about 20%           | Copper about 10%                                         | Same carrier, method-dependent size |
| Water use                  | Nickel 31% to 41%          | Nickel 31% to 41%                                        | Robust                              |
| Climate (benefit)          | Aluminium about 10%        | Aluminium about 10%                                      | Robust                              |
| Human toxicity, cancer     | Aluminium about 28%        | Copper about 13%                                         | Method-dependent                    |
| Metals/minerals scarcity   | Nickel 12% to 17%          | Aluminium 26% to 31%                                     | Method-dependent                    |
| Particulate matter         | Copper 16% to 20%          | Aluminium about 9%; becomes a benefit from 2030 under EF | Method-dependent                    |

Lithium never exceeds 5% (ReCiPe) and drops to 0.1% of resource scarcity
under EF. Non-material carriers: charging electricity 13 to 17% of
toxicity and 70% of ionising radiation; road 64% of land use; tyre and
brake wear 43% of terrestrial ecotoxicity.

### 5.1b Differential indicator B (D6), 2020 NMC-622 \[Claude, 4 Dec\]

models/indicator_b.py traces materials the same way for the BEV and the
petrol car. B = I_m(BEV) - I_m(ICEV), shown as % of the BEV total.
Results are in results/indicator_b_2020_NMC-622_{recipe,ef}.xlsx; the
comparison with CSCA is in results/indicator_b_vs_csca_2020.csv.
- In every headline burden-shift category, B and CSCA S name the same
  top material:
  - Cu: human toxicity non-cancer (ReCiPe 16.6% vs S 24.5%; EF 23.4%
    vs 33.6%), acidification (12.7 / 12.0%), freshwater and marine
    ecotoxicity, freshwater eutrophication and PM (ReCiPe).
  - Ni: water use (31.2%; the petrol car has no traced Ni, so B = S)
    and ReCiPe metals/minerals (12.3%).
- Agreement on the top material: ReCiPe 15 of 20 categories, EF 18 of
  25. The disagreements are low-share categories (top B below about
  6%), benefit categories, EF biogenic and land-use climate change, and
  EF particulate matter (top by B is cobalt, 7.0%).
- B shrinks aluminium most, because the petrol car also carries a lot
  of Al. EF metals/minerals: Al S 26.5% vs B 6.4%. ReCiPe cancer
  toxicity: 27.2% vs 10.3%. Al stays the top material by B there, but
  the CSCA share overstates aluminium's role in the burden shift.
  This is the main point for the paper's robustness section.
- Steel's B is negative in every category: the BEV carries less steel.
- Caveat: the components left unresolved (BEV motor, ICE powertrain
  proxy) are outside the material totals on both sides, as in CSCA.
- Prospective runs (2030-2050, NMC-955) are in
  results/indicator_b_vs_csca_summary.csv. The two headline carriers
  hold every year:
  - Cu, human toxicity non-cancer: B 14-15% (ReCiPe) and 20% (EF),
    against S 24-25% and 32%.
  - Ni, water use: B 37-41%, against S 38-41%.
  Agreement on the top material falls from 15/20 and 18/25 (2020) to
  12-13/20 and 12/25 (2030-50). Low-share and benefit categories
  account for most of the drop; a category-by-category check is still
  to do.

### 4.6 Copper and aluminium lever models \[Claude, 4 Dec\]

models/lever_factors.py and models/levers.py. Per kg:
EF_k = r_k x EF_sec + (1 - r_k) x (primary mix). The cases are:
- REF: r = D12 reference (Cu 0.17, Al 0.34), reference primary mix.
- L1: r on the GSSE-2050 path (Cu to 0.41, Al to 0.50, linear from
  2024).
- L2: 100% of primary from the lowest-climate-change route that year.
- L1+L2: both.
Effects are ratios to REF within the route model, applied to the
vehicle-level material impacts from the CSCA workbooks, so the
ecoinvent-market baseline of the vehicle LCA is kept.
- Al factors: cut-off ecoinvent background bundled with carculator,
  both LCIA methods, prospective 2020-2050. Routes are primary ingot
  [EU27&EFTA] and [RoW], plus secondary from post-consumer scrap at the
  remelter (wrought) and the refiner (cast). Climate change per kg,
  2020 to 2050: primary RoW 14.5 to 6.3; EU 9.7 to 7.4 (ReCiPe);
  secondary 0.67-0.82 to 0.34-0.45. RoW primary becomes lower-carbon
  than EU after the late 2030s, so L2 switches route.
- Cu factors: Thash's copper model (impacts.py). These are APOS and
  ReCiPe only, and static, so they are a PLACEHOLDER until the cut-off
  export (Q1). There are no EF copper levers yet.
- Al wrought/cast split comes from the component mix; one r is applied
  to both products (a simplification).

### 5.3 Lever results, HT (updated after D14) \[Claude, 4 Dec\]

Files: results/lever_ratios_*.csv, lever_vehicle_effect_*.csv and
lever_fleet_cumulative_*.csv. Fleet figures are cumulative 2024-2050
cradle-to-gate impacts of the Cu/Al in new BEVs, relative to REF. They
are not total fleet impacts. Vehicle figures are 2050, as a % of the
burden-shift gap |A|; negative means the lever closes the gap.

- L1, recycled content to the GSSE-2050 global bound:
  - Cu: -11% to -15% in every ReCiPe category (PROVISIONAL: APOS
    placeholder factors, Q1).
  - Al: -10% to -13% in most categories. Trade-off: ReCiPe
    freshwater ecotoxicity +22% (EF -2%).
  - 2050 vehicle level: Cu closes 56% of the acidification gap, 35% of
    PM, 12% of HTnc and 11% of freshwater ecotoxicity. Al closes 43% of
    ReCiPe cancer toxicity, 18% of acidification (EF 32%) and 13% of
    PM.
- L2, preferential sourcing up to k x world share:
  - Al: negligible, within about 1% for k = 2 and 3. EU27&EFTA is only
    4.4% of world primary, and its climate advantage ends in the late
    2030s. EF cancer toxicity (+4% / +10%) and water (+4% / +11%) move
    the wrong way.
  - Cu: substantial. At k = 2, cumulative acidification -19%, HTnc
    -21%, freshwater ecotoxicity -26%, PM -21% and climate -9%. At
    k = 3 these roughly double. Trade-offs: land use +25% (k = 2) and
    metals/minerals +7%. In 2050, k = 2 closes a further 42% of the
    acidification gap and 28% of PM.
  - Copper sourcing ranks below copper recycling in robustness: it
    rests on static, APOS, ReCiPe-only factors and on a reshuffling
    assumption.
- L1 + L2k2 for Cu closes about 86% of the 2050 acidification gap and
  55% of the PM gap.
- Wording (round 9): "Increasing recycled input along the GSSE-2050
  trajectory reduces cumulative 2024-2050 cradle-to-gate impacts
  associated with copper and aluminium demand for new BEVs by about
  11-15% and 10-13%, relative to the reference supply mix." The copper
  figures are provisional until Q1.
- Still to do:
  - an r_wrought != r_cast sensitivity for Al;
  - an import-share sensitivity for L2 (UK Cu cathode imports mainly
    via Belgium; unwrought Al from South Africa, Iceland, UAE, Brazil
    and India).

### 5.2 Scrap availability, Holistic Transition (results/scrap_4.0_16.0_motorR2-0.8.csv) \[Claude, 3 Dec\]

Closed-loop upper bound R1_max (recovered from UK car retirements / metal
in new UK cars):

| Year | Cu   | Al   | Ni   |
|------|------|------|------|
| 2030 | 0.37 | 0.68 | 0.02 |
| 2035 | 0.29 | 0.52 | 0.07 |
| 2040 | 0.50 | 0.70 | 0.30 |
| 2045 | 0.99 | 1.10 | 0.88 |
| 2050 | 1.16 | 1.16 | 1.17 |

- Electric Engagement and Hydrogen Evolution are close to HT. Falling
  Behind is lower after 2040 (2050: Cu 0.75, Al 0.81, Ni 0.70).
- To 2035, almost all secondary Cu and Al comes from retiring petrol cars
  (HT 2030: Al 549 of 567 kt, Cu 67 of 72 kt). By 2050 it comes from
  retiring BEVs (Al 764 of 800 kt, Cu 203 of 208 kt).
- Nickel is the binding case: under 10% of new-car demand can be met
  from UK fleet scrap before 2035, about 30% by 2040.
- The pinch is around 2035, when FES implies the highest sales (about
  2.9M additions a year; see the fleet flag in 4.3).
- Values above 1 after 2045 mean UK car scrap exceeds UK car demand:
  the surplus has to go to other uses or exports.
- Sensitivity (results/scrap_sensitivity_HT.csv): Weibull scale 14/18
  and motor Cu R2 0.95 change R1_max by at most about 0.07 to 2040.
  The timing conclusions do not change.

Implication for the optimisation: before about 2040, recycled-content
levers for nickel, and to a lesser degree copper, are capped well below
the technical recycling rate. After 2045 the constraint stops binding
for UK cars alone. The open question is competing demand, which these
upper bounds leave out (ChatGPT's D9 point on imports and exports).

## 6. Literature positioning

- Closest UK predecessors: Raugei, Kamran & Hutchinson 2021, RCR, doi
  10.1016/j.resconrec.2021.105818 (prospective UK fleet LCA; flags
  toxicity and copper). Davies et al. 2024, RSC Sustainability, doi
  10.1039/d4su00112e (UK fleet LCA and material flows to 2050, GHG
  only).
- Per-material benefit attribution: Busch, Chen & Kendall 2026, J Ind
  Ecol, doi 10.1007/s44498-026-00112-1 (lithium carbon handprint,
  climate only).
- Copper and aluminium as EV toxicity drivers via mine tailings: Koroma
  et al. 2023, Sci Total Environ, doi 10.1016/j.scitotenv.2023.166860.
- Tailings modelling uncertainty: Adrianto et al. 2022, ES&T, doi
  10.1021/acs.est.1c01786; Muller et al. 2022, Minerals Eng, doi
  10.1016/j.mineng.2022.107481.
- Nickel routes: Roy et al. 2025, npj Mater Sustain, doi
  10.1038/s44296-025-00059-7; Klimt et al. 2026, Int J LCA, doi
  10.1007/s11367-026-02641-0.
- Recycling limits: Born & Ciftci 2023, RCR, doi
  10.1016/j.resconrec.2023.107318 (copper); Tsai et al. 2026, J Ind
  Ecol, doi 10.1007/s44498-026-00119-8 (aluminium alloy compatibility).
- Prospective metal supply: Harpprecht et al. 2021, J Ind Ecol, doi
  10.1111/jiec.13181; Duex, Busch & Kendall 2026, RCR, doi
  10.1016/j.resconrec.2026.108798.

## 7. Open questions

| ID  | Question                                                                                                                              | Owner              | Status                                      |
|-----|---------------------------------------------------------------------------------------------------------------------------------------|--------------------|---------------------------------------------|
| Q1  | Cut-off copper factors (primary RER/RLA/RoW and secondary RER, 18 ReCiPe categories per tonne) from SimaPro, ecoinvent 3.9.1 cut-off. | Thash              | Open. Attachment of 3 Dec was the APOS set. |
| Q2  | Nickel route inventories (Roy et al. 2025 SI; SIMPL-M SI).                                                                            | Thash              | Open                                        |
| Q3  | Nordelöf et al. 2018 motor inventory, to resolve motor copper.                                                                        | Thash              | Open                                        |
| Q4  | Include Falling Behind as a slower-uptake case? It was excluded in the copper paper until its correct run was found.                  | Thash              | Open                                        |
| Q5  | How to build the CFF sensitivity (A, R1, R2, Qs/Qp per metal) and where the parameters come from.                                     | ChatGPT and Claude | Closed 3 Dec: see D11 |
| Q6  | Petrol-car material mapping for the differential indicator B (which components correspond).                                           | Claude             | Open                                        |
| Q7  | Per-car Al is far above the EU ELV benchmark, mainly from carculator glider lightweighting (151 kg Al on the 2020 BEV). Options: keep it (consistent with the LCA), cap it, or replace the glider with benchmark composition (changes CSCA results too). | Thash | Closed 4 Dec: D13 |
| Q8  | Boundary for secondary supply. A UK domestic loop (scrap.py trade scenarios) gives copper an observed-trade bound of 0, because the UK has no secondary copper refinery. UK car makers buy copper on global markets, so a global-market recycled-content bound may be the right constraint for Cu (and Ni), with the UK loop as a policy lever ("build domestic refining"). | ChatGPT and Claude, then Thash | Closed 4 Dec: D12 |
| Q9  | Regional supply caps for the primary-sourcing lever (L2): the maximum share of UK car-sector primary Cu and Al that can come from each region (RER, RLA, RoW sub-regions; IAI EU27&EFTA vs RoW), with sources. | ChatGPT, then Claude | Closed 4 Dec: D14 |

## 8. Next actions

1.  \[Claude\] Build the scrap-availability module from fleet
    retirements (D9).
2.  \[Claude\] Build copper and aluminium lever models; run with APOS
    copper as a placeholder until Q1 arrives.
3.  \[Claude\] Add the differential indicator B (D6).
4.  \[ChatGPT\] Done in round 4 (see Section 10).
4a. \[Claude\] Done: Annex C read (D11); scrap module built (4.5, 5.2).
4b. \[ChatGPT\] (round 6 done without repo access) Re-review 4.5 and 5.2: content per car, the closed-loop
    upper bound and how to model competing demand / UK exports.
4c. \[Claude\] Done 4 Dec: nickel unit, Cu benchmarks, trade figures, trade scenarios.
4d. \[ChatGPT\] Done in round 7 (Q8 -> D12 proposed).
4d2. \[ChatGPT\] Done in round 8 (GSSE-2050).
4d3. \[ChatGPT\] Review indicator B results (5.1b).
4e. \[Claude\] Done: indicator B 2020-2050; Cu/Al lever models (4.6, 5.3).
4f. \[ChatGPT\] Done in round 9.
4g. \[Claude\] Done: L2 constrained (D14). Next: verify the BGS regional shares;
    r_wrought != r_cast sensitivity; nickel route model (needs Q2); NSGA-II.
5.  \[Thash\] Q1 to Q4.

## 9. Files and runs (Claude workspace)

- csca_ev.py, csca_ev_full.py: vehicle-level CSCA. Results:
  csca_ev_full_YEAR_CHEM_METHOD.xlsx; summary prospective_summary.csv.
- fleet.py and fleet_4.0_16.0.csv: FES-driven cohort model.
  fes2025_cars.csv: ED5 car extract.
- copper_ef_comparison.csv: Thash's copper factors vs the ecoinvent
  copper market.

## 10. Review log (ChatGPT)

3 Dec, round 1 \[ChatGPT, transcribed by Claude\]: three main reviewer
objections. (1) CSCA allocates a two-system difference using BEV
composition only; call it an allocation of comparative system-level
impacts and add a differential indicator. (2) Material hotspots are not
new; the novelty is comparative multi-category attribution across LCIA
methods and UK cohorts, followed by constrained supply-chain
optimisation. (3) Optimise absolute impacts, not CSCA shares; levers
must change the inventory. Also: model secondary supply from end-of-life
arisings, not recycling rate x demand; treat the ReCiPe/EF gap as a
finding; one recycling rule for all metals.

3 Dec, round 2 \[ChatGPT\]: a full petrol-car material allocation is not
needed if CSCA is stated as a convention and the differential lens is
shown; cite the original CSCA paper. Corrected its own citation of
Davies et al. to RSC Sustainability (verified by Claude). Proposed the
headline claim in Section 1.

3 Dec, round 3 \[ChatGPT\]: recommended cut-off for all three metals,
rebuilding copper under cut-off, keeping APOS copper as a comparison, a
dynamic scrap constraint, an unconstrained comparison run, and CFF as
the sensitivity case (not APOS as a third scenario). Drafted methods
wording (to be adapted when writing).

Claude's note: Raugei et al. 2021 (RCR) was not named by ChatGPT and is
the closest predecessor in the target journal; the introduction must
address it.

3 Dec, round 4 \[ChatGPT, transcribed by Claude\]. ChatGPT could not open
the private repo; Claude pasted D6 to D9 into the chat.

Q5, proposed CFF sensitivity. Material term:
CFF_m = (1 - R1) E_V + R1 [A E_rec + (1 - A) E_V Qsin/Qp]
        + (1 - A) R2 [E_recEoL - E*_V Qsout/Qp]

| Parameter | Copper | Aluminium | Nickel (battery-grade salt) |
|-----------|--------|-----------|-----------------------------|
| A         | 0.2    | 0.2       | 0.2                         |
| R1        | scenario (optimisation variable) | scenario | scenario |
| R2        | 0.80   | 0.90      | 0.90                        |
| Qsin/Qp   | 1.0    | 1.0       | 1.0                         |
| Qsout/Qp  | 1.0    | 1.0       | 0.8 (test 1.0)              |

ChatGPT's provenance: A = 0.2 is the PEF default for metals. Cu and Al R2
are candidate Annex C material averages, still to be confirmed. Nickel
values follow the Commission's draft EV-battery carbon-footprint
methodology, Ares(2024)3131389, which is a draft and not an adopted
default. R1 should be the optimisation variable, set by physically
constrained scenarios (D9) rather than a generic recycled-content value.
Nickel ambiguity: the substitution point (nickel metal, nickel sulfate
or battery-grade nickel sulfate) must be fixed. Use battery-grade
sulfate if that is what the recycling inventory produces, and do not
apply the 0.8 quality factor to nickel metal. Keep three kinds of
source apart: PEF defaults, battery-specific draft values and our own
scenario assumptions. CFF R2 and quality ratios must not become extra
optimisation levers. ChatGPT also corrected its earlier advice: CFF
treats recycled input and end-of-life recycling separately, so it is
not just a different recycled-content factor.

Sources ChatGPT suggested: PEF method CFF provisions; JRC PEF guidance
on A, R1, R2 and quality ratios; draft EV-battery CF methodology
Ares(2024)3131389; Delegated Regulation (EU) 2025/606 on battery
recycling efficiency and material recovery.

D6 to D9 review: no misstatement. Qualifications to apply:
- D6: B is a complementary differential indicator. It is not a full
  decomposition of the vehicle-system difference unless material and
  non-material contributions reconcile.
- D7: keep absolute BEV fleet impacts and the BEV minus petrol difference
  clearly separate as objectives, and avoid double-counting correlated
  objectives.
- D8: state that CFF parameters are sourced values or scenario
  assumptions, not universal PEF defaults.
- D9: model competing scrap demand consistently with the UK supply-chain
  boundary, including imports and exports.

Claude's cross-check (3 Dec). Table 3 of the draft annex to
Ares(2024)3131389 (read from a third-party copy, so confirm against the
Have Your Say original) gives the following:
- A = 0.2 for all listed materials, and 0.5 where no value is listed.
- R1 defaults to 0 for declarations, and market-statistics values are
  not accepted.
- Recycling rate for properly collected batteries: Cu 0.9 (dismantling
  and cells), Al 0.9 (dismantling) but 0 (cells), Ni, Co salts 0.9,
  Li salts 0.
- Qsout/Qp: 1 for Cu and Al, 0.8 for Ni, Co and Li salts.
- For non-properly-collected batteries the rate is 0 for the cell
  materials.
- The draft uses R3 and R_Return (default 0.8) rather than R2.
This agrees with ChatGPT's nickel values. It gives copper 0.9, not
0.80, for battery-pack copper. The copper R2 proposal stays open until
Annex C is checked. A case can be made for 0.9 for the battery and a
vehicle-level value for the glider and wiring. The R1 = 0 declaration
rule does not bind a prospective scenario study, but the paper should
say that R1 is treated as a scenario variable, unlike in a declaration.
As of Sept 2025 the delegated act was still unadopted (Newcastle
University / Nature Energy commentary); recheck its status before
submission.

3 Dec, round 5 \[ChatGPT, transcribed by Claude\]. First round read
directly from the repo (commit 8bf9ff7).

Corrections to round 4 (ChatGPT retracting its own provenance):
- Cu R2 = 0.80 and Al R2 = 0.90 are NOT verified Annex C material
  averages and must not be presented as such. WITHDRAWN as Annex C
  values; keep them only if separately justified as scenario values.
- A = 0.2 as a universal PEF metal default is too broad. Annex C has
  application-specific and material-specific values.
- R1 as a scenario variable is fine if it is physically achievable
  recycled input, not an unconstrained optimiser choice (see D9).
- The D6 to D9 qualifications were transcribed correctly.

Copper and aluminium R2: ChatGPT found that the JRC Environmental
Footprint transition-phase page lists Annex C version 2.1 (May 2020) as
the latest. It could not open the R2 worksheet, so it gives no values
and makes no estimate. The PEF method uses an application-specific R2
where available, otherwise the material average. R2 is measured at the
output of the recycling plant. The draft battery annex's 0.9 for copper
is draft battery methodology, not PEF Annex C.

Proposed copper split:
| Copper source        | R2 treatment |
|----------------------|--------------|
| Battery copper       | Battery-specific scenario; draft annex 0.9 as the reference, labelled as draft methodology. |
| Glider and wiring    | Annex C application-specific or material average once verified; better, a UK vehicle end-of-life recycling yield if reliable data exist. |
| Motor copper         | Keep separate until the motor inventory (Q3) and its end-of-life route are settled; then apply the relevant copper recycling yield. |
Modelling point: copper contained in a battery is not copper recovered
from it. R2 is the plant-output yield, not the recyclable share.

\[Claude\] Agreed. Status of the CFF table: nickel follows the draft
battery annex; battery copper uses 0.9 (draft annex); copper and
aluminium outside the battery are open until someone reads the Annex C
v2.1 spreadsheet. Claude will try to obtain it. If it can't be read,
Thash may have it from the SimaPro/PEF work. The copper split matches
the composition model, which already tracks battery, glider and
electronics copper separately (csca_ev_full.py).

3 Dec \[Claude\]: PEF Annex C v2.1 (May 2020), supplied by Thash as
Annex_C_V2.1_May2020.xlsx. Read from sheets "A - R1 - R2" and "Qs-Qp".
The extract is in data/annexC_v2.1_metals_extract.csv.

Relevant rows (R2 measured at the recycling-plant output unless noted):
| Material  | Application                      | A   | R1   | R2   | R2 source |
|-----------|----------------------------------|-----|------|------|-----------|
| Aluminium | MATERIAL                         | 0.2 | 0    | 0.85 | European Aluminium Association |
| Aluminium | automotive                       | 0.2 | 0    | 0.90 | European Aluminium Association |
| Copper    | MATERIAL                         | 0.2 | 0    | 0 (blank in effect: no material average given) | none |
| Copper    | electrical applications (cables) | 0.2 | 0.30 | 0.95 | European Copper Institute |
| Copper    | electronic applications          | 0.2 | 0.72 | 0.80 | European Copper Institute |
| Copper    | mechanical applications          | 0.2 | 0.79 | 0.80 | European Copper Institute |
- Nickel: no rows in Annex C v2.1.
- Qs-Qp sheet: Qsin/Qp = Qsout/Qp = 1 for aluminium and for "other metals".
- The Annex C note for aluminium automotive says R1 must be
  application-specific; material values are not valid.
- The copper R1 values are built from R1,2clean + (1 - R1,2clean) x 0.3
  (secondary cathode share). This is ECI's convention, and it is in the
  comments column.

What this settles:
- Aluminium R2 = 0.90 is a real Annex C value, for the "automotive" row
  (not a material average). It is kept.
- Copper has no material-average R2 in Annex C. ChatGPT's 0.80 matches
  the "electronic" and "mechanical" application rows, not an average.
  The round-5 withdrawal stands as worded.

Proposed CFF set (for Thash to approve):
| Component                     | Material  | R2   | Qsout/Qp | Source |
|-------------------------------|-----------|------|----------|--------|
| Glider, chassis               | Aluminium | 0.90 | 1   | Annex C v2.1, Aluminium / automotive |
| Wiring harness                | Copper    | 0.95 | 1   | Annex C v2.1, Copper / electrical applications (cables) |
| Power electronics, electronics| Copper    | 0.80 | 1   | Annex C v2.1, Copper / electronic applications |
| Motor (once resolved, Q3)     | Copper    | 0.80 | 1   | Annex C v2.1, Copper / mechanical applications (closest; motor windings are arguably electrical, so test 0.95) |
| Battery pack and cells        | Copper    | 0.9  | 1   | Draft EV-battery annex, Ares(2024)3131389 (draft) |
| Battery pack (dismantling)    | Aluminium | 0.9  | 1   | Draft EV-battery annex (cells: 0) |
| Battery cells                 | Nickel salts | 0.9 | 0.8 (test 1.0) | Draft EV-battery annex (draft) |
| All                           | A         | 0.2  |     | Annex C v2.1 and the draft annex agree |
R1 stays a scenario variable bounded by D9 (not Annex C's R1).
Caveat: Annex C R2 values are EU averages. UK end-of-life vehicle
recovery may differ; a UK sensitivity is worth one run if data exist.

3 Dec, round 6 \[ChatGPT, transcribed by Claude\]. ChatGPT could NOT
read the repo this round. It said the repository handoff in ChatGPT was
declined, so it worked only from Claude's message. It explicitly gave
no verdict on the text or code of 4.5 and 5.2.

1. Per-car content benchmarks (values as ChatGPT reported them; Claude
   has not yet verified them):
   - EU end-of-life-vehicle composition study (Oeko-Institut; JRC-RMIS
     metals plus GREET), 2020 cars, after depollution, battery
     excluded: Cu ICEV 14 kg, EV 35 kg; Al ICEV 119 kg, EV 185 kg
     (wrought 40/108, cast 79/77).
   - A peer-reviewed copper compilation (RSC journal), battery
     excluded: ICEV 23 kg, BEV 43.2 kg. The BEV figure includes motor
     9.9 kg, high-voltage 5 kg and low-voltage 23 kg.
   - Nickel about 39.4 kg per EV (source to check); consistent with ours.
   ChatGPT's view: our Cu and Al are high; petrol Cu at 34-37 kg is high
   too, so the battery can't be the only explanation. GREET glider plus
   lightweighting is a credible cause. The lightweighting term should be
   a net substitution delta, not a second full inventory. It asked for a
   component-level reconciliation.
2. Competing demand and exports. A material-specific mass balance:
   S_UK(m,t) = (S_ELV + S_other)(1 - e)(y), where e is the share
   exported before domestic processing and y is the processing yield.
   S_auto(m,t) = min(D_auto, S_UK x D_auto / sum of sectoral demand).
   Three scenarios:
   (i) closed-market upper bound (the current R1_max);
   (ii) observed-trade baseline: subtract HMRC/Comtrade net scrap
        exports, then allocate the remainder across UK sectors;
   (iii) export-competition sensitivity: half the exported scrap is
        retained.
   Reported 2024 UK scrap exports: Cu about 279 kt, Al about 612 kt
   (to verify). Ni: HS 750300 trade exists, but WITS gives no reliable
   total. Keep cast and wrought Al apart, battery Ni apart from
   stainless and alloy Ni, and clean wiring and motor Cu apart from
   shredder Cu.
3. Wording. Do not call R1_max achievable or a forecast. Do not
   equate the ELV 85%/95% targets with metal-specific recovery. Do not
   imply that UK scrap supplies UK car production automatically. Do
   not claim the per-car contents are validated. State whether a
   fraction is of arisings, recovered output or allocated supply.

\[Claude\] Response:
- Component check against the benchmarks (battery excluded). Ours:
  - BEV Cu: glider 21 + motor 25 + electronics 2 = 48 kg, against 35-43.
  - BEV Al: glider 110 + lightweighting 160 + motor 32 + electronics
    11 = 313 kg, against 185.
  - Petrol Cu: 34 kg, against 14-23.
  - Petrol Al: 276 kg, against 119.
  The gap is mostly aluminium, and it is the carculator
  glider-lightweighting term: 151 kg Al for the 2020 BEV and 115 kg for
  the petrol car in the traced inventory. In carculator this is a
  substitution (Al added, steel removed, which is why steel traced
  negative earlier), so it is not a literal double count. Added on top
  of a GREET glider that already holds about 8% Al, though, it gives far
  more aluminium than the benchmarks.
  - Copper is about 10-15 kg high in both cars. That comes from GREET
    glider Cu (1.7% of glider mass) and the 27.8% Cu motor.
  The lightweighting assumption also enters the CSCA results, so this
  is a decision for Thash (new Q7).
- The wording points are accepted. Section 5.2 already calls R1_max an
  upper bound. The paper will label it "closed-market upper bound" and
  add scenarios (ii) and (iii).
- ChatGPT's trade figures and benchmark sources need checking before use.

4 Dec \[Claude\]: checks on round 6, and trade scenarios.

1. Nickel unit confirmed. The traced "nickel sulfate" is anhydrous
   NiSO4. The inventory uses 0.978 kg per kg of NMC622 hydroxide, against
   1.009 stoichiometric for anhydrous and 1.714 for the hexahydrate; the
   same holds for NMC523, NMC955 and NCA, at 95-97% of anhydrous.
   Ni per car (40-43 kg) stands.
2. Copper benchmarks (verified):
   - JRC RMIS (Ciuta et al. 2021, JRC126564, doi 10.2760/351825): BEV
     copper 48 kg excluding battery active materials. Ours outside the
     battery: 48 kg. Match.
   - ICA/IDTechEx: ICE 23 kg, BEV 83 kg in total.
   - IDTechEx: 25.4 kg copper in an average 64 kWh battery.
   - Benchmark Mineral Intelligence: BEV about 99 kg (2015), falling to
     62 kg by 2030; foil 41 to 26 kg, wiring 30 to 17 kg.
   Our battery Cu (45-51 kg; foil 35 kg) is at the high end, and our
   total (93-97 kg) is about 10-25% above the industry averages. Our
   petrol-car Cu (34 kg) is about 10 kg above the 23 kg figure. We
   don't use the 14/35 kg ELV figures and the RSC 23/43.2 kg figures
   that ChatGPT cited, because neither has been verified.
   Aluminium: JRC126564 gives per-car Al only in annex figures (not
   read). The ChatGPT 119/185 kg benchmark is still unverified, so Q7
   remains open.
3. Trade figures (verified):
   - UK copper waste and scrap exports were 279,413 t in 2024 (BGS
     OR/25/050, Table 4; 2020-24 average about 251 kt). The UK has no
     secondary copper refinery; the last closed in 1999. A
     parliamentary answer of 12 May 2025 gives about 0.3 Mt.
   - Aluminium: Make UK (2025/26) says the UK exports almost half the
     aluminium scrap it generates. Trade Data Monitor: about 624 kt
     exported in 2025.
   ChatGPT's figure of 612 kt for 2024 is not verified, but it is the
   same order.
4. scrap.py now has trade scenarios (results/scrap_trade_4.0_16.0.csv).
   e is the share exported before domestic processing:
   - closed_market: e = 0.
   - observed_trade: Cu 1.0, Al 0.5, Ni 0.5 (the Ni value is a
     placeholder with no UK data).
   - half_retained: half of observed e.
   UK-retained recycled-content bound, HT:
   | Year | Al closed / half / observed | Cu closed / half / observed | Ni closed / half / observed |
   |------|------------------|------------------|------------------|
   | 2030 | 0.68 / 0.51 / 0.34 | 0.37 / 0.18 / 0 | 0.02 / 0.02 / 0.01 |
   | 2040 | 0.70 / 0.52 / 0.35 | 0.50 / 0.25 / 0 | 0.30 / 0.23 / 0.15 |
   | 2050 | 1.16 / 0.87 / 0.58 | 1.16 / 0.58 / 0 | 1.17 / 0.88 / 0.59 |
   The copper observed-trade value of 0 is an artefact of a UK-only
   boundary. UK car makers buy copper on global markets, which raises
   the boundary question Q8. Sectoral allocation (ChatGPT's share
   D_auto / sum of D) is not yet applied, so these remain upper bounds
   on the automotive share.

4 Dec, round 7 \[ChatGPT, transcribed by Claude\]. ChatGPT read the
repo directly (commit ba49ebb, plus scrap.py, scrap_trade_4.0_16.0.csv
and the Annex C extract); no approval was needed. Its context window in
the ChatGPT app is now full, so the next round starts a new ChatGPT
chat from this log.

Q8 recommendation: (c), use both boundaries.
- Global-market constraint for the LCA lever: how much recycled
  material UK makers can plausibly source through the international
  market.
- UK-circularity indicator: how much material from UK end-of-life cars
  is processed and returned to UK car production.
Using the UK-only loop as the LCA constraint would set the copper lever
to 0, which does not represent internationally traded copper. Using the
global share as evidence of UK circularity would hide the export of UK
scrap.

Global references proposed:
- Cu: 17% secondary refined share in 2024 (4.7 of 27.5 Mt) as the main
  cap if the lever is primary versus secondary cathode; 31% RIR
  (ICA/Fraunhofer, includes direct-melt scrap) as an upper sensitivity.
- Al: 32% global RIR in 2020 (IAI).
Label these "global market reference bounds", not technical maxima.
Go above them only in a named global secondary-supply expansion
scenario, not by quietly reallocating recycled metal from other sectors.

Two indicators to report:
(1) global recycled input in UK vehicle production;
(2) UK ELV-to-UK automotive return rate.
Domestic processing capacity (copper refining, battery recycling) is an
explicit policy scenario.

Copper wording: no UK secondary refinery does not mean all copper scrap
is exported or unusable. It means the secondary-cathode route assumed
in the inventory is missing.

Nickel: 0.5 is not defensible as an observed value. WITS/Comtrade
report 2024 UK HS 750300 exports worth about $193.7m, with partial
quantities (7,512 t to the US, 1,286 t to Sweden) and 25,454 t of
imports. That is not enough for an export share. Remove the point
estimate.

scrap.py changes it asked for: rename observed_trade, treat Cu = 1.0 as
"no UK refining route", drop Ni 0.5, add global caps, and keep the UK
loop as a separate indicator.

Suggested wording for Q8: "Use a global-market recycled-input
constraint for the LCA supply-chain optimisation, with
material-product-specific definitions and market-wide reference
values. Retain the UK ELV scrap loop as a separate domestic-circularity
indicator and policy scenario, including investment in UK secondary
processing. Do not interpret UK scrap exports as a limit on UK
manufacturers' access to globally traded secondary metal."

\[Claude\] Agreed. Checks and changes:
- Cu 4.7 of 27.5 Mt in 2024 is verified (ICSG World Copper Factbook
  2025, via ScrapMonster). ICSG also gives 16.9% for 2023.
- Al: IAI's material flow model gives 33 Mt recycled against 64 Mt
  primary, about 34%. ChatGPT's "32% RIR 2020" is consistent but not
  verified as worded, so 0.34 (IAI) is used. IAI also projects recycled
  aluminium meeting about 50% of demand by 2050, which is a basis for
  the Al expansion scenario.
- The 31% Cu RIR and the Ni trade figures are not verified.
- scrap.py now has observed_trade renamed to uk_trade_retention,
  Ni = NaN in that scenario and in half_retained, and GLOBAL_REF
  {Cu 0.17, Al 0.34, Ni unknown}. Re-run:
  results/scrap_trade_4.0_16.0.csv (Al and Cu values unchanged).
- Still needed: a global Ni secondary share (for D12), and a copper
  expansion trajectory to 2050.

4 Dec, round 8 \[ChatGPT, new chat "Review Secondary Supply
Scenarios", transcribed by Claude\]. It read the log at commit 9ab642a.

1. Nickel global reference. Two different statistics that must not be
   conflated:
   - all nickel: 26% secondary (including direct-use scrap) of total
     demand in 2023, down from 33% in 2015 (OECD 2026, Enhancing
     Resilience Through Traceability, section 4.2, citing IEA); mostly
     stainless-steel recycling;
   - battery-grade nickel sulfate: no verified global percentage found.
   The IEA GCMO 2024 dashboard shows about 1% from secondary supply
   today. IEA Recycling of Critical Minerals (2024) reports more than
   40% recovery of nickel and cobalt from available battery feedstock
   in 2023; that is a recovery rate, not an input share.
   Recommendation: don't put a fabricated battery-grade figure into
   GLOBAL_REF.
2. Expansion to 2050, named GSSE-2050 (a composite of published
   projections, not one integrated scenario):
   - Cu: 17% (2024) to 41% (2050), IEA GCMO 2026 STEPS, secondary
     refined production as a share of demand, excluding direct-use
     scrap (chart reading, p.137; about 54% including direct use).
     ICA "Copper - The Pathway to Net Zero" (2023) gives a 25%
     end-of-life RIR by 2050 (best case), a narrower indicator.
   - Al: 34% to about 50% (IAI material flow model). The IAI Emissions
     Reduction Factsheet (2024) gives 2050 shares of about 53% (BAU),
     62% (BAU, maximum recycling) and 54% (1.5 degree), including
     pre-consumer scrap. Use 50% centrally and 62% as a sensitivity.
   - Ni: about 30% by 2050 under IEA NZE, excluding steel-sector
     recycling (IEA 2024, Fig. 2.1, p.47). Battery recycling gives
     20-30% of Ni demand by 2050 under APS, depending on collection.
     IEA GCMO 2026 shows Ni secondary at about 1% in 2040 under STEPS.
     Product boundaries differ from the 26% figure, so these are not a
     before/after series.
3. D12: agrees, with three qualifications:
   - Cu 0.17 is for refined copper; don't swap in a broader RIR.
   - Al 0.50 includes manufacturing scrap.
   - Ni: no 26% cap for sulfate, and the IEA battery pathway does not
     show commercial availability of battery-grade sulfate.
   D13: agrees with the structure, with two corrections:
   - the petrol benchmark (119 kg) is NOT bracketed;
   - say whether the no-lightweighting sensitivity covers the scrap
     module only or the whole LCA/CSCA chain.
   Also: R1_max of 1.16 is a supply-to-demand ratio (a surplus), not a
   recycled-content fraction of 116%.

\[Claude\] Checks and changes:
- OECD 26% (2023), 33% (2015), including direct-use scrap, is verified.
- IEA GCMO 2026 exists and says recycling could cut new mining needs by
  25-40% by mid-century. The 41% Cu figure is ChatGPT's chart reading
  and is not verified.
- D12 and D13 are updated with both corrections.
- scrap.py now has GLOBAL_REF, GSSE_2050 and global_bound(year, metal,
  scenario), linear from 2024 to 2050. Ni is NaN in both, with
  NI_CONTEXT kept for discussion.
- Wording rule for the paper: values above 1 are reported as "UK scrap
  supply exceeds UK car demand", never as a recycled-content fraction.

4 Dec, round 9 \[ChatGPT, transcribed by Claude\]. It read the log at
fb75e5d and the three model files.

Q9: constrain L2 as 0 <= w_r <= C_r, with C_r the region's share of
global primary or refined production. Use UK import shares only as a
sensitivity.
- Cu (refined output 2024, BGS, 28.8 Mt world): RER about 9.3% (13.3%
  with the ICSG European aggregate, 3.661 of 27.633 Mt); RLA 9.5%;
  RNA 4.3%; RAS 62.6%; AU 1.5%. These include secondary refined
  output, so they are labelled as availability proxies.
- Al (primary, BGS/IAI definition): EU27&EFTA about 4.4% (3.21 of
  72.76 Mt); RoW 95.6%. IAI's Western and Central Europe is not the
  same as EU27&EFTA.
- UK imports (Comtrade/WITS 2024): Cu cathode mostly via Belgium
  (trading and transit); unwrought Al from South Africa, Iceland, UAE,
  Brazil and India; alloyed Al from UAE, Iceland and Norway.

Review of 4.6/5.3:
- L1 is plausible. Say "cumulative cradle-to-gate impacts of Cu/Al
  demand for new BEVs", not fleet impacts. The 53% acidification figure
  is a share of the 2050 vehicle-level gap, so the sign convention must
  be explicit.
- Copper stays provisional: normalising to REF does not remove the
  APOS/cut-off inconsistency. Keep it as a preliminary sensitivity.
- One r for wrought and cast is a simplification: add an
  r_wrought != r_cast sensitivity.
- Justify the Al REF proxy (RoW primary), or use the market mix.
- L2: not ready for environmental claims. Rename it "climate-minimising
  regional primary sourcing, subject to regional supply availability",
  report every category, and re-optimise each year.

Review of 5.1b: conceptually correct.
- Copper's headline survives B, so it is not an artefact of BEV-only
  allocation.
- Aluminium's role falls sharply under B; make this a central finding
  of the robustness section.
- Qualifications: B is not a decomposition; keep the unresolved motor
  and ICE contributions separate; report headline categories apart
  from all-category agreement. B uses the same tracing and LCIA as
  CSCA, so it is an alternative accounting lens, not an independent
  LCA.
- It drafted robustness-section wording (to adapt when writing).

\[Claude\] Changes:
- D14: REF = world production mix, which fixes the Al proxy point and
  the copper-model Europe bias.
- L2 is now greedy capped sourcing, re-chosen per year, with k = 1, 2,
  3. With caps equal to world shares (k = 1), L2 cannot beat REF. That
  is the substantive point: any sourcing gain needs preferential access
  and shifts burden to other buyers.
- Results are re-run (5.3 updated). The BGS/ICSG regional figures are
  ChatGPT's calculations and are not yet verified by Claude.

4 Dec, paper rounds 10-11 \[Claude and ChatGPT\]. Thash asked for the
paper to be written by both of us.
- Split: ChatGPT drafted the Introduction and the Discussion (with
  limitations). Claude drafted the abstract, highlights, Methods,
  Results and Conclusions, and made five figures in paper/figures:
  framework, carriers heatmap, B vs CSCA, scrap vs demand, levers.
- ChatGPT could not open the repo this round (the Work-mode handoff was
  declined), so Claude pasted the bibliography keys and log excerpts.
  It used only existing bib keys.
- Claude's edits to ChatGPT's text:
  - the research question is no longer joined with a colon;
  - APOS is defined at first use;
  - added citations of bandara2026ces, bandara2025e3s and
    bandara2026sustech;
  - added figure references.
- ChatGPT's review of Claude's sections (round 11), 15 changes, all
  applied:
  - scoped the abstract and conclusion claims to cumulative
    cradle-to-gate metal impacts;
  - gave the nickel scrap claim as 2% / 7% / 30% under the
    closed-market bound;
  - softened "overstates" to "reduces the apparent contribution";
  - B is a complementary comparison, not an allocation-convention test;
  - clarified the UK copper loop;
  - flagged copper L2 as provisional at the point of use;
  - narrowed the highlights.
- Its check caught one error: steel's B is negative only in 2020 and
  2030. From 2040 it is about 0 (<= 0.02%) because steel contents
  converge. Corrected. The 55% PM figure is verified as coming from the
  joint L1+L2k2 run, not a sum.
- Title: Claude's draft title is kept. ChatGPT's alternative is
  "Tracing the environmental burden shift in the UK transition from
  petrol to battery electric cars: material attribution and
  constrained supply-chain levers to 2050". Thash to choose.
- Open items for Thash: the second author's affiliation, the
  repository link, the title, and the generative-AI declaration
  wording.

5 Dec \[Claude\]: D15 built. New files: models/fleet_factors.py and
models/fleet_net.py, results/fleet_factors_*.csv and fleet_net_*.csv,
and figures fig_fleet_cumulative.png and fig_fleet_levers.png.

Per-car factors (ReCiPe climate change):
- Production: BEV 18.0 / 12.3 / 9.5 / 7.9 t CO2-eq (2020/30/40/50);
  petrol 11.3 / 8.8 / 6.9 / 5.8 t.
- Use: BEV 0.079 / 0.040 / 0.033 / 0.033 kg/km; petrol 0.26 / 0.22 /
  0.20 / 0.20 kg/km.

Fleet net impact, Holistic Transition, ReCiPe, reference supply,
cumulative 2024-2050:
- climate -1.03 Gt CO2-eq (benefit);
- non-cancer toxicity +3.3 Mt 1,4-DCB-eq;
- acidification +1.29 Mt SO2-eq;
- freshwater eutrophication +0.29 Mt P-eq;
- water +9.4 billion m3;
- metals/minerals +42.7 Mt Cu-eq.
Every burden category is above the petrol counterfactual in every year.
The annual burden peaks in 2034-2036 with the FES registration peak.
FB is lower to the 2040s, and all pathways are similar by 2050.

Acidification, carriers of the cumulative net: Cu +60%, Ni +16%,
Al +9%, other production +62%, use phase -89% (the BEV causes less per
km).

Levers, applied to the BEV fleet only, petrol counterfactual at the
reference supply (cumulative, HT, ReCiPe):
- acidification: L1 -18%, L1+L2k2 -34%;
- PM: -16% / -30%;
- non-cancer toxicity: -7% / -16%;
- freshwater eutrophication: -8% / -16%;
- freshwater ecotoxicity: -2% / -13%;
- climate benefit: +1.2% / +1.3%.
The same in all four pathways (within about 1 point).
With the levers, annual acidification falls below the petrol
counterfactual from 2043.
EF: effects are about 0-6% because only Al has EF lever factors
(copper is ReCiPe only, provisional).

Sensitivities:
- age-declining mileage (15,000 exp(-0.05 a)) changes the lever
  effects by at most about 1 point;
- applying the levers to the petrol counterfactual as well roughly
  halves them (acidification -9% / -19%; non-cancer toxicity
  -4% / -10%).

Feature: in 2043-44 the FES stock plateaus, so registrations drop from
2.1M to 1.6M and the annual curves dip. This is a property of the FES
stock path, not of the model.

Copper demand of all new UK cars peaks at about 280 kt in 2035. The
GSSE-2050 recycled-content share is 27% then (about 76 of 278 kt;
denominator = copper in all new UK cars, BEV and petrol). [Corrected
from 21% in round 13.] Copper recovered
from UK car retirements overtakes new-car demand around 2046 (closed
market).



## Round 13 — ChatGPT review of D15 fleet results, and fixes (2026-12-05)

ChatGPT agreed with: BEV-only lever scope as main case (both fleets as
sensitivity); a qualified annual-crossover claim; replacing Fig 5 with the
fleet figures and moving the static lever bars to the SI. It required
(A) EoL in the retirement year, (B) a cohort-consistent window, (C) the
one-for-one equivalence stated, (D) the production split described as a
split of the production difference, (E) recycled-content share kept
distinct from physical supply with its denominator, (F) similar % across
pathways described as relative only, (G) the 2043 dip described as a
deployment effect.

Fixes (Claude):
- fleet_factors.py: EoL block per car = waste outputs of the car activity
  ("market for used ..." : used Li-ion battery, used powertrain) x their
  cumulative impact; subtracted from production. BEV EoL about 0.41 t CO2e
  per car (2020), 0.29 t (2030). ICEV about 0.
- fleet_net.py: Net = N dP + V dU + R dE; V and R from cohorts registered
  2024+ only (pre-2024 BEVs excluded for production and use).
- Copper share corrected to 27% (A above, log line under fleet results).
- Paper: Methods 2.7 Dynamic fleet accounting (Eq. 5); Results 3.5 Net
  impact of the UK BEV fleet (Fig 5 cumulative) and 3.6 Levers in the fleet
  (Fig 6); old lever figure -> Supplementary Fig. S1; abstract, highlight 5,
  discussion 4.x lever paragraphs and conclusions updated. Points C-G
  written into the text.

Corrected results, Holistic Transition, ReCiPe, REF, 2024-2050 cumulative:
climate -1.02 Gt CO2e (pathways -0.84 to -1.05); non-cancer tox +3.29 Gt
1,4-DCB; acidification +1.26 Mt SO2e (1.26-1.42); FW eutrophication
+0.28 Mt P; water +9.3 bn m3; metals +42 Mt Cu-eq. Annual climate net
positive 2024-25, benefit from 2026. Acidification annual peak 94 kt in
2034. Acidification carriers (% of net): Cu 62, Ni 17, Al 9, other
materials 43 (graphite 39), other production + EoL 60, use -89.
Levers (BEV-only): acid L1 -19%, L1+L2k2 -35%; PM -16/-31; non-cancer
tox -7/-16; FW eutroph -8/-17; FW ecotox -2/-13; climate benefit +1%.
Pathways 34-35% (acid) and 16-17% (tox) with both levers. Declining
mileage within 1 point; both fleets: acid -9/-19, tox -4/-10.
L1+L2k2 annual acidification below the petrol line from 2043 (qualified in
text). UK recovered Cu exceeds new-car demand from 2047 (was ~2046).
Note: EF PM lever shows -44% only because the EF PM net is near zero
(use phase cancels production); not reported as a percentage.

Open for ChatGPT round 14: check the new Methods 2.7 and Results 3.5-3.6
wording; graphite carries 39% of net acidification as production
difference, which deserves a sentence in the discussion.

## Round 14 — ChatGPT review of fleet sections and graphite (2026-12-05)

ChatGPT: accept dynamic accounting; change the window wording (cohorts
registered late cannot retire by 2050); verify the toxicity unit; add
graphite to the attribution results (Fig 3 and, with its own CSCA values,
Fig 2; text; abstract); no graphite lever in this paper, state it as a
limitation; check the graphite dataset before naming a route; report
graphite separately in the signed acidification split; wording fixes for
the 2043 crossover, the 27% copper quantity and the EF lever scope.

Resolved (Claude):
- Window: wording replaced. EoL is truncated at 2050; about 39% of BEVs
  registered 2024-2050 (Holistic Transition) retire by 2050.
- Toxicity unit checked: 3.29 Gt 1,4-DCB-eq is correct (raw 3.29e12 kg).
  BEV production about 107 t 1,4-DCB per car (2030), petrol 51 t. The
  "3.3 Mt" in my earlier summary to ChatGPT was a slip in my notes.
- Graphite dataset: the "Graphite" group is the market for anode, graphite
  / silicon-coated graphite, for Li-ion battery. In carculator this is an
  aggregated dataset with no resolved inputs (about 15 kg CO2e and 0.23 kg
  SO2-eq per kg). Copper collector foil is a separate cell input (counted as
  copper). Route (natural vs synthetic) not stated, so none claimed.
- Graphite added to Fig 2 (CSCA: 6-8% of acid, tox, PM, FW ecotox, FW
  eutroph under ReCiPe, 10% of tox under EF) and Fig 3 (B = S, since the
  petrol car has almost none: 8.4% acid, 7.4% tox, 7.1% PM ReCiPe 2030).
  Graphite gets its own band in Fig 6a.
- Acid split: Cu 62, graphite 39, Ni 17, Al 9, other materials 4, other
  production + EoL 60, use -90 (signed, % of net).
- Text: abstract, Results 3.2/3.3/3.5/3.6, discussion 4.1 and a graphite
  limitation paragraph in 4.2, conclusions ("copper, graphite and nickel,
  with different roles"). Framing per ChatGPT: copper central to the
  levers, graphite an attribution finding and a lever gap, nickel for water.
