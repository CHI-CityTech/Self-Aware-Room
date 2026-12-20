# Seed divergence in xenoculture: a two-world comparison

Nov 23, 2026 · @Gabriel

## Abstract

Two xenoculture worlds with identical rules and different origin seeds (2 and 7) were each run for 100,000 ticks, labelled 1 billion world-years. They diverged on 20 of 25 metrics after Holm correction, 19 with large effects (|Cliff's δ| ≥ 0.47), and formed two opposite regimes.

- Seed 2 became open and quiet: intake gene 0.73, art drive 0.037, about 11 small kinds, and interference aimed at other kinds (60%).
- Seed 7 became closed and expressive: intake 0.32, art drive 0.20, about 6 larger kinds, interference that rarely reached other kinds (17%), three times the dialect divergence, and 5.1× as many distinct motifs.

The rhythm of history did not differ detectably: era counts (22 vs 28), era and tradition durations, extinction (none) and energy inequality were similar. The intake gap was fixed within the first 10,000 ticks and held in every third of the run. An 8-seed ensemble shows both worlds are within the normal range, but their gap exceeds 96% of pairwise seed gaps on the key traits.

In a mirror experiment, a world's own art pulled its culture toward its past and made it more regular in both worlds. Neither world preferred its own art over a scrambled copy, and every other response depended on the seed.

## 1. Introduction

This report asks how much of a simulated non-human culture is fixed by its rules and how much is an accident of its origin. Xenoculture is an ecology of computational processes with no bodies, names or human drives. They hold energy, replicate across a 64-cell substrate, exchange symbols over bandwidth-limited channels, copy 12-symbol motifs from each other, merge, and jam each other's channels. Nothing in the model rewards communication, art or aggression; processes only persist and replicate.

An earlier run (seed 2) produced eras of dominance, a signalling convention that later faded, and a late collapse of motif novelty. A single trajectory cannot say which of these the model produces reliably. Here every parameter and every line of code is held fixed, and only the random seed changes: seed 2 against seed 7. Because the model is fully deterministic given its seed (verified: a fresh seed-2 world reproduces the stored run tick for tick), any difference between the two worlds comes from the origin and the stochastic history that follows from it.

## 2. Methods

**Model.** Both worlds use the identical `Config`: 64 cells on a small-world graph (ring degree 4, rewiring 0.08), alphabet K = 8, motif length 12, memory 48 symbols, channel bandwidth 28 symbols per tick, 150 initial processes from 6 founders. Upkeep includes a cost proportional to the zlib-compressed size of each process's memory. Full parameter values are in `summary.json` of each run.

**Runs.** Each seed ran 100,000 ticks through `deeptime.py`, which logs about 60 metrics every 20 ticks (5,000 samples per world) and snapshots every cell every 50 ticks. The time axis is labelled 10,000 world-years per tick, so the full run reads as 1 billion world-years; the label has no physical meaning.

**Statistics.** Consecutive samples are strongly autocorrelated, so samples are not treated as independent.

1. Each run is cut into 50 non-overlapping blocks of 2,000 ticks, and block means are the unit of comparison.
2. Seed differences are the difference of block means, with a 95% bootstrap interval (10,000 resamples of blocks), a Mann–Whitney U test, and Cliff's δ as effect size. p-values are Holm-corrected across all metrics tested.
3. The same comparison is repeated for the early, middle and late thirds of each run, to show whether the worlds converge or diverge over time.

**Ensemble baseline.** A two-world contrast cannot separate "seed 7 is unusual" from "seeds differ this much in general". Six further seeds (11–16) were run for 10,000 ticks with the same configuration. The first 10,000 ticks of seeds 2 and 7 join them, giving 8 worlds. Each long-run metric over that window is placed in the ensemble distribution, and the seed 2–seed 7 gap is ranked among all 28 seed pairs.

**Structural events.** Eras (runs of one dominant marker-kind), signal-meaning changes and cultural traditions are extracted from each run with the same thresholds. Era durations are compared with a Mann–Whitney test.

**Mirror experiment.** In each world the experiment branches at tick 43,157 (432 million world-years). The world is copied into four arms (control, own art, scrambled own art, and art from an unrelated seed-9 world, identical for both). Each arm runs 3,000 ticks of broadcast and 2,000 without, with 3 replicate seeds. Effects are the arm minus control, averaged over the second half of the broadcast.

## 3. Results

The two worlds diverge on 20 of 25 metrics after Holm correction, 19 of them with large effects (|δ| ≥ 0.47). The rhythm of their history (era counts and durations, tradition durations) does not differ detectably. Seed 2 became an open, quiet world of many small kinds; seed 7 became a closed, expressive world of few large ones.

### 3.1 The two worlds at a glance

Neither world went extinct. Seed 2 instantiated 213,271 processes and emitted 95,238 distinct motifs; seed 7 instantiated 343,400 processes (+61%) and emitted 490,128 distinct motifs (5.1×). Seed 7 also came close to extinction early, falling to 43 processes at about 40 million world-years (seed 2's minimum was 136). The seed also fixes the substrate's long-range links, so the two worlds differ in landscape as well as in founders.

&#91;image: Deep blooms of seed 2 and seed 7\]

*Figure 1. Each world's full history as a bloom: centre = tick 0, edge = tick 100,000, angle = substrate cell, colour = dominant marker-kind (palette slots are assigned per world), outer band = dominant motifs. The white chords are each world's long-range channels, which differ by seed.*

### 3.2 Statistical comparison

Rows are sorted by effect size. Means are over 50 blocks of 2,000 ticks; δ > 0 means higher in seed 7.

| Metric | Domain | Seed 2 | Seed 7 | Cliff's δ \[95% CI\] | Holm p |
| --- | --- | --- | --- | --- | --- |
| Intake gene (openness) | Signalling | 0.73 | 0.32 | −1.00 \[−1.00, −1.00\] | < 0.001 |
| Interference hitting non-matched | Conflict | 0.60 | 0.17 | −0.97 \[−1.00, −0.92\] | < 0.001 |
| Art drive | Art | 0.037 | 0.20 | +0.96 \[+0.90, +1.00\] | < 0.001 |
| Signal–environment MI (bits) | Signalling | 0.002 | 0.012 | +0.88 \[+0.78, +0.95\] | < 0.001 |
| Identity-marker diversity | Ontology | 0.41 | 0.23 | −0.85 \[−0.95, −0.73\] | < 0.001 |
| Regional dialect divergence (bits) | Signalling | 0.016 | 0.045 | +0.84 \[+0.72, +0.93\] | < 0.001 |
| Living processes | Ontology | 236 | 205 | −0.79 \[−0.90, −0.67\] | < 0.001 |
| Marker-kinds alive | Ontology | 11.3 | 5.9 | −0.77 \[−0.89, −0.62\] | < 0.001 |
| Response MI (bits) | Signalling | 0.001 | 0.005 | +0.74 \[+0.55, +0.89\] | < 0.001 |
| Replication failure rate | Expansion | 0.001 | < 0.001 | −0.71 \[−0.85, −0.54\] | < 0.001 |
| Share held by the dominant kind | Ontology | 0.22 | 0.33 | +0.69 \[+0.53, +0.84\] | < 0.001 |
| Kind entropy (bits) | Ontology | 2.94 | 2.09 | −0.69 \[−0.84, −0.52\] | < 0.001 |
| Token entropy (bits) | Signalling | 0.60 | 1.46 | +0.67 \[+0.50, +0.83\] | < 0.001 |
| Contended cells per 20 ticks | Conflict | 957 | 806 | −0.63 \[−0.81, −0.44\] | < 0.001 |
| Transfers to marker-matched | Ontology | 0.86 | 0.92 | +0.52 \[+0.33, +0.70\] | < 0.001 |
| Memory upkeep (bytes) | Conflict | 27.5 | 32.7 | +0.52 \[+0.32, +0.69\] | < 0.001 |
| Signal–action MI (bits) | Signalling | 0.021 | 0.031 | +0.51 \[+0.30, +0.71\] | < 0.001 |
| Instantiations per 20 ticks | Expansion | 42.2 | 57.3 | +0.48 \[+0.29, +0.67\] | < 0.001 |
| Interference acts per 20 ticks | Conflict | 71.3 | 34.5 | −0.48 \[−0.66, −0.28\] | < 0.001 |
| Informed expansion index | Expansion | 1.05 | 0.91 | −0.42 \[−0.62, −0.20\] | 0.002 |
| Motif variants alive | Art | 30.0 | 44.5 | +0.29 \[+0.07, +0.51\] | 0.07 |
| Energy Gini | Conflict | 0.55 | 0.52 | −0.28 \[−0.50, −0.04\] | 0.07 |
| Motif regularity | Art | 0.47 | 0.41 | −0.22 \[−0.45, +0.01\] | 0.18 |
| Cultural lines alive | Art | 13.3 | 21.4 | +0.18 \[−0.04, +0.40\] | 0.23 |
| Motif novelty | Art | 0.12 | 0.12 | +0.09 \[−0.13, +0.31\] | 0.45 |

A control comparison of seed 2 against itself gives δ = 0 on every metric with bootstrap intervals of about ±0.24, which sets the floor for a meaningful effect. Block means remain autocorrelated (median lag-1 r ≈ 0.8), so the p-values are optimistic; effect sizes and the ensemble ranking (3.8) carry the inference.

&#91;image: Cliff's delta per metric with confidence intervals, and by thirds of the run\]

*Figure 2. Left: Cliff's δ for each metric with 95% bootstrap intervals (blue = higher in seed 2, orange = higher in seed 7, grey = not significant after Holm). Right: δ in the early, middle and late thirds.*

&#91;image: Twelve metric trajectories for seed 2 and seed 7\]

*Figure 3. Twelve trajectories over the full run (seed 2 blue, seed 7 orange; faint = raw 20-tick samples, solid = smoothed).*

### 3.3 Ontology: what the processes became

Seed 2 fragmented: from the middle third onward it held about 11 kinds with the leading kind at 19–21% of processes. Seed 7 consolidated: about 6 kinds, the leading kind at 33–34%, and lower identity-marker diversity (0.23 vs 0.41). Seed 7 also directed more of its energy transfers to marker-matched processes (92% vs 86%). The number of eras (22 vs 28) and era durations (median 2,540 vs 2,030 ticks; Mann–Whitney p = 0.23) did not differ detectably.

### 3.4 Expansion

Seed 7 replicated more (57 vs 42 instantiations per 20 ticks) yet held fewer living processes (205 vs 236), so its processes turned over faster. Its replication choices were less informed by signals (index 0.91 vs 1.05, where 1.0 is uninformed). The by-thirds analysis shows this gap closing: seed 2 led strongly early (δ = −1.00) and seed 7 slightly ahead late (+0.29).

### 3.5 Signalling

The sharpest single divergence is the intake gene: seed 7 evolved to let in less than half as much incoming signal (0.32 vs 0.73), with no overlap between any blocks of the two runs. Despite hearing less, seed 7's signals carried more information about the environment (0.012 vs 0.002 bits) and about the emitter's action (0.031 vs 0.021 bits), receivers responded to them more (0.005 vs 0.001 bits), and regional dialects were three times as divergent (0.045 vs 0.016 bits). Its feeding token changed meaning 6 times (σ0 → σ4 → σ0 → σ4 → σ2 → σ4 → σ2), against once in seed 2 (σ1 → σ4).

&#91;image: History strips: eras, traditions and the feeding token\]

*Figure 4. History strips. Rows 1–2: dominant marker-kind (eras). Rows 3–4: dominant cultural tradition. Rows 5–6: the token used for feeding, coloured identically in both worlds (σ0–σ7).*

### 3.6 Art

Seed 7 maintained five times the art drive (0.20 vs 0.037 probability of emitting a motif per tick) for the whole run (δ = +1.00 in every third). Averaged over the run, motif novelty, regularity and the number of cultural lines did not differ significantly. The late collapse into single-symbol motifs is seed-contingent: in the final third, 99% of seed 2's dominant motifs were one symbol repeated, against 26% for seed 7.

### 3.7 Conflict

Seed 2 interfered twice as often (71 vs 35 acts per 20 ticks) and aimed it at other kinds (60% of acts hit non-matched processes, vs 17% in seed 7). 83% of seed 7's interference acts reached no process of another kind. Contention for compute was lower in seed 7 (806 vs 957 contended cells per 20 ticks), and memory upkeep was higher (32.7 vs 27.5 bytes). Energy inequality was similar (Gini 0.52 vs 0.55, not significant).

### 3.8 Ensemble context

Over the first 10,000 ticks, both worlds sit inside the 8-seed distribution (|z| < 2.3 on every metric). Neither origin is pathological. The seed 2–seed 7 gap is larger than 96% of the 28 pairwise gaps for intake, art drive, cultural lines, interference rate and number of kinds. These two seeds are therefore among the most different pairs in the ensemble, not a typical pair.

&#91;image: Ensemble z-scores of seed 2 and seed 7 among 8 seeds\]

*Figure 5. Each metric's mean over the first 10,000 ticks as a z-score among 8 worlds (grey = seeds 11–16). The right column gives the percentile of the seed 2–seed 7 gap among all 28 pairwise gaps.*

## 4. Mirror experiment in both worlds

In both worlds, broadcasting a world's own art made its art resemble its past art (+0.086 and +0.088 symbol-match against control) and more regular (+0.15 and +0.13). In neither world was its own art preferentially taken up: scrambled art spread as far as own art. Everything else about the response depended on the world.

Values are averages over 3 replicates, measured over the second half of the 3,000-tick broadcast, relative to control. Bracketed uptake ranges are per-replicate means over the whole broadcast, including its slow start, so they sit below the second-half averages.

| Effect vs control | Seed 2 own | Seed 2 scrambled | Seed 2 foreign | Seed 7 own | Seed 7 scrambled | Seed 7 foreign |
| --- | --- | --- | --- | --- | --- | --- |
| Carrying broadcast-derived motif (fraction) | 0.47 (0.21–0.44) | 0.51 (0.31–0.40) | 0.34 (0.18–0.29) | 0.70 (0.49–0.79) | 0.74 (0.68–0.87) | 0.43 (0.21–0.63) |
| Still carrying it 1,200–2,000 ticks after broadcast stopped | 0.34 | 0.49 | 0.34 | 0.33 | 0.25 | 0.02 |
| Resemblance to own past art (Δ match) | +0.086 | +0.005 | −0.018 | +0.088 | +0.070 | +0.001 |
| Motif regularity (Δ) | +0.15 | +0.05 | −0.04 | +0.13 | +0.09 | +0.02 |
| Distinct motifs in circulation (Δ) | −0.4 | −1.6 | +0.5 | −26.6 | −25.8 | −3.8 |
| Intake gene (Δ probability) | +0.017 | +0.006 | +0.005 | +0.083 | +0.062 | +0.082 |
| Memory upkeep during broadcast (Δ bytes) | +3.4 | +5.6 | +2.6 | +1.1 | +1.4 | +0.3 |
| Memory upkeep after broadcast (Δ bytes) | −1.5 | −0.4 | +0.3 | +2.0 | +2.1 | +0.9 |

&#91;image: Mirror experiment effects in both worlds\]

*Figure 6. Mirror-experiment effects relative to control in both worlds. Dots on the first panel are individual replicates.*

**Shared by both worlds.** Only own art pulled the culture back toward its past and made it more regular. Foreign art never did. Uptake of own and scrambled art was similar within each world.

**Different between the worlds.**

- Seed 7, the closed world, took up every broadcast more widely (70–74% for own and scrambled art vs 47–51%) and reopened in response: its intake gene rose by about 0.08 under every broadcast, a quarter of its baseline.
- Seed 7's motif diversity collapsed under own and scrambled art (−26 variants, more than half its circulating repertoire). Seed 2's diversity was unchanged.
- Seed 7 discarded foreign art almost entirely once the broadcast stopped (2% still carrying it, vs 34% in seed 2).
- In seed 2, own art left memory upkeep below control after the broadcast (−1.5 bytes), so its own art was the cheapest input to hold. Seed 7 showed the opposite (+2.0 bytes), so that earlier finding does not generalise.

Uptake varied widely between replicates in both worlds (for example 0.21–0.44 for seed 2's own art), so each world's mirror result rests on 3 replicates and should be treated as indicative.

## 5. Discussion

The rules set the rhythm of this world's history; the origin sets its character. Changing only the seed produced two coherent but opposite regimes, with effects as large as the scale allows.

### 5.1 What appears robust

These features held in both worlds and did not differ detectably:

- Turnover of dominance: 22 vs 28 eras, with indistinguishable era and tradition durations.
- No extinction over 100,000 ticks, and similar energy inequality (Gini 0.52–0.55).
- Signal–action coupling peaks early and then declines in both worlds; meaning is hard to sustain under these rules.
- Motif novelty averaged over the run is the same (0.12).
- A world's own art, played back, pulls its culture toward its past and makes it more regular.

### 5.2 What is seed-contingent

The largest differences form a consistent syndrome rather than independent accidents:

- **Open and quiet (seed 2):** high intake, low art drive, many small kinds, interference that reaches other kinds, a single stable word for feeding, and a late culture of single repeated symbols.
- **Closed and expressive (seed 7):** low intake, five times the art drive, few large kinds, interference that rarely reaches other kinds, more informative signals and stronger dialects, a feeding word that changed six times, and complex motifs that persisted to the end.

One plausible link runs through the memory-upkeep rule. A world that lets in less pays less to hold noise, which leaves room to spend energy on emission (art) and to keep more distinct, regional conventions. This is an interpretation, not a tested mechanism; testing it needs interventions on the intake gene.

The intake gap is fixed from the start: δ = −1.00 in every third, and both worlds sit on opposite sides of the ensemble mean within the first 10,000 ticks. Early lock-in of this one trait may be what sends each world into its regime.

### 5.3 Limitations

- Two long runs are one contrast. The ensemble shows these seeds are an unusually different pair, so their gap overstates the typical seed effect.
- Block means are still autocorrelated, so p-values overstate certainty. The direction and size of effects are the reliable output.
- The seed changes the substrate wiring as well as the founders, and these two causes are not separated here.
- The mirror experiment rests on 3 replicates per arm with high variance between them.
- "World-years" are a label (10,000 per tick) with no physical meaning.

### 5.4 Next experiments

- Fix the substrate graph and vary only the founder seed (and the reverse) to separate landscape from lineage.
- Run 20–30 seeds at full length to estimate how often each regime occurs.
- Clamp the intake gene at seed 7's level inside seed 2 to test whether intake causes the expressive regime.

## 6. Reproducibility

Every result here regenerates from the `xenoculture` package (Python 3.9+, numpy, matplotlib, scipy). Runs are deterministic given the seed.

```
python deeptime.py --run runs/deep  --seed 2 --target 100000 --years 1e9
python deeptime.py --run runs/deep7 --seed 7 --target 100000 --years 1e9
python ensemble.py --seeds 11 12 13 14 15 16 --ticks 10000
python mirror.py --checkpoint <world at tick 43157> --out runs/mirror7 --reps 3
python compare.py --a runs/deep --b runs/deep7 --out runs/compare
```

The mirror branch point is reached by running `deeptime.py` with `--target 43157` first, saving the checkpoint, then continuing to 100,000.

| File | Contents |
| --- | --- |
| `runs/compare/stats_blocks.csv` | Block means, differences, bootstrap intervals, p-values and Cliff's δ for all 25 metrics |
| `runs/compare/stats_thirds.csv` | δ per metric for the early, middle and late thirds |
| `runs/compare/stats_ensemble.csv` | 8-seed distributions, z-scores and gap percentiles |
| `runs/compare/structure.json` | Eras, language changes, traditions, totals |
| `runs/compare/mirror_compare.csv` | Mirror-experiment effects in both worlds |
| `runs/deep7/chronicle.md` | Seed 7's plain-language chronicle |
| `runs/deep/checkpoint.pkl`, `runs/deep7/checkpoint.pkl` | Both worlds at tick 100,000, resumable |
