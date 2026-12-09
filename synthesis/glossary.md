# Glossary

Draft, eight terms so far. These are the words the [population synthesis note](population-synthesis.md) and the [experiments](../resources/my_experiments/README.md) use without stopping to explain. The entries follow the order the steps sit in a synthesizer: the controls first, then reweighting, then the generators that make new households, and last the measures used to judge the result.

The method figures use the same toy case, households described by size and cars, so you can compare what each method does to it. All figures come from [scripts/make_glossary_figs.py](../scripts/make_glossary_figs.py).

## Margin of error and soft controls

ACS tables are estimates from a sample, and every estimate comes with a margin of error (MOE): a range that holds the true value 90% of the time. At block-group level that range is often as wide as the estimate itself. A block group reported as 45 ± 40 one-person households could plausibly have 10 or 80.

![Four block groups with ACS estimates and margin-of-error bands; hard-control results sit on the estimates, soft-control results move toward an independent count where the band is wide](../assets/glossary/glossary-moe.svg)

A balancer normally treats every control as exact, a hard control. The synthetic population then has to reproduce the sampling noise along with the signal, and when noisy controls contradict each other, some zones never converge. A soft control is a target the balancer is allowed to miss, at a cost. Each control gets an importance, and a miss on an important control costs more than moving the weights. Set the importance from the control's uncertainty, and reliable cells still bind while noisy cells give way to the other controls and to the seed.

The usual measure of uncertainty is the coefficient of variation (CV): the standard error, MOE / 1.645, divided by the estimate. Many users treat ACS estimates with a CV above 30–40% as unreliable. A simpler alternative to soft controls is to coarsen: control the noisy variable at tract level, where the CVs are smaller, instead of at block group.

Soft controls are not automatically closer to the truth. They only spread the error differently, so the test needs counts the balancer never saw. That is why [popsyn-02](../resources/my_experiments/popsyn-02-soft-controls.md) scores each variant against the decennial census. The population note covers the argument in [stage 1](population-synthesis.md#stage-1-control-tables).

## Iterative proportional fitting (IPF)

IPF takes a table of counts from a sample and stretches it until its row and column totals match known totals. In population synthesis the sample is the seed (PUMS households), and the known totals are the census control tables.

It works by taking turns. Scale every row so it hits its row target. That throws the columns off, so scale every column to its column target. That throws the rows off a little less. Repeat until both agree. In the figure, 25 seed households become 1,000, and after one round the rows are right and the columns are close.

![Four tables of household size by cars: seed counts, after scaling rows, after scaling columns, and after 30 rounds](../assets/glossary/glossary-ipf.svg)

Look at the dashed cell. Large households with no car aren't in this seed, so the cell starts at 0, and every step multiplies it by something. It ends at 0. That is the whole argument of the population note in one cell: reweighting can only reproduce combinations the seed already has.

Deming & Stephan published the method in 1940, and Beckman et al. (1996) turned it into the PUMS-plus-controls procedure most agencies still use. IPU (iterative proportional updating, Ye et al., 2009) is the variant that fits household and person controls together. When IPF converges, the table it lands on is the one closest to the seed in the relative-entropy sense, which leads to the next entry.

## Entropy and entropy balancing

Entropy is a number for how evenly something is spread. Take 100 trips. If they split evenly across car, bus, bike and walk, the entropy is as high as it can be for four modes: 2 bits. If every trip is by car, it is 0, because there is nothing left to be uncertain about. The formula is H = −Σ p log₂ p over the shares p, but the top row of the figure shows the idea without it.

![Top: four mode-share splits with entropy from 2 bits down to 0. Bottom: ten household weights before balancing and two answers that meet the same control](../assets/glossary/glossary-entropy.svg)

Entropy balancing (Hainmueller, 2012) uses a close relative, relative entropy, which measures how far one set of weights has moved from another. The balancer has to hit the control totals, and many sets of weights do. Among those, it picks the one that has moved least from the starting weights.

The bottom row shows why that matters. The control asks for 450 zero-car households, and both answers deliver it. Answer A raises all three zero-car households a little. Answer B puts most of the increase on one of them. A model run on B would copy that one household 250 times, and whatever is odd about it gets copied too. The effective sample under the bars, which is Kish's measure, counts how many households are really carrying the result. A keeps 9 of 10, and B keeps 8. In a real synthesis the gap is much bigger. The population note cites a benchmark where one method was effectively using about 1.2% of the population ([stage 4](population-synthesis.md#stage-4-balancer)).

PopulationSim's balancer is built on the same kind of objective. So when the note says "measure what the balancer does", this is the number to report.

## Bayesian network

A Bayesian network makes up a household one attribute at a time, each drawn from a small probability table that depends only on the attributes it is linked to. The links are the arrows in the left half of the figure. Cars depends on household size and income, and on nothing else once those two are known.

![Left: five attributes linked by arrows. Right: one household drawn attribute by attribute from conditional probabilities](../assets/glossary/glossary-bayesian-network.svg)

That is why it can fill the dashed cell that IPF can't. To produce a large household with no car, the network never needs to have seen one. It needs a size table and a cars-given-size-and-income table, and each of those can be estimated from households the seed does have. The catch is the same thing seen from the other side: it can also put together combinations that don't exist, such as a two-worker household where everyone is under 16, unless a rule stops it.

Sun & Erath (2015) built populations for Singapore this way and had the lowest error of the methods they tested at every sample size from 1% to 20%. Learning the arrows from data gets slow as attributes are added. Borysov et al. (2019) report almost 24 hours for 21 attributes, and runs on 47 attributes that didn't finish.

## Variational autoencoder (VAE)

A VAE is a neural network in two halves. The encoder turns each household into a point on a small map, usually with only a few dimensions, called the latent space. The decoder turns any point on that map back into a household. Training pushes similar households to land near each other and makes sure the decoder can reconstruct them.

![Seed households pass through an encoder onto a map with clusters for singles, couples and families; a new point between clusters is decoded into a household not in the seed](../assets/glossary/glossary-vae.svg)

To generate, you skip the encoder. Pick a point on the map, run the decoder, and read off a household. Points between clusters decode to households that sit between the types the seed has, and some of those are the missing ones. Some are impossible, which is why the pilot in the population note runs every generated household through feasibility rules before it reaches the balancer.

The "variational" part means the encoder outputs a small cloud rather than an exact point, which keeps the map smooth enough to sample from (Kingma & Welling, 2014). Borysov et al. (2019) brought VAEs to population synthesis and found they kept working at 47 attributes, where Bayesian networks did not finish. In Kim & Bansal's (2023) Korean test the VAE leaned toward diversity, meaning more of the real combinations got generated, at the cost of more impossible ones.

## Generative adversarial network (GAN)

A GAN trains two networks against each other. The generator turns random numbers into fake households. The discriminator is shown a mix of fakes and real seed households and has to say which is which. Every time it catches a fake, that tells the generator what gave the fake away. Over many rounds the fakes get harder to spot. Then you throw the discriminator away and use the generator.

![A generator and a discriminator in a feedback loop, next to histograms of household size early in training, after training, and under mode collapse](../assets/glossary/glossary-gan.svg)

The right panel shows the failure to watch for, mode collapse. The generator finds that a few common household types always get past the discriminator and stops producing anything else. The marginals can still look acceptable while the rare households, which are what you wanted a generator for, are gone. That is why the experiments measure recall and not only fit to totals.

Goodfellow et al. introduced GANs in 2014. Much recent population work uses the Wasserstein variant (WGAN), which trains more steadily. In Kim & Bansal (2023), a WGAN with their feasibility penalty had the best balance of the methods tested: 89.0% of generated people were feasible, and the people whose combinations it reproduced made up 74.7% of the real data.

One naming trap: "CTGAN" means two different things in this literature. In general machine learning, and in the popsyn-03 experiment, it is the conditional tabular GAN of Xu et al. (2019). In the [papers index](../papers/02-population-synthesis.md) it is also the Composite Travel GAN of Badu-Marfo et al. (2022), which generates people together with their daily location sequences.

## Standardized root mean square error (SRMSE)

SRMSE is the score most population synthesis work uses to say how far a synthetic table is from a reference table. Turn both tables into cell shares, take the gap in every cell, square the gaps, average them, and take the root. Then divide by the average cell share, 1/n for n cells, so tables of different sizes land on a similar scale. 0 is a perfect match.

![Three tables of household size by cars: a made-up real population, the IPF result, and their difference; SRMSE is 0.00 on the controls and 0.13 on the joint table](../assets/glossary/glossary-srmse.svg)

The figure scores the IPF result from the first entry. On the two controls, household size and cars, SRMSE is exactly 0, because IPF forces those totals. On the size × cars table, which nothing controlled, it is 0.13. The empty seed cell is part of the gap: there should be 20 large households with no car, and there are none.

That is the main thing to know about SRMSE: on a controlled table, a low score only shows that the balancer converged. The informative scores are on tables the balancer never saw: bivariate (two-way) and trivariate (three-way) cross-tabulations of uncontrolled attributes, compared with the weighted PUMS or a holdout. [popsyn-01](../resources/my_experiments/popsyn-01-clone-rate-audit.md) reports both kinds side by side for that reason.

Two cautions. Tables with many small cells score worse even when the population is no worse, so compare SRMSE only between tables of the same shape. And it weighs every cell equally, so a large miss on a rare household type counts no more than a small miss on a common one.

## Noise floor

An activity-based model is a simulation. Each person's choices (how many tours, where, by which mode) are drawn at random from the model's probabilities. Change only the random seed and the outputs move a little even though nothing about the inputs changed. The noise floor is the size of that movement, measured by running the same population several times with different seeds.

![Two number lines of ABM outputs: tours per person, where a changed population falls inside the spread of repeated runs, and transit share, where it falls well outside](../assets/glossary/glossary-noise-floor.svg)

A difference between two populations, or between any two scenarios, means something only if it is clearly larger than the noise floor. A common way to say it is in units of the seed-to-seed standard deviation, as in the figure: 0.4 is noise, and 7 is an effect. [popsyn-04](../resources/my_experiments/popsyn-04-downstream-swap-test.md) uses this to judge whether a synthesizer change moves auto ownership, tour rates or mode shares.

The floor is not one number for the whole model. It is wider for small districts, rare modes and rare person types than for regional totals. It also widens when the ABM runs on a sample of households to save time. Three runs give only a rough estimate of the spread, so treat differences of 2–3 standard deviations as suggestive, not settled.

## Short definitions

Terms that the entries above use in passing.

**Data and geography**

- PUMS (Public Use Microdata Sample): the ACS household and person records, with identifying detail removed. The usual seed.
- PUMA (Public Use Microdata Area): the smallest area PUMS records are tagged with, at least 100,000 people. The seed is shared by every zone in a PUMA.
- Block group and tract: census geographies, roughly 600–3,000 people and 1,200–8,000 people. Most controls are block-group or tract tables.
- Decennial census: the full count every ten years. It has no sampling error, though the 2020 figures include deliberate privacy noise. Useful as an independent check on ACS-based populations.
- Coefficient of variation (CV): an estimate's standard error divided by the estimate. Larger means less reliable.

**Building the population**

- Seed: the sample of real household records (usually PUMS) that a synthesizer starts from.
- Controls: the known totals, usually census tables by zone, that the synthetic population must match.
- Hard control: a control the balancer must match exactly.
- Importance: the weight a balancer gives to matching one control, relative to moving the household weights and to the other controls.
- IPU (iterative proportional updating): the IPF variant that fits household and person controls at the same time.
- Integerization: turning fractional weights into whole households, since a zone can't hold 3.4 copies of a household.
- Cloning: many synthetic households copied from the same seed record. Low effective sample size is the measure of it.
- Feasibility rules: checks that drop impossible generated households, such as a child living alone.
- Sampling zero: a combination that exists in the population but happens to be missing from the seed. The dashed cell in the IPF figure.
- Structural zero: a combination that can't exist, such as a five-year-old with a driver's license. A generator should never produce one.
- Latent space: the small map a VAE encodes households onto.
- Mode collapse: a generator producing only the common types.
- TVAE and CTGAN: VAE and GAN versions built for tables with mixed numeric and categorical columns (Xu et al., 2019). They are the two deep generators in the `sdv` library.

**Judging the result**

- Marginal, bivariate, trivariate: a table of one attribute, of two attributes crossed, or of three attributes crossed.
- Uncontrolled table: a table the balancer did not have as a target. The honest test of fit.
- Holdout: real records kept out of the seed, so that recall can be measured on combinations the seed never had.
- Feasibility (precision): the share of generated households whose combination exists in reality.
- Diversity (recall): the share of real combinations that the generator produces at least once.
- Effective sample size (Kish): (Σw)² / Σw². How many equally weighted households the weights are worth.
- ABM (activity-based model): a travel model that simulates each person's full day of activities and trips. ActivitySim is the open-source platform many US agencies use.
