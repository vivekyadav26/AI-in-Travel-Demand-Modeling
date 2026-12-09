# What should change in an agency's population synthesizer?

**Last reviewed:** 2026-12-09
**Terms:** linked terms are defined in the [glossary](glossary.md). You don't need it to follow the note: each term is explained in plain words where it first appears.

---

## 1. What's the short answer?

The method agencies use today works and should stay but experiment with the new methods. The weak point of the existing methods is the sample: it can only copy households that are present in it. If a specific type of household was never surveyed, it never appears in the synthetic population. The totals still match, but it goes unnoticed. 

New AI methods can fill those gaps, because they learn patterns instead of copying records. But every one of them also invents some households that cannot exist.

My recommendation: use an AI method only to *add* households to the sample, throw out the impossible ones with simple rules, and leave the rest of the process as-is. LLM synthesizers, populations that evolve to the forecast year, and synthesizers that also write travel diaries are worth watching, but they require more testing (which I plan to do in upcoming weeks). 

If you are new to population synthesis, section 2 explains how it works, starting from the basics.

---

## 2. What is a population synthesizer?

An activity-based travel model ([ABM](glossary.md#short-definitions)) simulates the day of every person in a region: who works, who drives, where they go and how. To do that it needs a list of every household and every person in the region, with details such as age, income, household size, number of workers, number of cars, etc.

However, that list doesn't exist. The census publishes overall counts, and surveys describe only a small share of households compared to full population. A population synthesizer builds the list from these two pieces:

- **Totals, called [controls](glossary.md#short-definitions).** Census counts for each zone, such as "600 households in this zone own a car." They say *how many*, but not *who*.
- **A sample, called the [seed](glossary.md#short-definitions).** A few thousand real households with every detail filled in, usually from the Census Bureau's [PUMS](glossary.md#short-definitions) records or a household travel survey. They say *who*, but only for a few.

The synthesizer copies sample households until the copies add up to the totals. The number of copies of each household is its **weight**.

For example. One zone has 1,000 households. 600 own a car and 400 don't. 500 have one or two people and 500 have three or more. The sample has four households:

| Sample household | People | Cars | Weight (copies) |
|---|---|---|---|
| A | 1 | 1 | 100 |
| B | 2 | 0 | 400 |
| C | 4 | 2 | 250 |
| D | 3 | 1 | 250 |

Every total matches. Households with a car: A + C + D = 600. Without a car: B = 400. Small households: A + B = 500. Large households: C + D = 500.

Last, the weights are turned into whole households (called [integerizing](glossary.md#short-definitions)), and each household is placed in a zone and the travel model takes it from there.

Keep this example in mind. Something is missing from it, and section 4 comes back to it.

---

## 3. How is it done today?

Most agencies find the weights by **reweighting**: start every sample household at the same weight, then adjust the weights step by step until every total matches. It is done by following techniques

- **[IPF](glossary.md#iterative-proportional-fitting-ipf)** (iterative proportional fitting) scales the weights to match one set of totals, then the next, and repeats until all of them match. Deming & Stephan (1940) gave the fitting step. Beckman et al. (1996) turned it into the PUMS-plus-totals procedure most US agencies still use.
- **[IPU](glossary.md#short-definitions)** (iterative proportional updating) does the same, but matches household totals and person totals at the same time, for example households by size *and* persons by age (Ye et al., 2009).
- **[Entropy balancing](glossary.md#entropy-and-entropy-balancing)** matches the totals while keeping the weights as even as possible, so that no single household is copied far more than the rest.

Agencies trust reweighting for three reasons:

- **It is realistic.** Every synthetic household is a copy of a real household from the sample, so it does not invent households of its own.
- **It is well understood.** The method has been in use for decades, and its behavior and limits are well documented.
- **It is fast.** Moreno & Moeckel (2018) extended IPU so that it matches totals at three geographic levels at once. With it, they built a synthetic population of 4.5 million people for the Munich region in under 1.5 hours.

All of these methods work in the same two steps. First, they find a weight for each sample household. Then they turn the weights into whole households and place each household in a zone (Yaméogo et al., 2021).

Where there is no sample at all, sample-free methods build households from the totals alone (Barthelemy & Toint, 2013). Lenormand & Deffuant (2013) compared them with sample-based ones.

---

## 4. What does today's method miss?

Going back to the initial example: The zone has 500 large households and 400 households without a car. But no sample household is both large *and* car-free. So the synthetic zone has no large, car-free households at all. In the real zone there may be dozens, such as a family of five that gets around by transit.

Reweighting cannot fix this. A household that is not in the sample cannot be copied, whatever weights are chosen. And every total still matches, so the gap does not show up in the usual checks. Checks of synthetic populations often stop at the one-attribute-at-a-time totals (Rezvany et al., 2024, citing Kukic et al., 2024).

Sometimes reweighting cannot match every total. Suppose a zone's totals include a count of large, car-free households, but the sample used for that zone has none. No choice of weights can produce them. Classic IPF then keeps adjusting without settling on an answer. Most software stops after a set number of rounds, or misses that total on purpose, and reports the closest fit it found. This is called the zero-cell problem. IPU gets around it by borrowing: when a type of household is missing from the zone's sample, IPU looks at how common that type is in the sample for the whole region and uses that as a small starting value for the zone (Ye et al., 2009, as described by Khachman et al., 2021). That lets the fit finish, but the underlying problem remains: a kind of household that was never surveyed anywhere in the region still cannot appear.

![A seed-sample strip with one household missing; the gap runs down through auto ownership, day pattern, destinations, mode and assignment](../assets/synthesis/popsyn-missing-household.svg)

*Illustrative. A household type missing from the seed is missing from every model after it, and no step reports it.*

The missing household is not missing from the synthetic population alone. The travel model never sees it, so its car ownership, its daily pattern, its trips and its transit use are missing from every result that follows.

---

## 5. What are the two kinds of zero?

Researchers call a combination of attributes with no households in it a "zero." There are two kinds, and they need opposite treatment.

- **Missed but real** ([sampling zero](glossary.md#short-definitions)): a combination that exists, but that the sample happened to miss. The large, car-free household from the above example. These should be filled.
- **Impossible** ([structural zero](glossary.md#short-definitions)): a combination that cannot exist, such as a ten-year-old with a driver's license. These should never be filled.

Unfortunately, in the sample, the two kinds look exactly the same. Count the sample households that are large and car-free, and you get zero. Count the ten-year-olds with a driver's license, and you also get zero. Nothing in the sample says that the first zero is an accident of who was surveyed and the second is a fact of life. A method that learns only from the sample therefore has no way to know which empty combinations it should fill and which it must leave empty. That knowledge has to come from outside the sample, for example from rules that an analyst writes down, such as "no driver's license under 16."

| Method | Fills missed-but-real households? | Creates impossible households? |
|---|---|---|
| Reweighting (IPF, IPU, entropy) | No | No, with one exception (below) |
| AI generators (VAE, GAN, LLM and others) | Some | Some |

The exception: to converge during rewrighting, some tools put a small value into every empty cell. That can let impossible combinations in, unless someone checks which empty cells are impossible and which were only missed. Borrowing from the region's sample (section 4) is safer at this point, because everything it borrows is a real household from somewhere in the region.

Every method in this note is an answer to this trade-off. With a generator, you get the households the sample missed only by risking some impossible ones (Kim & Bansal, 2023; Lim et al., 2026).

---

## 6. What are the new AI methods?

The new methods do not copy sample households. They learn how attributes go together, such as income with cars or age with employment, and then generate new households from what they learned. That is how they can produce the large, car-free household the sample lacked. It is also how they can produce a ten-year-old with a driver's license: a combination of attributes that each look normal on their own.

They can broadly be classified into broad four categories and they differ in how they learn the patterns: from a diagram of dependencies that a person can read and check, at one end, to a large language model trained mostly on text, at the other. They are listed below roughly from the oldest and simplest to the newest. All four share the strength and the weakness described above, so the choice between them comes down to how well they balance the two, how much data and computing they need.

- **[Bayesian network](glossary.md#bayesian-network).** A diagram of which attributes depend on which, for example cars depending on income and household size, with a probability table for each link. A new household is generated one attribute at a time. 

- **[VAE](glossary.md#variational-autoencoder-vae)** (variational autoencoder). A neural network that squeezes each household down to a few numbers and learns to rebuild it from them. Picking new numbers and rebuilding gives new households. 

- **[GAN](glossary.md#generative-adversarial-network-gan)** (generative adversarial network). Two neural networks trained against each other. The first, the generator, creates households. The second, the discriminator, is shown a mix of generated and real households and tries to tell which is which. Each time the discriminator spots a generated household, the generator adjusts to make its households more realistic. In theory, training ends when the discriminator can no longer tell the two apart. 

- **LLM** (large language model, the kind behind ChatGPT). Each household is written as a line of text, such as "age 34, female, 2 cars." The model either learns from survey records to write new lines (Lim et al., 2026), or is asked to build households from examples or from published tables alone (Jones et al., 2026).

Diffusion models, another family of generators, appear in section 11 under outputs.

---

## 7. How do you tell if a synthetic population is good?

The usual check is whether the totals match. That is necessary but not enough: two populations can match the same totals and still contain different households. Two more questions matter.

- **Is each household realistic?** This is [feasibility, also called precision](glossary.md#short-definitions): the share of generated households whose combination of attributes exists in reality. Reweighting always scores 100%, because it only copies real households.

- **Does it cover the real variety?** This is [diversity, also called recall](glossary.md#short-definitions): the share of real combinations that the method produces at least once. Reweighting can never score higher than the sample's own coverage.

![Feasibility (precision) against diversity (recall) for synthesizers in Lim et al. 2026 and Abbasi et al. 2026; reweighting methods sit on the 100% line](../assets/synthesis/popsyn-feasibility-diversity.svg)

*Feasibility against diversity, as reported in two studies with different data. Compare points within a study, not across. Fit to the control totals is a third measure and is not shown.*

Two more measures are worth knowing:

- **[SRMSE](glossary.md#standardized-root-mean-square-error-srmse)** (standardized root mean square error) measures how far the synthetic mix is from the real one. Zero is a perfect match. The useful version checks pairs and triples of attributes crossed together, not just one at a time.

- **[Effective sample size](glossary.md#entropy-and-entropy-balancing)** asks how many sample households are really carrying the result. Reweighting can match every total while copying a handful of households hundreds of times each.

---

## 8. What has the research found?

- **Generators fill gaps but invent impossible households.** Train a VAE on a 5% sample of pooled Korean travel surveys (over a million people in all), and more than a quarter of the combinations it generates don't exist in the full data (71.8% precision). With the authors' feasibility penalty, it is still about one in five (79.2%) (Kim & Bansal, 2023). Reweighting the same 5% sample would avoid that problem, since it only copies people who were actually surveyed, so every combination it produces is real. But it would have the opposite problem: anyone in the full data whose combination of attributes did not make it into the 5% sample would be missing from the result. This is the trade-off from section 5 in real numbers. The generator buys some of the missing people at the cost of impossible ones, and reweighting avoids the impossible ones at the cost of the missing people.
- **Closing the gap is hard.** A GAN trained on the 2018 Montreal travel survey and the 2016 census together, with a penalty that rewards diversity, reached 50.4% recall (Abbasi et al., 2026, preprint). Papers define recall differently, so that number doesn't compare directly with others, but by its own measure half of what is in the real data never appeared.
- **No method is good at both yet.** On the Korean surveys, a VAE reached 81.5% recall at 73.6% precision. A fine-tuned small LLM (a distilled GPT-2), with attribute order taken from a Bayesian network, reached 95.3% precision at 76.0% recall but fit the totals less well (Lim et al., 2026).
- **A large LLM used off the shelf is realistic but not varied.** GPT-4o, given a few examples, was reasonably feasible (84.6% precision) but recovered only half the real combinations (50.2% recall) (Lim et al., 2026).
- **Cost matters.** The fine-tuned GPT-2 needed about 3 hours to generate a million records on one desktop GPU, against about 0.1 hours for a VAE or GAN. Generating the population of Seoul with GPT-4o would cost about $9,400 in API fees (Lim et al., 2026).
- **With good sample data, reweighting still builds better households.** In a test on one Newcastle neighborhood, IPU beat a sample-free GPT-4o synthesizer on household composition, with SRMSE 0.081 against 0.206 (Jones et al., 2026).
- **Most AI methods generate people, not households.** Travel models need households: who lives with whom, and who shares the cars. Many GAN and LLM papers, including the two above, generate persons only. Household-level options exist: one-step Gibbs sampling generates the household and its members in one pass (Kukic et al., 2024), and a VAE with a separate model for each household size is another, whose authors recommend adjusting the result with IPU afterward (Sané et al., 2025).

---

## 9. What should an agency do?

![Where each new method plugs into the population synthesis pipeline, from adopt now to watch](../assets/synthesis/popsyn-when-to-adopt.svg)

*Where each method plugs in, and how much evidence it needs before an agency should use it.*

### Do now

- **Treat totals as estimates, not exact counts.** Census totals for small areas come with a [margin of error](glossary.md#margin-of-error-and-soft-controls). Letting the fit miss uncertain totals a little ([soft controls](glossary.md#margin-of-error-and-soft-controls)) uses tools agencies already have. No new software is needed.
- **Report more than the totals.** Alongside fit, report how many distinct sample households are used and the effective sample size per [PUMA](glossary.md#short-definitions). Report fit on pairs and triples of attributes, not just single ones. Run several random seeds and report the spread.

### My Next Step: the pilot (based on above synthesis)

Put a generator in front of the existing reweighting step and change nothing after it.

1. Train a Bayesian network or VAE on PUMS plus the household survey for the region.
2. Generate candidate households and drop the ones that break explicit [rules](glossary.md#short-definitions) (no one under 16 living alone, no driver's license under 16, and so on).
3. Add the survivors to the sample and run the existing IPU or entropy balancer against the same totals.
4. Integerize and place as now.

![Three panels of household records: the seed sample; generated records added and one rejected by a rule; the enlarged pool weighted by the existing balancer](../assets/synthesis/popsyn-swap-the-seed.svg)

*The seed grows; the controls, the balancer and everything after stay the same. Illustrative records and weights.*

This order keeps the audit trail where it is now, since the totals are still matched by the same reweighting step. Impossible households are caught in one place. Pieces of this already exist in the papers: IPU followed by [CTGAN](glossary.md#generative-adversarial-network-gan) for India, where CTGAN adds attributes to the IPU population (Neekhra et al., 2023); a household VAE whose authors recommend adjusting its output with IPU (Sané et al., 2025); and a maximum entropy model fitted through a Gibbs-sampled pool (Degli Esposti, 2026, preprint).

The pilot passes if the totals fit as well as before, more distinct sample households are used, no rule is broken, and travel model outputs on [holdout](glossary.md#short-definitions) zones are stable (within the [noise floor](glossary.md#noise-floor)) or closer to observed.

## Background reading

- [Glossary](glossary.md): the methods and measures this note uses, each with a worked toy example.
- [Population synthesis papers index](../papers/02-population-synthesis.md): longer summaries of Lim et al. (2026), Jones et al. (2026), Abbasi et al. (2026), Kim & Bansal (2023), Badu-Marfo et al. (2022), Borysov et al. (2019) and Sun & Erath (2015).
- For the standard method, start with Beckman et al. (1996) and Ye et al. (2009). For the problem this note is about, start with Kim & Bansal (2023) and Lim et al. (2026).

## References

- Abbasi, F., Patterson, Z., & Farooq, B. (2026). Enhancing diversity and feasibility: Joint population synthesis from multi-source data using generative models. arXiv:2602.15270. *Preprint.* <https://arxiv.org/abs/2602.15270>
- Badu-Marfo, G., Farooq, B., & Patterson, Z. (2020). A differentially private multi-output deep generative networks approach for activity diary synthesis. arXiv:2012.14574. *Preprint.* <https://arxiv.org/abs/2012.14574>
- Badu-Marfo, G., Farooq, B., & Patterson, Z. (2022). Composite travel generative adversarial networks for tabular and sequential population synthesis. *IEEE Transactions on Intelligent Transportation Systems*, 23(10), 17976–17985. <https://doi.org/10.1109/TITS.2022.3168232>
- Barthelemy, J., & Toint, P. L. (2013). Synthetic population generation without a sample. *Transportation Science*, 47(2), 266–279. <https://doi.org/10.1287/trsc.1120.0408>
- Beckman, R. J., Baggerly, K. A., & McKay, M. D. (1996). Creating synthetic baseline populations. *Transportation Research Part A*, 30(6), 415–429. <https://doi.org/10.1016/0965-8564(96)00004-3>
- Borysov, S. S., Rich, J., & Pereira, F. C. (2019). How to generate micro-agents? A deep generative modeling approach to population synthesis. *Transportation Research Part C*, 106, 73–97. <https://doi.org/10.1016/j.trc.2019.07.006>
- Darsel, V., Côme, E., Rich, J., Camara Pereira, F., & Oukhellou, L. (2026). The fragility of synthetic populations over time: An evaluation of forecasting strategies for agent-based models. arXiv:2611.12344; WCTR 2026, forthcoming in *Transportation Research Procedia*. *Preprint.* <https://arxiv.org/abs/2611.12344>
- Degli Esposti, M. (2026). Scalable maximum entropy population synthesis via persistent contrastive divergence. arXiv:2603.27312. *Preprint.* <https://arxiv.org/abs/2603.27312>
- Deming, W. E., & Stephan, F. F. (1940). On a least squares adjustment of a sampled frequency table when the expected marginal totals are known. *Annals of Mathematical Statistics*, 11(4), 427–444. <https://doi.org/10.1214/aoms/1177731829>
- Dib, A., & Balać, M. (2026). Diary matching and the spatial distribution of synthetic travel demand: Behavioural representation learning within eqasim. arXiv:2611.41212. *Preprint.* <https://arxiv.org/abs/2611.41212>
- Dwork, C., Greenewald, K., & Raghavan, M. (2025). Synthetic census data generation via multidimensional multiset sum. *Journal of Privacy and Confidentiality*, 15(2). <https://doi.org/10.29012/jpc.932>
- Dyer, J., Quera-Bofarull, A., Bishop, N., Farmer, J. D., Calinescu, A., & Wooldridge, M. (2024). Population synthesis as scenario generation for simulation-based planning under uncertainty. *Proceedings of AAMAS 2024*, 490–498. <https://dl.acm.org/doi/10.5555/3635637.3662899>
- Harland, K., Heppenstall, A., Smith, D., & Birkin, M. (2012). Creating realistic synthetic populations at varying spatial scales: A comparative critique of population synthesis techniques. *Journal of Artificial Societies and Social Simulation*, 15(1), 1. <https://doi.org/10.18564/jasss.1909>
- Jones, M., Dawson, R., & Mills, J. (2026). A large language model framework for sample-free population synthesis. *PLOS ONE*, 21(6), e0341704. <https://doi.org/10.1371/journal.pone.0341704> (correction: <https://doi.org/10.1371/journal.pone.0356492>)
- Jutras-Dubé, P., Al-Khasawneh, M. B., Yang, Z., Bas, J., Bastin, F., & Cirillo, C. (2024). Copula-based transferable models for synthetic population generation. *Transportation Research Part C*, 169, 104830. <https://doi.org/10.1016/j.trc.2024.104830>
- Jutras-Dubé, P., Zaman, R., Bastin, F., Cirillo, C., & Zhang, R. (2026). Masked diffusion for travel diaries synthesis. arXiv:2610.17109. *Preprint.* <https://arxiv.org/abs/2610.17109>
- Khachman, M., Morency, C., & Ciari, F. (2021). Impact of the geographic resolution on population synthesis quality. *ISPRS International Journal of Geo-Information*, 10(11), 790. <https://doi.org/10.3390/ijgi10110790>
- Kim, E.-J., & Bansal, P. (2023). A deep generative model for feasible and diverse population synthesis. *Transportation Research Part C*, 148, 104053. <https://doi.org/10.1016/j.trc.2023.104053>
- Kukic, M., & Bierlaire, M. (2025). Adaptive synthetic generation using one-step Gibbs sampler. *Transportation Research Interdisciplinary Perspectives*, 33, 101597. <https://doi.org/10.1016/j.trip.2025.101597>
- Kukic, M., Li, X., & Bierlaire, M. (2024). One-step Gibbs sampling for the generation of synthetic households. *Transportation Research Part C*, 166, 104770. <https://doi.org/10.1016/j.trc.2024.104770>
- Lenormand, M., & Deffuant, G. (2013). Generating a synthetic population of individuals in households: Sample-free vs sample-based methods. *Journal of Artificial Societies and Social Simulation*, 16(4), 12. <https://doi.org/10.18564/jasss.2319>
- Liao, X., Ma, H., Liu, Y., Wei, Y., He, B. Y., Stanford, C., & Ma, J. (2025). Next-generation travel demand modeling with a generative framework for household activity coordination. arXiv:2507.08871. *Preprint.* <https://arxiv.org/abs/2507.08871>
- Lim, S.-Y., Yun, H., Bansal, P., Kim, D.-K., & Kim, E.-J. (2026). A large language model for feasible and diverse population synthesis. *Transportation Research Part C*, 185, 105581. <https://doi.org/10.1016/j.trc.2026.105581>
- Mensah, D. O., Badu-Marfo, G., & Farooq, B. (2025). Robustness analysis of deep learning models for population synthesis. *Transportation Research Procedia*, 82, 3790–3806. <https://doi.org/10.1016/j.trpro.2024.12.016>
- Moreno, A. T., & Moeckel, R. (2018). Population synthesis handling three geographical resolutions. *ISPRS International Journal of Geo-Information*, 7(5), 174. <https://doi.org/10.3390/ijgi7050174>
- Neekhra, B., Kapoor, K., & Gupta, D. (2023). Synthpop++: A hybrid framework for generating a country-scale synthetic population. ICLR 2023 AI4ABM workshop; arXiv:2304.12284. <https://arxiv.org/abs/2304.12284>
- Pachet, F., & Zucker, J.-D. (2026). Maximum entropy relaxation of multi-way cardinality constraints for synthetic population generation. arXiv:2603.22558. *Preprint.* <https://arxiv.org/abs/2603.22558>
- Prédhumeau, M., & Manley, E. (2023). A synthetic population for agent-based modelling in Canada. *Scientific Data*, 10, 148. <https://doi.org/10.1038/s41597-023-02030-4>
- Qin, Z., Ling, Y., Wang, L., Câmara Pereira, F., & Ma, Z. (2026a). SemaPop: Semantic-persona conditioned and controllable population synthesis. arXiv:2602.11569. *Preprint.* <https://arxiv.org/abs/2602.11569>
- Qin, Z., Wang, L., Ling, Y., & Ma, Z. (2026b). A Bayesian framework for evaluating scenario compatibility in generative population synthesis. arXiv:2607.03190; accepted to IEEE ITSC 2026. *Preprint.* <https://arxiv.org/abs/2607.03190>
- Rastogi, T., Jonsson, D., & Karlström, A. (2025). Population synthesis using incomplete microsample. *Transportation Research Procedia*, 86, 80–87. <https://doi.org/10.1016/j.trpro.2025.04.011>
- Rezvany, N., Kukic, M., & Bierlaire, M. (2024). A review of activity-based disaggregate travel demand models. *Findings*. <https://doi.org/10.32866/001c.125431>
- Rineer, J., Kruskamp, N., Kery, C., Jones, K., Hilscher, R., & Bobashev, G. (2025). A national synthetic populations dataset for the United States. *Scientific Data*, 12, 144. <https://doi.org/10.1038/s41597-025-04380-7>
- Sané, A. R., Belaroussi, R., Hankach, P., & Vandanjon, P.-O. (2025). Population synthesis with deep generative model: A joint household-individual approach. *Computational Urban Science*, 5, 34. <https://doi.org/10.1007/s43762-025-00195-9>
- Shone, F., & Hillel, T. (2025). Synthesising activity participations and scheduling with deep generative machine learning. arXiv:2501.10221. *Preprint.* <https://arxiv.org/abs/2501.10221>
- Smith, A., Lovelace, R., & Birkin, M. (2017). Population synthesis with quasirandom integer sampling. *Journal of Artificial Societies and Social Simulation*, 20(4), 14. <https://doi.org/10.18564/jasss.3550>
- Sun, L., & Erath, A. (2015). A Bayesian network approach for population synthesis. *Transportation Research Part C*, 61, 49–62. <https://doi.org/10.1016/j.trc.2015.10.010>
- Wickramasinghe, B. N., Singh, D., & Padgham, L. (2020). Building a large synthetic population from Australian census data. arXiv:2008.11660 (ABMUS 2019 workshop). <https://arxiv.org/abs/2008.11660>
- Wu, Y., Qin, Z., & Ma, Z. (2026). A representativeness-privacy-utility evaluation framework for synthetic trip data generation. *Artificial Intelligence for Transportation*, 7, 100075. <https://doi.org/10.1016/j.ait.2026.100075>
- Yaméogo, B. F., Hankach, P., Vandanjon, P.-O., & Gastineau, P. (2023). Allocating synthetic population to a finer spatial scale: An integer quadratic programming formulation. *Environment and Planning B*, 50(2), 515–540. <https://doi.org/10.1177/23998083221120019>
- Yaméogo, B. F., Vandanjon, P.-O., Gastineau, P., & Hankach, P. (2021). Generating a two-layered synthetic population for French municipalities: Results and evaluation of four synthetic reconstruction methods. *Journal of Artificial Societies and Social Simulation*, 24(2), 5. <https://doi.org/10.18564/jasss.4482>
- Ye, X., Konduri, K., Pendyala, R. M., Sana, B., & Waddell, P. (2009). A methodology to match distributions of both household and person attributes in the generation of synthetic populations. 88th Annual Meeting of the Transportation Research Board. <https://trid.trb.org/View/881554>
