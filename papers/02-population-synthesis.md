# Population Synthesis

[← Paper Index](README.md)

*Generative models (VAEs, GANs, diffusion, transformers) and LLMs for creating synthetic households, persons, and establishments.*

<!-- Group papers under ### subtopic headings. Newest papers first within each subtopic. -->

### LLM-Based Population Synthesis

#### [A large language model for feasible and diverse population synthesis](https://doi.org/10.1016/j.trc.2026.105581) (Lim et al., 2026)
- **Status:** Published
- **Citation:** Lim, S.-Y., Yun, H., Bansal, P., Kim, D.-K., & Kim, E.-J. (2026). A large language model for feasible and diverse population synthesis. *Transportation Research Part C: Emerging Technologies*, *185*, Article 105581.
- **Approach:** The authors fine-tuned a small open-source LLM (distilled GPT-2, about 82M parameters) on person records written as text, such as "Age Group is [30,35), Work Type is Simple labor, ...". A Bayesian network learned from the sample sets the order in which attributes appear (each attribute depends on at most one predecessor), so generation follows plausible dependencies. Records outside the allowed categories are filtered out and resampled. Two settings control the feasibility-diversity trade-off: decoding temperature and the number of fine-tuning epochs.
- **Evidence:** Tested on a merged South Korean household travel survey (over 1 million records, 13 attributes), treated as the "true" population, with a 5% sample used for training:
• Feasibility (share of generated combinations that exist in the population) was 95.3% for LLM-BN, versus 73.6% (VAE) and 81.4% (WGAN) for the deep generative models. Diversity (recall) was 76.0%, against 81.5% and 80.8%.
• A GPT-4o few-shot baseline reached 84.6% feasibility but only 50.2% recall. Fine-tuning the same small LLM with random attribute order gave 90.8% feasibility and 80.3% recall.
• Marginal and bivariate distribution errors (SRMSE) were higher for the LLM models than for the VAE and WGAN.
• Larger GPT-2 variants (355M and 774M) did not improve results.
- **Takeaway for practice:** A way to reduce implausible person records (for example a six-year-old with a driver's license) without hand-written rules, while still producing combinations missing from the survey sample. It runs on a single desktop GPU: the paper reports 2.67 hours to generate 1 million records on an RTX 4090, versus about 9,400 USD in API cost for GPT-4o few-shot to cover Seoul. Caveats: it is slower than VAE/GAN (0.11 to 0.12 hours for 1 million records), distribution fit is looser, and it was tested on one survey with a person-level, categorical attribute set.
- **Tags:** `Method: LLM` `Method: Fine-tuning` `Method: Bayesian network` `Topic: Feasibility`
- **Synthesis notes:** *None yet*

#### [A large language model framework for sample-free population synthesis](https://doi.org/10.1371/journal.pone.0341704) (Jones et al., 2026)
- **Status:** Published
- **Citation:** Jones, M., Dawson, R., & Mills, J. (2026). A large language model framework for sample-free population synthesis. *PLOS ONE*, *21*(6), e0341704.
- **Approach:** The authors used an off-the-shelf LLM (no fine-tuning and no microdata sample) to build households directly from aggregate targets such as age by gender, household size, and household composition. Each prompt holds the schema, the target distributions, and the distributions of the population generated so far, and the LLM returns a batch of ten households. Households that break schema or rule checks (for example, no minors living alone) are returned to the LLM for correction. The process repeats until the target size is reached. Nine LLMs were benchmarked and GPT-4o was chosen.
- **Evidence:** Judged by SRMSE against the aggregate targets (lower is better):
• 109 countries, 500 households each: median SRMSE was 0.003 for gender, 0.026 for household size, 0.062 for household composition, and 0.128 for age. Fit was weakest for countries with atypical populations such as Qatar, the Maldives, and Jordan.
• Newcastle upon Tyne (UK): about 42,500 households. Marginals fit well, but couples were over-generated and "other" households under-generated, and the partner age gap came out bimodal rather than centered near one year.
• Dar es Salaam (Tanzania), with partly conflicting inputs: the LLM settled on an intermediate value for one-person households (12.8%, between the 14.5% and 9.6% targets). 9+ person households were badly under-represented (0.05% versus 3.6%).
• Versus iterative proportional updating (IPU) in one Newcastle area of 883 households: the LLM fit age, gender, and household size better, but IPU fit household composition much better (SRMSE 0.081 versus 0.206).
• Small local models (Llama 3.2 1B and 3B, Phi-3-mini) mostly failed to produce valid output.
- **Takeaway for practice:** An option where no microdata sample exists, since it needs only published aggregate tables and gives household-structured output. It suits data-scarce areas better than areas with good microdata, where IPU-type methods fit household composition better. Caveats: results vary from run to run as it targets marginals (joint structure is only partly recovered).
- **Tags:** `Method: LLM` `Data: Aggregate census data` `Topic: Sample-free synthesis` `Topic: Households`
- **Synthesis notes:** *None yet*
- **Note:** A [correction](https://doi.org/10.1371/journal.pone.0356492) to this article has been published.

### Deep Generative Population Synthesis

#### [Enhancing Diversity and Feasibility: Joint Population Synthesis from Multi-source Data Using Generative Models](https://doi.org/10.48550/arXiv.2602.15270) (Abbasi et al., 2026)
- **Status:** Preprint
- **Citation:** Abbasi, F., Patterson, Z., & Farooq, B. (2026). *Enhancing diversity and feasibility: Joint population synthesis from multi-source data using generative models* [Preprint]. arXiv.
- **Approach:** The authors built a Wasserstein GAN with gradient penalty (WGAN-GP) that learns from two data sources at once: a travel survey and a census. Each source has attributes the other lacks, and the two share a few, such as age, sex, employment status and household characteristics. In the *joint* set-up, one generator outputs a full synthetic person carrying the attributes of both sources. Two critics (discriminators) score it, one on the survey part of the record and one on the census part, and the generator is trained against both. In the *sequential* baseline ("Simple GAN"), the two datasets were fused first, by statistical matching or imputation, and a GAN was then trained on the fused table. To the generator loss the authors added an *inverse gradient penalty* (IGP). It rewards the generator when two different random inputs (noise vectors) produce clearly different people, which discourages mode collapse, where the generator keeps producing a few common profiles. The aim is more rare but valid combinations (sampling zeros). The authors compared three models: the sequential GAN, the joint GAN without IGP and the joint GAN with IGP. Two kinds of measures were used:
  1. *Similarity:* five components, each scaled to 0–1, were averaged into one score. They were a distance score (standardized root mean squared error, SRMSE, and Jensen–Shannon divergence, JSD, on marginal, bivariate and trivariate distributions), correlation error, a propensity score (how well a logistic regression can tell real from synthetic records), category coverage, and machine-learning efficacy (four classifiers trained on synthetic data and tested on real data).
  2. *Diversity and feasibility:* recall (the share of real attribute combinations the model generates, i.e. sampling zeros covered), precision (the share of generated combinations that exist in the real data, i.e. structural zeros avoided) and their F1 score.
- **Evidence:**
  - *Data:* The survey was the 2018 Montreal origin-destination (OD) survey, with 153,399 individuals and person, household and trip attributes. The census was the 2016 Canadian census for the same region, aggregated to census tracts. The authors first turned the tract tables into individual records with a GAN, which the paper describes only briefly. The synthesized population has 14 categorical attributes. They include number of trips, number of vehicles, number of modes, driver's license, home type, tenure, education, income and marital status.
  - *Diversity and feasibility (joint vs sequential):* The joint GAN beat the sequential GAN on recall (40.4% vs 33.5%), precision (80.9% vs 65.8%) and F1 (53.8% vs 44.3%).
  - *Effect of the IGP:* Adding the IGP to the joint GAN raised recall from 40.4% to 50.4% and F1 to 62.2%. Precision barely changed (81.3% vs 80.9%). The abstract calls this a "1%" gain in precision, but the table shows about 0.4 points. The IGP therefore mainly added diversity, without losing feasibility.
  - *Five-metric similarity score:* Joint GAN + IGP scored 0.881, joint GAN 0.869 and sequential GAN 0.846. The abstract's "88.1 vs 84.6" therefore compares joint fusion *plus* the IGP with the sequential baseline. Joint fusion alone gained 0.023. Machine-learning efficacy changed the most, from 0.809 for the sequential GAN to 0.87 for the joint GAN and 0.92 with the IGP. The other components moved by 0.01–0.04, and category coverage was slightly *lower* for the joint GAN without IGP (0.807) than for the sequential GAN (0.818).
  - *Correlation:* The authors report that adding the IGP cut first- and third-order correlation errors by about 22% and 21%.
  - *Note:* Figures are from the preprint.
- **Takeaway for practice:** This method is relevant when a population synthesizer has to combine a household travel survey with census attributes the survey lacks, which is a common situation for activity-based models. In this test, learning both sources in one model gave more feasible and somewhat more diverse people than fusing the data first and then synthesizing. Both this paper and Kim & Bansal (2023) target sampling and structural zeros with a penalty on a WGAN and report precision, recall and F1. The differences are that Kim & Bansal used one survey and distance-based penalties, while this paper fuses two sources and uses a single diversity penalty, the IGP. The two papers' F1 values come from different data and definitions and should not be compared directly. Limitations: About half of the real attribute combinations are still never generated (recall 50%). The census side is itself GAN-disaggregated from tract tables, so the "real" census records are partly synthetic. The paper does not say what fusion method the sequential baseline used. It also does not say which data recall and precision were measured against, or whether a holdout was used. There are no comparisons with IPF or other conventional synthesizers or with Kim & Bansal's penalties, no results over repeated runs, no household structure and no spatial allocation below the region.
- **Tags:** `Method: GAN` `Data: Montreal OD survey` `Data: Census` `Region: Canada (Montreal)` `Topic: Population synthesis` `Topic: Structural zeros` `Topic: Data fusion`
- **Synthesis notes:** *None yet*

#### [A deep generative model for feasible and diverse population synthesis](https://doi.org/10.1016/j.trc.2023.104053) (Kim & Bansal, 2023)
- **Status:** Published + preprint ([arXiv](https://arxiv.org/abs/2208.01403))
- **Citation:** Kim, E.-J., & Bansal, P. (2023). A deep generative model for feasible and diverse population synthesis. *Transportation Research Part C: Emerging Technologies*, *148*, Article 104053.
- **Approach:** The authors added two penalty terms to the training of a Wasserstein GAN and a VAE. Together they control the trade-off between generating plausible people missing from the survey sample ("sampling zeros") and generating impossible ones ("structural zeros"):
1. The authors first show that, for vanilla models, sampling zeros tend to lie closer to the edge of the training sample than structural zeros do. Distance is measured either in the one-hot attribute space or in a learned embedding space.
2. *Boundary distance penalty:* penalizes generated records that are far from their nearest training record, which cuts structural zeros.
3. *Average distance penalty:* rewards records whose average distance from the training data is larger, which pushes the model toward rare combinations it was ignoring (mode collapse) and toward sampling zeros.
4. Models are judged by feasibility (precision: share of generated records whose attribute combination exists in the population) and diversity (recall: share of the population whose combination is generated), plus their F1. Marginal and bivariate SRMSE are reported alongside.
- **Evidence:** Pooled South Korean household travel surveys (2010, 2016, 2021; 1.07 million people, 13 categorical attributes) were treated as the population, with a 5% sample (about 50,000) used for training. Figures are from the preprint:
• The 5% sample contained only 11.7% of the population's 264,005 unique combinations, covering 56.4% of people. That is the ceiling for any reweighting method, which can only copy sample records.
• The boundary distance penalty raised feasibility from 79.7% to 89.0% for the WGAN and from 71.8% to 79.2% for the VAE, at some cost in diversity. The average distance penalty raised diversity by less than 1.5 points.
• Best F1: WGAN 81.2% (74.7% recall, 89.0% precision); VAE 79.5%. For comparison: Bayesian network 76.0% (78.4% recall, 73.7% precision); reweighting 72.1% (56.4% recall, 100% precision).
• The VAE leaned toward diversity and the GAN toward feasibility. Using both penalties together never gave the best model.
• The feasibility penalty made marginal and bivariate SRMSE worse even as it removed impossible records, so SRMSE alone can mislead.
- **Takeaway for practice:** When testing a synthesizer, report how many generated people are impossible (precision) and how much of the real population is covered (recall), not only fit to marginals. Choose a GAN if implausible agents are the bigger worry and a VAE if missing rare groups is. Caveats: the "population" is itself a pooled survey, so some true combinations are absent from it; attributes are person-level and categorical only, with no household structure; and the penalty weights need tuning.
- **Tags:** `Method: VAE` `Method: GAN` `Data: Household travel survey` `Region: South Korea` `Topic: Population synthesis` `Topic: Structural zeros`
- **Synthesis notes:** *None yet*

#### [Composite travel generative adversarial networks for tabular and sequential population synthesis](https://doi.org/10.1109/tits.2022.3168232) (Badu-Marfo et al., 2022)
- **Status:** Published + preprint ([arXiv](https://arxiv.org/abs/2004.06838))
- **Citation:** Badu-Marfo, G., Farooq, B., & Patterson, Z. (2022). Composite travel generative adversarial networks for tabular and sequential population synthesis. *IEEE Transactions on Intelligent Transportation Systems*, *23*(10), 17976–17985.
- **Approach:** The Composite Travel GAN (CTGAN) generates synthetic people together with the sequence of locations they visit in a day, following the coupled-GAN idea of one network per data type:
1. *Tabular GAN:* a multilayer perceptron generator and discriminator for person attributes. Its output layer mixes softmax outputs (categorical) and linear outputs (numeric), so age stays continuous instead of being binned.
2. *Sequence GAN:* a SeqGAN (LSTM generator trained by reinforcement learning, with Monte Carlo rollouts scoring partial sequences) that generates trip chains as sequences of locations. Coordinates are encoded as Google S2 cells, and routes between stops come from shortest paths (OSRM).
3. Each component is trained as its own network, and the model then pairs attribute records with location sequences.
- **Evidence:** 2013 Montreal OD survey (139,354 people), with the tabular part limited to age, sex, employment status, and driver's license. Figures are from the arXiv preprint:
• Full joint distribution of the four attributes (age binned): SRMSE 0.010 for CTGAN versus 0.116 for a VAE baseline (correlation 0.996 versus 0.988). For age, SRMSE was 0.224 versus 0.292.
• The VAE matched some marginals better (for example sex).
• Trip lengths: SRMSE 0.211, correlation 0.99. Most route segments had near-identical usage counts in real and synthetic trips.
• Fit improved steadily as the training sample grew from 5% to 20%, and worsened as age was split into more categories (20 bins being worst).
• Training to generate 100,000 households took 12 hours on a laptop, and more than 5,000 trip chains had to be batched.
- **Takeaway for practice:** An early proof of concept for generating persons together with their daily location sequences, which activity-based and agent-based models need, rather than synthesizing attributes and then simulating travel separately. Caveats: the tabular test uses only four attributes.
- **Tags:** `Method: GAN` `Method: LSTM` `Method: Reinforcement learning` `Data: Montreal OD survey` `Region: Canada` `Topic: Population synthesis` `Topic: Travel sequences`
- **Synthesis notes:** *None yet*

#### [How to generate micro-agents? A deep generative modeling approach to population synthesis](https://doi.org/10.1016/j.trc.2019.07.006) (Borysov et al., 2019)
- **Status:** Published + preprint ([arXiv](https://arxiv.org/abs/1808.06910))
- **Citation:** Borysov, S. S., Rich, J., & Pereira, F. C. (2019). How to generate micro-agents? A deep generative modeling approach to population synthesis. *Transportation Research Part C: Emerging Technologies*, *106*, 73–97.
- **Approach:** The authors trained a variational autoencoder (VAE) to learn the full joint distribution of person attributes, then generated new agents by sampling its compressed latent space:
1. The encoder compresses each person's one-hot categorical and normalized numeric attributes into a small latent space (5 to 25 dimensions). The decoder maps latent points back to attributes, using softmax outputs for categorical variables and linear outputs for numeric ones.
2. Architecture, latent size, and the weight on the KL term were chosen by grid search on a validation set.
3. Benchmarks: a Gibbs sampler using conditional frequency tables (as in Farooq et al., 2013) and Bayesian networks with exact, greedy, and Chow-Liu tree structure learning.
4. Three attribute sets of increasing size: Basic (4 attributes), Socio (21), and Extended (47, adding work and daily travel variables such as main mode, trip counts, and distances).
- **Evidence:** Danish National Travel Survey 2006–2017 (about 146,000 people): 20% (about 29,000) for training and 80% (about 117,000) as the "true population". Fit was measured by SRMSE on marginal, bivariate, and trivariate distributions, and diversity by each agent's distance to the nearest training record:
• *Basic (4 attributes):* the Bayesian networks and the Gibbs sampler fit better than the VAE.
• *Socio (21 attributes):* the VAE performed on par with the Bayesian networks. Learning the exact network structure took almost 24 hours on a 16-core machine, against about 10 minutes for the VAE on one GPU.
• *Extended (47 attributes):* the VAE beat the tree-structured Bayesian network, and exact and greedy structure learning did not finish within 24 hours. On the four Basic variables the VAE had SRMSE 0.96, versus 27.3 for the Gibbs sampler.
• The frequency-table Gibbs sampler only copied training records (nearest-record distance exactly zero). In higher dimensions it got stuck near its starting point. The VAE produced new agents in every setting.
• For people under 20, the VAE reproduced the very different patterns of income, education, occupation, and licensing, apart from rare categories.
- **Takeaway for practice:** A VAE scales to dozens of mixed attributes (including travel behavior) where Bayesian networks become too slow to learn and table-based Gibbs sampling just clones the sample. A simpler method is fine when only a handful of attributes is needed. Caveats from the paper: it only grows a pool of agents, so a separate reweighting step is still needed to match zonal controls; some generated agents may be impossible (for example children with full-time jobs) and need rule-based filtering; and it is person-level, with no household structure.
- **Tags:** `Method: VAE` `Data: Danish National Travel Survey` `Region: Denmark` `Topic: Population synthesis`
- **Synthesis notes:** *None yet*

### Bayesian Network Population Synthesis

#### [A Bayesian network approach for population synthesis](https://doi.org/10.1016/j.trc.2015.10.010) (Sun & Erath, 2015)
- **Status:** Published
- **Citation:** Sun, L., & Erath, A. (2015). A Bayesian network approach for population synthesis. *Transportation Research Part C: Emerging Technologies*, *61*, 49–62.
- **Approach:** The authors learned a Bayesian network from a microdata sample, then drew synthetic people from it. Each attribute depends only on a few "parent" attributes, which keeps the model small enough to estimate from sparse samples:
1. The network structure is learned with tabu search (R package bnlearn), scored by AIC so that extra links are penalized. Age is fixed as a root node.
2. The conditional probability tables are estimated from the sample, and synthetic records are drawn independently from the network. Draws that hit unobserved parent combinations are dropped.
3. *Households:* spouse attributes are added as children of the household-owner attributes in a constrained network. A full procedure for the MATSim Singapore scenario also covers single-person households and households without a clear owner-spouse pair, and adds remaining members ("others") from separate subnetworks.
4. To match zonal totals, the generated pool can be reweighted (for example by generalized raking).
- **Evidence:** Singapore's 2012 Household Interview Travel Survey (HITS; 35,714 people in 9,635 households) was treated as the full population, and random samples of 1% to 100% were drawn from it:
• *Owner synthesis (7 attributes, 32,256 cells):* the Bayesian network had the lowest error at every sample size from 1% to 20%, with error almost constant even at 1% (96 records). Iterative proportional fitting (IPF) was given the true marginals as well and still did worse than simply cloning the sample at small sizes. The frequency-table Gibbs sampler (MCMC) overfit.
• The learned structure was identical at every sampling rate, suggesting a 1% sample was enough to recover it.
• IPF and MCMC overtook the Bayesian network only once the sample reached about 40% of the population, because the AIC-penalized network stops improving with more data.
• The Bayesian network generated more of the population's combinations that were absent from the sample, for samples up to about 70%.
• *Owner plus spouse (12 attributes, 10% sample of 538 households):* the learned structure was identical across ten runs, and joint distributions such as owner income by spouse age were reproduced well.
- **Takeaway for practice:** A transparent, fast option (seconds to learn) when the seed sample is small. The learned graph shows which attributes drive which, and it generates plausible combinations missing from the sample instead of cloning it. A good baseline before trying deep generative models. Caveats: the tests use one city and few attributes; zonal controls still need a separate reweighting step; household members other than owner and spouse are sampled independently, so relationships among children are not kept; and a heavily penalized network cannot use larger samples well.
- **Tags:** `Method: Bayesian network` `Data: Singapore HITS` `Region: Singapore` `Topic: Population synthesis` `Topic: Households`
- **Synthesis notes:** *None yet*
