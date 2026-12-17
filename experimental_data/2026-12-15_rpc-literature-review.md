# RPC Literature Review

| **I am working on models on resistive plate chambers of the equation of the avalanche evolution of the alpha parameter, basically the Townsend equation. Basically I'm working in models who have an alpha dependence on N, which is the number of electrons, also of the saturation number of electrons, N sub S, and also maybe a B parameter, which corresponds to the Fonte model in the literature. Okay? And basically what I want to do is to validate, up to the point, if these models work or not work or whatever. So what I want you to do is to do a complete review of the literature regarding this topic. This is first. Second, I need you to collect in the literature data of the charge spectra or mean charge according to the voltage, basically according, well, the voltage, or versus the field, basically to see how these alpha parameters work, if they fit, and whatever, and if they predict, basically. And also, yeah, basically I would like to have some info, let's say, to compare with the model. That would be it. So the first task would be to review what is the state of the literature regarding this topic, and the second would be to find for data and for literature which did these measurements. And also I want to include in this second group one paper by Luis López in which he tested one monogap RPC, I think it was, and he derived some quantities out of it and made some analysis out of it. I think this is the paper. So please go very deep in this.** |
| :--- |

# Literature review and experimental validation of space-charge-limited avalanche models in RPCs

## 1. Scope and principal findings

The central objective of this investigation is to determine whether the evolution of an electron avalanche in a Resistive Plate Chamber (RPC) can be accurately represented by a reduced-order differential equation of the form

\[
\boxed{
\frac{\mathrm dN}{\mathrm dx}
=
\alpha_{\mathrm{eff}}(E,N;N_s,b)\,N
}
\]

where:

- \(N\) is the instantaneous electron population of the avalanche.
- \(E\) is the externally established gas electric field.
- \(N_s\) is a characteristic electron population associated with space-charge suppression.
- \(b\) is a parameter controlling the nonlinear suppression law.
- \(\alpha_{\mathrm{eff}}\) is the effective avalanche multiplication coefficient.

The literature establishes that this approach has a substantial theoretical and experimental precedent. In particular, three families of models have been investigated: phenomenological saturation models, analytical charge-dependent Townsend models, and numerical models that calculate the space-charge field self-consistently.

The principal findings of the literature investigation are:

| Finding | Implication for your research |
|---|---|
| Space-charge suppression is firmly established experimentally. | The ordinary exponential Townsend equation is insufficient over the normal RPC operating range. |
| Fonte proposed an analytical charge-dependent Townsend coefficient as early as 1999–2000. | There is a direct historical precedent for your model. |
| Aielli and collaborators developed a logistic avalanche model. | This provides a natural competing nonlinear formulation. |
| Lippmann and Riegler developed self-consistent space-charge simulations. | Their results constitute an important numerical reference against which reduced-order models can be tested. |
| Measurements exist for monogap RPCs with gaps ranging from approximately 0.1 to 2 mm. | Validation across substantially different detector geometries is possible. |
| Experimental measurements sometimes distinguish prompt electronic charge and total induced charge. | These are particularly valuable for discriminating between avalanche evolution laws. |
| Different avalanche models may reproduce similar mean charges and charge distributions. | Agreement with one observable alone is insufficient to establish the physical validity of a model. |

The foundational literature explicitly discusses hard saturation, logistic evolution, and charge-dependent multiplication coefficients as alternative approaches to RPC avalanche modelling. ([ScienceDirect](https://www.sciencedirect.com/science/article/pii/S0168900203026421), [ResearchGate](https://www.researchgate.net/publication/222839850_High-resolution_timing_of_MIPs_with_RPCs_-_a_model), [Academia](https://www.academia.edu/98886662/Saturated_logistic_avalanche_model), [ResearchGate](https://www.researchgate.net/publication/323482558_Review_of_Simulation_and_Modeling))

**The most promising scientific contribution would therefore be a systematic comparison of reduced-order avalanche models against independent experimental datasets, investigating not only their fitting accuracy but also the transferability and physical interpretation of their parameters.**

---

# PART I. THEORETICAL AND HISTORICAL LITERATURE REVIEW

## 2. Mathematical formulation of the problem

### 2.1. Classical Townsend avalanche evolution

In the absence of space-charge effects, the mean electron population follows

\[
\frac{\mathrm dN}{\mathrm dx}
=
\left[\alpha_0(E)-\eta_0(E)\right]N,
\]

where \(\alpha_0\) is the first Townsend ionization coefficient and \(\eta_0\) is the electron attachment coefficient.

Defining

\[
a_0(E)=\alpha_0(E)-\eta_0(E),
\]

the solution for a homogeneous electric field is

\[
\boxed{N(x)=N_0e^{a_0x}.}
\]

Equivalently, assuming constant electron drift velocity,

\[
\frac{\mathrm dN}{\mathrm dt}
=
a_0v_dN.
\]

The growth coefficient is consequently

\[
S=a_0v_d.
\]

This description is appropriate during the initial avalanche development, before the charge carriers significantly perturb the electric field.

The problem in RPCs is that the large multiplication coefficients required to explain their high detection efficiency would, without space-charge suppression, produce charges many orders of magnitude larger than those experimentally observed. This discrepancy was central to the investigations conducted by Lippmann and Riegler in the early 2000s. ([repository.cern](https://repository.cern/records/7e0p4-dy664), [hades.gsi.de](https://hades.gsi.de/sites/default/files/web/media/documents/thesis/PhD/DiegoGonzalez_PhD_Diego_GonzalezDiaz_2007-Feb.pdf#page=157), [GSI](https://web-docs.gsi.de/~lippmann/files/paper/NIMA-2003-508-19.pdf#page=1))

### 2.2. Space-charge-dependent avalanche evolution

A self-consistent physical description would instead use

\[
\mathbf E_{\mathrm{local}}
=
\mathbf E_0+\mathbf E_{\mathrm{sc}},
\]

where

\[
\nabla\cdot\left(\epsilon\mathbf E_{\mathrm{sc}}\right)
=
\rho_{\mathrm{sc}}.
\]

The local charge density is approximately

\[
\rho_{\mathrm{sc}}
=
e(n_+-n_--n_e),
\]

including positive ions, negative ions and electrons.

The avalanche growth then depends on

\[
\alpha_0(E_{\mathrm{local}})
-
\eta_0(E_{\mathrm{local}}).
\]

A reduced-order model replaces this spatially distributed problem with an effective constitutive law:

\[
\boxed{
a(E,N)=a_0(E)
f\left(\frac{N}{N_s};b\right).
}
\]

This is a form of **model-order reduction**: the spatial distribution of electrons and ions, diffusion, electrostatic boundary effects and avalanche history are condensed into a small number of phenomenological parameters.

The fundamental research question is whether such a reduction preserves sufficient physical information to predict the experimentally measured RPC response.

## 3. Principal analytical models to investigate

### 3.1. Exponential model without saturation

\[
a(N)=a_0.
\]

\[
N(x)=N_0e^{a_0x}.
\]

This should be retained as a reference model and as a numerical regression test, even though it is generally unsuitable for developed RPC avalanches.

### 3.2. Hard saturation model

A commonly used approximation is

\[
a(N)=
\begin{cases}
a_0,&N<N_s,\\
0,&N\geq N_s.
\end{cases}
\]

The corresponding deterministic solution is

\[
\boxed{
N(x)=\min\left(N_0e^{a_0x},N_s\right).
}
\]

The avalanche reaches saturation at

\[
x_s=\frac{1}{a_0}
\ln\left(\frac{N_s}{N_0}\right).
\]

This model was used in early numerical RPC studies as an approximate treatment of space-charge effects. ([ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S0168900204013932))

Its principal limitations are the abrupt transition into saturation and the assumption that all sufficiently developed avalanches converge to the same electron population, independently of their preceding evolution.

### 3.3. Logistic avalanche model

The logistic formulation is

\[
a(N)=a_0\left(1-\frac{N}{N_s}\right).
\]

Therefore,

\[
\frac{\mathrm dN}{\mathrm dx}
=
a_0N\left(1-\frac{N}{N_s}\right).
\]

The analytical solution is

\[
\boxed{
N(x)=
\frac{N_s}
{1+\left(\frac{N_s}{N_0}-1\right)e^{-a_0x}}.
}
\]

Unlike the hard saturation model, the logistic equation describes a continuous transition from exponential amplification to an asymptotically constant electron population.

This is directly related to the work of G. Aielli and collaborators, published under the title *Saturated logistic avalanche model* in 2003. The paper also investigates experimental charge ratios as a means of assessing the adequacy of the logistic description. ([Academia](https://www.academia.edu/98886662/Saturated_logistic_avalanche_model), [Tor Vergata Art](https://art.torvergata.it/browse?authority=isicrui04594&etal=-1&offset=2036&order=ASC&rpp=20&sort_by=1&starts_with=U&type=subjectIsicrui))

### 3.4. Original Fonte model

A particularly important result of this literature search is the identification of Fonte's original analytical expression in his CERN seminar of 27 September 1999:

\[
\boxed{
a(N)=a_0\frac{N_s}{N_s+N}.
}
\]

Equivalently,

\[
a(N)=\frac{a_0}{1+N/N_s}.
\]

The corresponding differential equation is

\[
\frac{\mathrm dN}{\mathrm dx}
=
\frac{a_0N}{1+N/N_s}.
\]

Fonte explicitly presented this as a phenomenological choice motivated by physical plausibility and mathematical convenience, rather than as a rigorous derivation from the space-charge field. The model was subsequently discussed in his publication *High-resolution timing of MIPs with RPCs: a model*, NIM A 456 (2000), 6–10. ([indico.cern.ch](https://indico.cern.ch/event/412699/attachments/842112/1171253/270999.pdf), [ResearchGate](https://www.researchgate.net/publication/222839850_High-resolution_timing_of_MIPs_with_RPCs_-_a_model))

Integrating the differential equation gives

\[
\ln\left(\frac{N}{N_0}\right)
+
\frac{N-N_0}{N_s}
=
a_0x.
\]

The exact solution can be expressed using the Lambert \(W\) function:

\[
\boxed{
N(x)=N_sW_0\left[
\frac{N_0}{N_s}
\exp\left(
\frac{N_0}{N_s}+a_0x
\right)
\right].
}
\]

An extremely important distinction arises here:

**In the original Fonte model, \(N_s\) is not a maximum avalanche population.**

Instead,

\[
a(N_s)=\frac{a_0}{2}.
\]

It represents the electron population at which the effective multiplication coefficient is reduced by 50%.

For large \(N\),

\[
\frac{\mathrm dN}{\mathrm dx}
\longrightarrow a_0N_s,
\]

and therefore the avalanche continues to grow approximately linearly with propagation distance.

By contrast, the logistic and hard saturation models impose a true upper population limit.

This distinction has major consequences when fitting experimental data and interpreting the resulting parameters.

### 3.5. Generalized Fonte-type model with exponent \(b\)

A natural generalization of the original Fonte equation is

\[
\boxed{
a(N)=
\frac{a_0}{1+(N/N_s)^b},
\qquad b>0.
}
\]

I distinguish this generalized formulation from the historically verified original model, which corresponds to \(b=1\). I would not attribute the free exponent \(b\) to Fonte's original publication without identifying a source that explicitly introduces it.

Integrating gives

\[
\ln\left(\frac{N}{N_0}\right)
+
\frac{1}{b}
\left[
\left(\frac{N}{N_s}\right)^b
-
\left(\frac{N_0}{N_s}\right)^b
\right]
=
a_0x.
\]

The exact solution is

\[
\boxed{
N(x)=
N_s
\left[
W_0\left(
\left(\frac{N_0}{N_s}\right)^b
\exp\left[
\left(\frac{N_0}{N_s}\right)^b+ba_0x
\right]
\right)
\right]^{1/b}.
}
\]

This analytical result is useful both for fitting and for verifying numerical implementations.

In the strongly space-charge-dominated regime,

\[
N^b(x)\sim ba_0N_s^b x,
\]

so that

\[
\boxed{N(x)\propto x^{1/b}.}
\]

Consequently:

| Value of \(b\) | Asymptotic population evolution |
|---:|---|
| \(0<b<1\) | Superlinear growth |
| \(b=1\) | Linear growth, original Fonte model |
| \(b=2\) | Square-root growth |
| \(b=3\) | Cube-root growth |
| \(b\rightarrow\infty\) | Approaches hard saturation for finite propagation distances |

For every finite positive \(b\), the model has no finite upper population limit in the mathematical limit \(x\rightarrow\infty\).

### 3.6. Generalized logistic model

Another competing two-parameter formulation is

\[
a(N)=a_0
\left[1-\left(\frac{N}{N_s}\right)^b\right].
\]

For \(0<N_0<N_s\), its solution is

\[
\boxed{
N(x)=
N_s\left[
1+
\left(
\left(\frac{N_s}{N_0}\right)^b-1
\right)e^{-ba_0x}
\right]^{-1/b}.
}
\]

This model retains a true saturation population while allowing the transition into saturation to vary.

It would be scientifically useful to compare the generalized logistic and generalized Fonte-type models, rather than assuming that a more flexible version of only one of them is sufficient.

## 4. Summary of the competing mathematical models

| Model | \(a(N)/a_0\) | True population limit? | Free saturation parameters |
|---|---|---|---:|
| Townsend exponential | \(1\) | No | 0 |
| Hard saturation | \(\mathbf 1_{N<N_s}\) | Yes | 1 |
| Logistic | \(1-N/N_s\) | Yes | 1 |
| Fonte | \(1/(1+N/N_s)\) | No | 1 |
| Generalized Fonte | \(1/[1+(N/N_s)^b]\) | No | 2 |
| Generalized logistic | \(1-(N/N_s)^b\) | Yes | 2 |
| Self-consistent electrostatic model | Determined from local field | Not imposed | No explicit \(N_s\) required |

A direct comparison of fitted \(N_s\) values across these models would be misleading because the parameter does not have the same physical definition in each formulation.

A more consistent comparative quantity would be

\[
N_{50}:
\qquad
a(N_{50})=\frac{a_0}{2}.
\]

For example,

\[
N_{50}=
\begin{cases}
N_s,&\text{Fonte-type models},\\[2mm]
N_s/2,&\text{ordinary logistic},\\[2mm]
N_s\,2^{-1/b},&\text{generalized logistic}.
\end{cases}
\]

I recommend reporting \(N_{50}\), together with the original model parameters, when comparing different analytical formulations.

## 5. Fundamental publications on avalanche modelling

The following publications constitute the core theoretical bibliography. They are ordered approximately chronologically to illustrate the evolution of the scientific understanding of RPC avalanche development.

| Year | Authors | Publication | Relevance |
|---|---|---|---|
| 1991 | Fonte, Peskov, Sauli | [Feedback and breakdown in parallel-plate chambers](https://doi.org/10.1016/0168-9002(91)90522-R) | Physical origins of space-charge distortion and breakdown |
| 1999 | Abbrescia et al. | [The simulation of resistive plate chambers in avalanche mode: charge spectra and efficiency](https://www.sciencedirect.com/science/article/pii/S0168900299003745) | Early Monte Carlo modelling of avalanche statistics |
| 1999 | Fonte | [Recent developments in very high time resolution RPCs](https://indico.cern.ch/event/412699/attachments/842112/1171253/270999.pdf) | Explicit analytical charge-dependent multiplication model |
| 2000 | Fonte | [High-resolution timing of MIPs with RPCs: a model](https://www.researchgate.net/publication/222839850_High-resolution_timing_of_MIPs_with_RPCs_-_a_model) | Original analytical Fonte model |
| 2002 | Fonte, Peskov | [High-resolution TOF with RPCs](https://doi.org/10.1016/S0168-9002(01)01914-3) | Experimental investigation of space-charge effects in thin monogap RPCs |
| 2003 | Aielli et al. | [Saturated logistic avalanche model](https://www.academia.edu/98886662/Saturated_logistic_avalanche_model) | Logistic modelling and experimental charge ratios |
| 2003 | Riegler, Lippmann, Veenhof | [Detector physics and simulation of resistive plate chambers](https://www.sciencedirect.com/science/article/pii/S0168900203003371) | Fundamental detector simulation, primary ionization and signal induction |
| 2003 | Lippmann | [Detector Physics of Resistive Plate Chambers](https://repository.cern/records/7e0p4-dy664) | Doctoral thesis providing an extensive physical and numerical treatment |
| 2003 | Lippmann, Riegler | [Simulation of Space Charge Effects in Resistive Plate Chambers](https://web-docs.gsi.de/~lippmann/files/paper/TNS-00029-2002.pdf) | Dynamical space-charge simulation and measured charge comparisons |
| 2003 | Lippmann, Riegler, Schnizer | [Space charge effects and induced signals in resistive plate chambers](https://doi.org/10.1016/S0168-9002(03)01270-1) | Electrostatic Green functions and avalanche charge spectra |
| 2004 | Lippmann, Riegler | [Space charge effects in Resistive Plate Chambers](https://doi.org/10.1016/j.nima.2003.08.174) | Extensive 1.5D and 2D numerical space-charge models |
| 2004 | Riegler, Lippmann | [The physics of Resistive Plate Chambers](https://doi.org/10.1016/j.nima.2003.10.031) | Synthesis of the established detector physics |
| 2006 | Fonte et al. | [On the deterministic and stochastic solutions of Space Charge models and their impact on high resolution timing](https://www.sciencedirect.com/science/article/pii/S0920563206004361) | Stochastic extensions of nonlinear avalanche models |
| 2009 | Riegler | [Time response functions and avalanche fluctuations in resistive plate chambers](https://doi.org/10.1016/j.nima.2008.12.207) | Analytical avalanche fluctuation models |
| 2012 | Fonte | [Review of RPC simulation and modelling](https://doi.org/10.22323/1.159.0033) | Comprehensive review of analytical and numerical RPC modelling |
| 2013 | Fonte | [Analytical calculation of the charge spectrum generated by ionizing particles in Resistive Plate Chambers at low gas gain](https://doi.org/10.1088/1748-0221/8/04/P04017) | Analytical charge distribution in the Townsend regime |
| 2023 | Various authors | [Parallelization of Garfield++ and neBEM to simulate space-charge effects in RPCs](https://arxiv.org/abs/2211.06361) | Modern three-dimensional numerical modelling |
| 2026 | Various authors | [A standalone simulation program for resistive cylindrical chamber (RCC)](https://doi.org/10.1140/epjc/s10052-026-15576-5) | Recent stepwise avalanche modelling, including planar RPC benchmarks |

### 5.1. The five publications I would study first

In terms of direct scientific relevance to your investigation, I would prioritize the following.

#### A. Fonte (2012): Review of RPC simulation and modelling

**[Complete 68-page review](https://inspirehep.net/files/d1ef39a60e24846f3489d2e4f907ea3a)**

This is probably the best starting document for the theoretical part of your research.

Its organization is particularly appropriate:

| Section | Topic | Starting page |
|---|---|---:|
| 4.1 | Average avalanche growth | 11 |
| 4.2 | Small avalanches | 14 |
| 4.2.2 | Drift and diffusion | 21 |
| 4.2.3 | Space-charge field | 27 |
| 4.3 | Space-charge effects | 29 |
| 4.3.1 | Numerical calculations | 30 |
| 4.3.2 | Analytical models | 32 |
| 4.4.2 | Fluctuations of large avalanches | 35 |
| 5.1 | Primary ionization | 37 |
| 5.3 | Charge distributions | 41 |
| 6 | Signal induction | 43 |

Section 4.3.2 explicitly considers the replacement of the ordinary multiplication coefficient by a charge-dependent function. ([InspireHEP](https://inspirehep.net/files/d1ef39a60e24846f3489d2e4f907ea3a#page=32), [InspireHEP](https://inspirehep.net/files/d1ef39a60e24846f3489d2e4f907ea3a#page=68))

#### B. Fonte (2000): High-resolution timing of MIPs with RPCs: a model

NIM A **456**, 6–10.

This is the historical reference for the original rational suppression law.

Its importance is not simply that it introduces a functional form for \(\alpha(N)\). It also establishes the connection between avalanche growth, induced charge, primary ionization, timing and detector efficiency.

The companion 1999 CERN presentation contains the explicit analytical solutions, experimental comparisons and an unusually useful discussion of the model's limitations. ([ResearchGate](https://www.researchgate.net/publication/222839850_High-resolution_timing_of_MIPs_with_RPCs_-_a_model), [indico.cern.ch](https://indico.cern.ch/event/412699/attachments/842112/1171253/270999.pdf))

#### C. Aielli et al. (2003): Saturated logistic avalanche model

NIM A **508**, 6–13.

This paper provides a competing physical interpretation based on logistic growth. Of particular interest is its use of prompt and total charge measurements to investigate whether the avalanche retains its exponential character or enters a saturated regime.

This is directly relevant to the hypothesis that different functional forms of \(a(N)\) can be experimentally distinguished using multiple observables. ([Academia](https://www.academia.edu/98886662/Saturated_logistic_avalanche_model))

#### D. Lippmann and Riegler (2004): Space charge effects in Resistive Plate Chambers

NIM A **517**, 54–76.

This is the principal reference for a more detailed numerical comparison.

The model incorporates primary ionization, stochastic multiplication, diffusion, electrostatic calculations and field-dependent electron transport. Instead of prescribing a saturation population, it calculates the evolving field distortion and updates the multiplication coefficients accordingly.

I would use this work as a numerical reference model, not as a substitute for experimental validation. ([ScienceDirect](https://www.sciencedirect.com/science/article/pii/S0168900203026421))

#### E. Lippmann (2003): Detector Physics of Resistive Plate Chambers

**[Doctoral thesis, CERN repository](https://repository.cern/records/7e0p4-dy664)**

The thesis is especially useful because it discusses physical approximations and simulation details that are necessarily abbreviated in the associated journal articles.

It also provides an important historical account of the discrepancies between unsaturated avalanche predictions and measured RPC performance. ([repository.cern](https://repository.cern/records/7e0p4-dy664))

## 6. Important scientific limitations of the reduced-order models

### 6.1. Is \(N\) sufficient to characterize space-charge suppression?

In general, no.

Two avalanches containing the same number of electrons can produce different space-charge fields if their spatial distributions differ.

For an illustrative charge-cloud approximation,

\[
E_{\mathrm{sc}}
\sim
\frac{Ne}{4\pi\epsilon_0r_{\mathrm{av}}^2},
\]

where \(r_{\mathrm{av}}\) represents a characteristic avalanche radius. The geometrical prefactor is not universal.

Under a simple transverse diffusion approximation,

\[
\sigma_T^2(x)
\simeq
\sigma_{T,0}^2+
\frac{2D_Tx}{v_d}.
\]

A characteristic population for space-charge suppression may therefore scale approximately as

\[
N_s
\sim
\frac{\epsilon_0E_0\sigma_T^2}{e},
\]

up to a geometry-dependent factor.

This is a dimensional and physical scaling argument, not an experimentally established universal formula.

It suggests that a more physical reduced-order model might require

\[
\boxed{N_s=N_s(E,x,D_T,v_d,\text{geometry}).}
\]

This could explain why a constant \(N_s\) fits one detector but fails when transferred to another detector with a different gap thickness or gas composition.

### 6.2. Interaction between multiple avalanches

A charged particle generally creates several primary ionization clusters along its trajectory.

If the individual avalanches are spatially separated, a model of the form

\[
\frac{\mathrm dN_i}{\mathrm dx}
=
a(N_i)N_i
\]

may be appropriate.

If the avalanches overlap, the local space-charge field depends on the combined spatial distribution, and the independent-avalanche approximation can fail.

This is particularly relevant when comparing:

- Minimum-ionizing particles.
- Highly ionizing particles.
- X-rays and gamma rays.
- Laser-induced single-electron avalanches.
- Different particle incidence angles.

An interesting experimental reference in this respect is *Performances of 4-gap timing RPCs for relativistic ions in the range \(Z=1–6\)*, which explicitly discusses Fonte's analytical model and the influence of initial ionization and avalanche position. ([ResearchGate](https://www.researchgate.net/publication/239441863_Performances_of_4-gap_timing_RPCs_for_relativistic_ions_in_the_rangeZ_1-6))

### 6.3. Deterministic models do not predict avalanche fluctuations by themselves

A deterministic solution \(N(x;N_0)\) specifies a population trajectory, but it does not independently establish a probability distribution for the avalanche size.

In the nonlinear regime,

\[
\mathbb E[a(N)N]
\neq
a(\mathbb E[N])\mathbb E[N].
\]

Consequently, a deterministic solution for the mean population is not generally equivalent to the mean of a stochastic avalanche process.

This is a reason to consider the 2006 publication on deterministic and stochastic space-charge models, as well as Riegler's 2009 analysis of avalanche fluctuations. ([ScienceDirect](https://www.sciencedirect.com/science/article/pii/S0920563206004361), [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S0168900208019190))

### 6.4. Ionization and attachment must not be conflated

A reduced-order expression for

\[
a=\alpha-\eta
\]

may accurately represent the evolution of the free-electron population but fail to predict the production of positive and negative ions.

If the ionic charge is required, the model should distinguish

\[
\frac{\mathrm dN_e}{\mathrm dx}
=
(\alpha-\eta)N_e,
\]

\[
\frac{\mathrm dN_+}{\mathrm dx}
=
\alpha N_e,
\]

\[
\frac{\mathrm dN_-}{\mathrm dx}
=
\eta N_e.
\]

For models including significant electron attachment, \(N_e\), \(N_+\) and \(N_-\) cannot be inferred from the final electron population alone.

This is particularly important for gas mixtures containing substantial concentrations of SF\(_6\).

---

# PART II. EXPERIMENTAL DATA FOR MODEL VALIDATION

## 7. Identification of the Luís Lopes publication

I have identified a particularly promising publication that is likely to be the paper you remember.

### Systematic study of gas mixtures for timing RPCs

**Authors:** L. Lopes, P. Fonte and A. Mangiarotti.

**Journal:** Nuclear Instruments and Methods in Physics Research A.

**Volume:** 661, Supplement 1, S194–S197.

**Year:** 2012.

**DOI:** [10.1016/j.nima.2010.08.073](https://doi.org/10.1016/j.nima.2010.08.073)

**Additional sources:** [ResearchGate publication](https://www.researchgate.net/publication/229375880_Systematic_study_of_gas_mixtures_for_timing_RPCs) and [original RPC2010 conference programme](https://indico.gsi.de/event/662/timetable/?view=standard).

The study systematically investigates gas-mixture dependence using cosmic rays, including measurements of:

- Charge spectra.
- Detection efficiency.
- Time resolution.
- Background counting rate.
- Streamer behaviour.

The publication is confirmed in Lopes's official scientific publication record. ([cienciavitae.pt](https://www.cienciavitae.pt/pt/A111-2E9C-ACDD), [ResearchGate](https://www.researchgate.net/publication/229375880_Systematic_study_of_gas_mixtures_for_timing_RPCs), [GSI Indico (Indico)](https://indico.gsi.de/event/662/timetable/?view=standard))

**Relevance: very high.**

I could verify the bibliographic information and experimental scope, but I could not retrieve the complete article to independently establish the gas-gap thickness, figure numbers or absolute charge calibration. Therefore, I cannot yet conclusively identify it as the specific monogap study you remember.

There are three other publications by Lopes that should be examined in parallel:

| Publication | Detector and relevance |
|---|---|
| [Accurate timing of gamma rays with high-rate Resistive Plate Chambers](https://doi.org/10.1016/j.nima.2006.10.245), 2007 | Confirmed 0.3 mm monogap RPC, stainless-steel cathode and ceramic anode |
| [Development of high-rate timing RPCs](https://doi.org/10.1016/j.nima.2004.07.003), 2004 | Single-gap timing RPCs operating in the strong space-charge regime |
| [Study of standalone RPC detectors for cosmic ray experiments in outdoor environment](https://doi.org/10.1088/1748-0221/8/03/T03004), 2013 | Pure R134a charge spectra at different voltages; predominantly a double-gap detector, with references to earlier monogap measurements |

Given your connection with LIP and the possibility of obtaining original experimental measurements, I would consider the Lopes–Fonte–Mangiarotti 2012 study a high-priority candidate for recovering the original histograms rather than relying exclusively on digitized figures.

## 8. Experimental datasets: highest-priority publications

I classify the datasets according to their suitability for identifying \(N_s\) and \(b\), their experimental complexity and the degree to which the measured charge can be related to the underlying avalanche population.

### 8.1. Dataset A: Fonte and Peskov, 2002

**High-resolution TOF with RPCs**

NIM A **477**, 17–22.

[Original publication](https://doi.org/10.1016/S0168-9002(01)01914-3) · [Supporting CERN presentation](https://indico.cern.ch/event/412699/attachments/842112/1171253/270999.pdf)

**Priority: exceptionally high.**

This is one of the most directly relevant experimental investigations because it was conducted specifically to understand avalanche development and space-charge suppression in narrow-gap RPCs.

Measurements are available for two gap thicknesses and several gas compositions.

| Experimental parameter | Configuration |
|---|---|
| Gas gaps | 0.1 and 0.3 mm |
| Gas composition | Methane, isobutane and standard timing RPC mixture |
| Charge spectra | Yes |
| Multiple operating voltages | Yes |
| Prompt versus total charge | Yes |
| Space-charge suppression measurements | Yes |
| Monogap configurations | Yes |

The 1999 CERN presentation identifies the following measured operating points for a 0.3 mm gap. The fields below are calculated from the reported voltage and nominal gap thickness.

| Gas | Voltage | Nominal field | Measured efficiency |
|---|---:|---:|---:|
| Isobutane | 2,400 V | 80.00 kV/cm | 37.18% |
| Isobutane | 2,600 V | 86.67 kV/cm | 65.36% |
| Isobutane | 2,800 V | 93.33 kV/cm | 74.00% |
| Standard mixture | 2,300 V | 76.67 kV/cm | 18.86% |
| Standard mixture | 2,500 V | 83.33 kV/cm | 55.10% |
| Standard mixture | 2,800 V | 93.33 kV/cm | 73.18% |

The isobutane spectra appear on slide 31 of the 1999 presentation. Both sets of spectra are also reproduced in Fonte's 2024 presentation, *Timing RPCs: 25 years*. ([indico.cern.ch](https://indico.cern.ch/event/412699/attachments/842112/1171253/270999.pdf), [indico.global](https://indico.global/event/6191/contributions/51306/attachments/25791/44533/P.Fonte%20tRPC%20RPC2024.pdf#page=27))

**[Fonte's RPC2024 presentation](https://indico.global/event/6191/contributions/51306/attachments/25791/44533/P.Fonte%20tRPC%20RPC2024.pdf)**

Slide 27 of the 2024 presentation is particularly relevant because it brings together:

- Experimental monogap charge spectra.
- Evidence of reduced multiplication coefficients.
- Fast-charge versus total-charge correlations.
- Different gas compositions and gap thicknesses.
- A comparison between unsaturated and space-charge-dominated regimes.

This is probably the first historical dataset I would digitize.

---

### 8.2. Dataset B: Ammosov et al., 2002

**Study of the avalanche to streamer transition in the glass RPC excited by UV light**

[Full open-access article](https://arxiv.org/abs/hep-ex/0204026)

**Priority: exceptionally high.**

This publication is scientifically valuable because it uses ultraviolet illumination to initiate avalanches near the cathode.

Under sufficiently weak illumination, the experimental configuration approximates a single-primary-electron avalanche.

This removes one of the principal uncertainties present in cosmic-ray measurements: the unknown distribution of primary ionization clusters along the gas gap.

The paper reports an approximate increase in mean induced avalanche charge from:

| Applied voltage | Approximate induced avalanche charge |
|---:|---:|
| 7.5 kV | 0.05 pC |
| 8.2 kV | 1 pC |

Streamer contributions begin to appear around 8.1–8.2 kV. The values above are approximate values stated in the paper, not independently digitized measurements. ([ResearchGate](https://www.researchgate.net/publication/1980473_Study_of_the_avalanche_to_streamer_transition_in_the_glass_RPC_exited_by_UV_light), [arXiv](https://arxiv.org/abs/hep-ex/0204026))

The key figure to recover is **Figure 3(a)**, which reports the mean induced charge as a function of applied voltage.

This experimental method is particularly suitable for validating

\[
N(x;N_0=1),
\]

because the initial electron population and avalanche propagation distance are more constrained than in MIP measurements.

If this dataset provides sufficient intermediate voltage points, it would be one of the strongest candidates for discriminating between logistic and Fonte-type growth laws.

---

### 8.3. Dataset C: Aielli et al., 2003

**Saturated logistic avalanche model**

NIM A **508**, 6–13.

[Full-text copy](https://www.academia.edu/98886662/Saturated_logistic_avalanche_model)

**Priority: exceptionally high.**

This publication is relevant in two independent ways: it introduces a competing avalanche model and provides experimental observables against which that model can be evaluated.

The particularly interesting quantity is the ratio between the total and prompt induced charge,

\[
R_Q=\frac{Q_{\mathrm{total}}}{Q_{\mathrm{prompt}}}.
\]

The authors investigate how the evolution of this ratio with voltage constrains the transition from ordinary exponential multiplication to space-charge-limited avalanche growth.

This dataset should be used to compare:

\[
R_Q^{\mathrm{logistic}}(E),
\]

\[
R_Q^{\mathrm{Fonte}}(E),
\]

and

\[
R_Q^{\mathrm{generalized}}(E;N_s,b).
\]

A successful reproduction of the mean total charge alone would be a weaker result than simultaneously reproducing the prompt charge and their ratio.

---

### 8.4. Dataset D: Proto et al., 2022

**On a new environment-friendly gas mixture for Resistive Plate Chambers**

JINST **17**, P05005.

[Full open-access article](https://arxiv.org/abs/2112.02659) · [Journal publication](https://doi.org/10.1088/1748-0221/17/05/P05005)

**Priority: exceptionally high for 2 mm RPCs.**

This is one of the most useful modern experimental publications identified during the search.

The authors use a 2 mm gas gap and distinguish electronic and ionic signals. The ionic signal is integrated over a 100 μs acquisition window. They also classify ordinary avalanches, transition events and streamers.

The relevant measurements include:

| Source within paper | Observable |
|---|---|
| Tables 1 and 2 | Operating voltage, prompt charge, ionic charge and streamer fraction |
| Figure 7 | Detection efficiency and streamer probability versus HV |
| Figure 9 | Ionic charge versus shifted HV |
| Figure 10 | Ionic-to-prompt charge correlations |
| Figure 13 | Ionic charge versus efficiency |
| Figure 14 | Prompt charge spectra at multiple efficiencies |

The following numerical measurements are available directly from Table 1, without figure digitization. They correspond to mixtures with 5% isobutane, 1% SF\(_6\), variable HFO concentration and the remaining fraction CO\(_2\). The measurement voltage is 200 V above the reported knee voltage.

| HFO | Applied HV | Nominal field | Ionic charge | Prompt charge | Streamer fraction |
|---:|---:|---:|---:|---:|---:|
| 5% | 8.70 kV | 43.50 kV/cm | 50 pC | 11.5 pC | 8.5% |
| 10% | 9.20 kV | 46.00 kV/cm | 38 pC | 7.0 pC | 3.0% |
| 15% | 9.70 kV | 48.50 kV/cm | 32 pC | 4.3 pC | 0.6% |
| 20% | 10.10 kV | 50.50 kV/cm | 31 pC | 4.0 pC | 0.8% |
| 25% | 10.60 kV | 53.00 kV/cm | 34 pC | 5.0 pC | 0.7% |

Source: Proto et al., Table 1. Fields calculated using the reported 2 mm gap. These are different gas compositions, not a voltage scan of a single mixture. ([arXiv](https://arxiv.org/pdf/2112.02659))

A second table provides complementary measurements at a fixed HFO concentration of 5%, varying the isobutane concentration.

| Isobutane | Applied HV | Nominal field | Ionic charge | Prompt charge | Streamer fraction |
|---:|---:|---:|---:|---:|---:|
| 5% | 8.70 kV | 43.50 kV/cm | 50 pC | 11.5 pC | 8.5% |
| 10% | 8.65 kV | 43.25 kV/cm | 37 pC | 7.3 pC | 3.5% |
| 15% | 8.60 kV | 43.00 kV/cm | 30 pC | 5.3 pC | 1.0% |

These datasets are valuable for studying whether \(N_s\) and \(b\) are transferable between gas mixtures. However, the mean charges cannot automatically be treated as pure-avalanche measurements because of the reported streamer and transition-event contributions.

---

### 8.5. Dataset E: Rigoletti, Guida and Mandelli, 2023

**Performance studies of RPC detectors operated with C\(_2\)H\(_2\)F\(_4\) and CO\(_2\) gas mixtures**

NIM A **1049**, 168088.

[Publication](https://doi.org/10.1016/j.nima.2023.168088) · [Full-text copy](https://inspirehep.net/files/f9f6a791c2f8616ebf84e7839f09e5ed)

**Priority: high.**

This dataset is particularly relevant for comparisons between conventional trigger-RPC mixtures and CO\(_2\)-modified mixtures.

Table 3 reports separately identified avalanche and streamer charges at the working point under muon-beam conditions.

| Gas mixture | Mean avalanche charge | Mean streamer charge | Streamer probability |
|---|---:|---:|---:|
| Standard | \(1.90\pm0.01\) pC | \(70.4\pm0.4\) pC | \(0.8\pm0.1\)% |
| 30% CO\(_2\), 0.6% SF\(_6\) | \(2.40\pm0.01\) pC | \(102.5\pm1.1\) pC | \(3.9\pm0.2\)% |
| 30% CO\(_2\), 0.9% SF\(_6\) | \(2.40\pm0.01\) pC | \(99.9\pm0.9\) pC | \(2.9\pm0.2\)% |
| 40% CO\(_2\), 0.9% SF\(_6\) | \(2.10\pm0.10\) pC | \(86.0\pm0.8\) pC | \(3.0\pm0.2\)% |

The paper also contains calibrated prompt charge distributions in Figure 8. ([InspireHEP](https://inspirehep.net/files/f9f6a791c2f8616ebf84e7839f09e5ed#page=5))

Its main limitation for your purposes is that these tabulated avalanche charges correspond to individual working points. Consequently, they are useful for cross-mixture validation but insufficient by themselves to determine the complete voltage dependence of the saturation parameters.

---

### 8.6. Dataset F: RPC ECOGas@GIF++ Collaboration, 2024

**High-rate tests on resistive plate chambers operated with eco-friendly gas mixtures**

European Physical Journal C.

[Open-access publication](https://doi.org/10.1140/epjc/s10052-024-12545-8)

**Priority: high.**

A major advantage of this collaboration's measurements is the availability of multiple detector configurations and gas mixtures.

The tested chambers include several single-gap RPCs and one double-gap configuration.

**Figure 5** provides calibrated charge distributions for the ATLAS RPC at the efficiency knee, comparing the standard gas mixture with the ECO2 and ECO3 mixtures.

The distributions show that the eco-friendly mixtures can produce substantially broader high-charge tails. This is relevant because two models predicting the same average charge might differ significantly in their predictions of the probability of large avalanches. ([Springer](https://link.springer.com/article/10.1140/epjc/s10052-024-12545-8))

I would initially use measurements without gamma irradiation to isolate single-event avalanche physics.

The irradiated measurements would subsequently provide a separate validation of the coupling between avalanche charge production and resistive electrode voltage losses.

---

### 8.7. Dataset G: LIP sealed RPC measurements, 2023–2026

**Sealed (zero gas flow) resistive plate chambers**

Blanco, Fonte and Lopes, 2023.

[Open-access publication](https://doi.org/10.1140/epjp/s13360-023-04647-1)

**Sealed (zero gas flow) RPCs: a new operational paradigm for gaseous detectors**

Blanco, Fonte, Lopes and Pimenta, 2026.

[Open-access publication](https://doi.org/10.3389/fdest.2026.1864641)

**Priority: moderate to high.**

These publications are particularly relevant to the broader LIP experimental programme.

The 2023 work reports a detector with two 1 mm gaps operated with a mixture of 97.5% R134a and 2.5% SF\(_6\).

Reported observables include charge spectra, mean charge, efficiency and streamer probability as functions of voltage. The spectra obtained through dark-count triggering are described as predominantly single-gap signals, whereas the cosmic-muon-triggered spectra include contributions from both gaps.

That distinction makes the datasets scientifically interesting, but dark-count events should not be assumed to have the same initial ionization distribution as muons.

The 2026 publication also includes voltage-dependent charge measurements, including Figure 4. ([Springer](https://link.springer.com/article/10.1140/epjp/s13360-023-04647-1), [Frontiers](https://www.frontiersin.org/journals/detector-science-and-technology/articles/10.3389/fdest.2026.1864641/full))

---

## 9. Additional experimental publications worth recovering

These constitute a second group of experimental references. Some are likely to contain highly useful quantitative data, but their complete measurement conditions or figure contents require further verification.

| Publication | Year | Main relevance |
|---|---:|---|
| [Systematic study of gas mixtures for timing RPCs](https://doi.org/10.1016/j.nima.2010.08.073) | 2012 | Lopes; gas-mixture dependence and charge spectra |
| [Studies of electron drift velocity and charge spectra in RPC by a UV laser source](https://arts.units.it/handle/11368/2769528) | 2008 | Controlled laser-induced avalanche regimes |
| [Charge measurement of oil-free single gap Bakelite Resistive Plate Chamber](https://doi.org/10.1088/1748-0221/14/08/P08007) | 2019 | Total charge measurements with cosmic rays |
| [Study of spatial resolution properties of a glass RPC](https://www.sciencedirect.com/science/article/abs/pii/S0168900211018912) | 2012 | Avalanche and streamer charge distributions |
| [Performance of thin-RPC detectors for high rate applications with eco-friendly gas mixtures](https://doi.org/10.1140/epjc/s10052-024-12907-2) | 2024 | Confirmed 1.6 mm monogap RPC and irradiation studies |
| [Performance studies of RPC detectors with new environmentally friendly gas mixtures in presence of LHC-like radiation background](https://doi.org/10.1088/1748-0221/15/05/C05004) | 2020 | Gas-mixture comparisons, induced charge and rate effects |
| [Studies on RPC detectors operated with environmentally friendly gas mixtures in LHC-like conditions](https://doi.org/10.1140/epjp/s13360-023-04434-y) | 2023 | Prompt charge spectra and mixture comparisons |
| [Study of standalone RPC detectors for cosmic ray experiments in outdoor environment](https://doi.org/10.1088/1748-0221/8/03/T03004) | 2013 | Lopes; pure R134a charge spectra and voltage dependence |
| [A high-rate and precision-timing photoelectric detector prototype with RPC structure](https://www.sciencedirect.com/science/article/abs/pii/S0168900225005467) | 2026 | Single-photoelectron gain, controlled avalanche initiation and alternative gases |

The photoelectric RPC publication from 2026 is especially interesting because its experimental configuration offers a more controlled initial condition than conventional cosmic-ray studies.

---

# PART III. INDEPENDENT MEASUREMENTS OF THE TOWNSEND COEFFICIENT

## 10. Gas transport parameters: an essential complementary dataset

There is a fundamental methodological issue with fitting \(N_s\) and \(b\): an inaccurate unsaturated Townsend coefficient can be compensated for by adjusting the space-charge parameters.

For this reason, I would establish the low-density gas transport properties independently before fitting any saturation model.

### 10.1. Stocco, Metting van Rijn and Franck, 2024

**Pulsed Townsend electron and ion swarm parameter measurements of the trigger RPC standard mixture**

NIM A **1064**, 169441.

**[Open-access publication](https://doi.org/10.1016/j.nima.2024.169441)**

This is an exceptionally useful recent publication because the experimental swarm parameter data are publicly available in numerical form.

| Parameter | Experimental configuration |
|---|---|
| R134a | 95.2% |
| Isobutane | 4.5% |
| SF\(_6\) | 0.3% |
| Reduced electric field | Up to 330 Td |
| Gas pressure | 400 Pa to 12 kPa |
| Effective ionization coefficient | Measured |
| Electron drift velocity | Measured |
| Positive ion mobility | Measured |

The authors report generally good agreement between their measurements and Magboltz 11.19 with updated R134a cross-sections. ([ScienceDirect](https://www.sciencedirect.com/science/article/pii/S016890022400367X), [research-collection.ethz.ch](https://www.research-collection.ethz.ch/server/api/core/bitstreams/67028fab-5174-4d79-89d5-315b4e2c04cd/content#page=5))

**Numerical data repository:** [LXCat – ETH Zürich database](https://www.lxcat.net/ETHZ)

This dataset should be incorporated into the project as an independent constraint on \(a_0(E)\), rather than treating \(a_0\) as another freely adjustable parameter.

### 10.2. Fan et al., 2022

**Precise measurement of gas parameters in a realistic RPC configuration: The currently used R134a gas and a potential alternative eco-gas**

NIM A **1024**, 166124.

**[Original publication](https://doi.org/10.1016/j.nima.2021.166124)**

The authors use a spatially controlled pulsed laser to initiate primary ionization at different positions within the gas gap.

The method provides measurements of:

\[
a_0(E),\qquad v_d(E)
\]

at atmospheric pressure and electric fields extending to approximately 100 kV/cm.

This configuration is particularly relevant to narrow-gap timing RPCs and offers complementary information to low-pressure swarm experiments. ([ScienceDirect](https://www.sciencedirect.com/science/article/pii/S0168900221010202))

### 10.3. Precision measurement of timing RPC gas mixtures with laser-beam induced electrons, 2014

JINST **9**, C10009.

**[Original publication](https://doi.org/10.1088/1748-0221/9/10/C10009)**

This investigation reported discrepancies between experimentally determined Townsend coefficients and the Magboltz predictions available at the time, despite better agreement for electron drift velocities. ([IOPscience](https://iopscience.iop.org/article/10.1088/1748-0221/9/10/C10009))

The comparison between this publication and the more recent 2024 measurements illustrates why the Magboltz version, collision cross-section database and gas composition should all be recorded when performing avalanche-model validation.

---

# PART IV. HOW TO VALIDATE THE MODELS SCIENTIFICALLY

## 11. Connecting electron population to measurable charge

In my assessment, this is the most important aspect of the proposed research.

The majority of experimental publications do not directly measure

\[
N(x).
\]

They measure electrical signals induced by moving charge carriers or the current supplied by the high-voltage system.

These observables must be distinguished.

| Quantity | Definition |
|---|---|
| Electron collection charge | \(Q_e=eN(L)\) |
| Prompt induced charge | Integral of the electron-induced current |
| Ionic induced charge | Integral of the ion-induced current |
| Total induced charge | Combined contribution from moving charge carriers |
| Transported charge | Net charge transferred through the gas and electrodes |
| Electronics-measured charge | Signal after amplification, filtering and finite-window integration |

Although these quantities are related, they are not generally interchangeable.

### 11.1. Prompt induced charge

From the Shockley–Ramo theorem,

\[
i(t)=q\mathbf v(t)\cdot\mathbf E_w,
\]

where \(\mathbf E_w\) is the weighting field obtained with unit weighting potential.

For a planar geometry with a spatially constant weighting field,

\[
i_e(t)=ev_dN(t)E_w,
\]

using current magnitude.

Integrating over the avalanche development gives

\[
\boxed{
Q_{\mathrm{prompt}}
=
eE_w\int_0^L N(x)\,\mathrm dx.
}
\]

This equation demonstrates why the prompt charge is particularly useful.

The final electron population only contains information about the endpoint:

\[
N(L).
\]

The prompt charge contains information about the entire avalanche trajectory:

\[
\int_0^L N(x)\,\mathrm dx.
\]

Consequently, two models could predict identical final populations while producing different prompt charges.

### 11.2. Analytical prompt charge for the competing models

The following expressions are my derivations from the reduced-order differential equations, assuming a constant positive \(a_0\), homogeneous applied field and constant weighting field.

Define

\[
I_N(L)=\int_0^L N(x)\,\mathrm dx.
\]

Then:

| Model | Integrated electron population \(I_N(L)\) |
|---|---|
| Exponential | \(\displaystyle \frac{N(L)-N_0}{a_0}\) |
| Logistic | \(\displaystyle \frac{N_s}{a_0}\ln\left[\frac{N_s-N_0}{N_s-N(L)}\right]\) |
| Original Fonte | \(\displaystyle \frac{1}{a_0}\left[N(L)-N_0+\frac{N(L)^2-N_0^2}{2N_s}\right]\) |
| Generalized Fonte | \(\displaystyle \frac{1}{a_0}\left[N(L)-N_0+\frac{N(L)^{b+1}-N_0^{b+1}}{(b+1)N_s^b}\right]\) |

The prompt induced charge is then

\[
Q_{\mathrm{prompt}}=eE_wI_N.
\]

These analytical expressions provide independent reference solutions for both numerical implementation and experimental fitting.

## 12. A direct experimental test of the growth law

Consider a laser-induced avalanche with a controlled starting population \(N_0\).

Suppose the experiment can measure the collected electron charge as a function of propagation distance:

\[
Q_e(L)=eN(L).
\]

It follows that

\[
\boxed{
a(N,E)=
\frac{\mathrm d\ln Q_e(L)}{\mathrm dL}.
}
\]

This provides a route towards reconstructing the effective avalanche multiplication coefficient directly from experimental data, rather than inferring it solely from a voltage-dependent mean charge.

At fixed electric field, varying the initial position of a localized laser-induced avalanche would allow measurements at different propagation distances.

The resulting data could be represented as

\[
\frac{a(N,E)}{a_0(E)}
\quad\text{versus}\quad N.
\]

The different candidate laws could then be compared directly.

In practice, differentiation amplifies measurement noise, so fitting the integrated analytical solutions would generally be preferable to computing pointwise derivatives.

**This would constitute a significantly stronger validation experiment than measuring only the average charge as a function of voltage.**

---

## 13. Proposed hierarchy of model validation

I recommend dividing the investigation into six levels.

| Level | Calibration or validation task | Scientific purpose |
|---|---|---|
| 1 | Verify analytical avalanche solutions | Numerical correctness |
| 2 | Reproduce independent \(a_0(E)\) measurements | Correct unsaturated gas physics |
| 3 | Reproduce single-electron avalanche measurements | Isolate nonlinear avalanche evolution |
| 4 | Reproduce monogap MIP charge spectra | Validate primary ionization and stochastic growth |
| 5 | Reproduce prompt and ionic charge simultaneously | Constrain the complete avalanche development |
| 6 | Predict different gas gaps, compositions and fields | Assess model transferability |

The sixth level is particularly important. A model fitted independently to every experimental configuration has demonstrated interpolation capability, not necessarily predictive physical capability.

## 14. Parameter identification and model selection

For a generalized Fonte-type model, a first calibration could assume

\[
\boldsymbol{\theta}=(N_s,b),
\]

with \(a_0(E)\) fixed independently.

Given measured mean charges \(Q_i\),

\[
\chi^2(\boldsymbol{\theta})
=
\sum_i
\frac{
\left[
Q_i^{\mathrm{exp}}
-
Q_i^{\mathrm{model}}(\boldsymbol{\theta})
\right]^2
}{
\sigma_i^2
}.
\]

However, I would extend the objective function to incorporate multiple observables:

\[
\begin{aligned}
\chi^2_{\mathrm{combined}}
={}&
\chi^2_{\mathrm{prompt}}
+
\chi^2_{\mathrm{ionic}}\\
&+
\chi^2_{\mathrm{efficiency}}
+
\chi^2_{\mathrm{spectra}},
\end{aligned}
\]

with appropriate treatment of uncertainties, normalization and correlations.

For histogram data, a Poisson or multinomial likelihood is preferable to a naive least-squares fit, particularly in sparsely populated charge-spectrum tails.

The analysis should report parameter confidence intervals, parameter correlations, residuals as a function of field, out-of-sample predictive performance and model-complexity penalties such as AIC or BIC.

### 14.1. Why \(N_s\) and \(b\) can be strongly correlated

For the generalized Fonte law,

\[
a(N)=\frac{a_0}{1+(N/N_s)^b},
\]

when \(N\ll N_s\), both parameters have little observable influence.

When \(N\gg N_s\),

\[
a(N)\simeq a_0N_s^bN^{-b}.
\]

A restricted range of avalanche populations can therefore provide insufficient information to determine both parameters accurately.

The experimental dataset must ideally span the three regimes

\[
N\ll N_s,\qquad
N\sim N_s,\qquad
N\gg N_s.
\]

Measurements restricted to the efficiency plateau may poorly constrain the transition between ordinary Townsend multiplication and nonlinear growth.

## 15. Testing the electric-field dependence of the saturation parameters

I would consider the following nested hypotheses.

| Hypothesis | Saturation population | Shape parameter |
|---|---|---|
| H1 | \(N_s=\text{constant}\) | \(b=1\) |
| H2 | \(N_s=\text{constant}\) | \(b=\text{constant}\) |
| H3 | \(N_s=N_s(E)\) | \(b=\text{constant}\) |
| H4 | \(N_s=N_s(E,d)\) | \(b=\text{constant}\) |
| H5 | \(N_s=N_s(E,x,D_T,v_d)\) | \(b=\text{constant}\) |

An initial phenomenological dependence could be

\[
N_s(E)=N_{s,\mathrm{ref}}
\left(\frac{E}{E_{\mathrm{ref}}}\right)^p.
\]

A more physically motivated hypothesis would incorporate transverse diffusion:

\[
N_s(E,x)
=
C\frac{\epsilon_0E}{e}
\left[
\sigma_{T,0}^2+
\frac{2D_T(E)x}{v_d(E)}
\right].
\]

Here \(C\) is a dimensionless parameter representing the unresolved geometry of the charge distribution.

Both expressions are proposed research hypotheses, not established RPC saturation laws.

The objective should be to identify the simplest parametrization that retains predictive capability across independently measured configurations.

---

# PART V. ORGANIZATION OF THE EXPERIMENTAL DATABASE

## 16. Recommended database structure

Each experimental measurement should be accompanied by sufficient metadata to reproduce its physical conditions.

| Category | Required metadata |
|---|---|
| Source | DOI, authors, year, figure, table |
| Detector | Gap thickness, number of gaps, active area |
| Electrodes | Material, thickness, resistivity, permittivity |
| Gas | Components and exact concentrations |
| Environment | Pressure, temperature, humidity |
| Polarization | Applied voltage, effective gas voltage |
| Field | \(E\), \(E/n_g\), voltage correction procedure |
| Primary ionization | Particle species, energy, angle, laser configuration |
| Readout | Electrode geometry, amplification, impedance |
| Charge | Prompt, ionic, total or transported charge |
| Acquisition | Integration window, trigger and threshold |
| Event selection | Avalanche-only, all detected events, all incident particles |
| Statistics | Mean, standard deviation, uncertainties, histogram bins |
| Streamers | Fraction and classification criterion |
| Provenance | Original numerical data, tabulated data or digitized figure |

For the reduced electric field, I would use \(n_g\) to denote the gas molecular number density, thereby avoiding confusion with the avalanche electron population \(N\):

\[
n_g=\frac{p}{k_BT},
\]

\[
\frac{E}{n_g}=\frac{Ek_BT}{p}.
\]

The Townsend unit is

\[
1\ \mathrm{Td}=10^{-21}\ \mathrm{V\,m^2}.
\]

A further distinction must be maintained between the applied voltage and the actual voltage across the gas gap.

At high irradiation rates,

\[
V_{\mathrm{gas}}\neq V_{\mathrm{applied}}
\]

because of the voltage losses in the resistive electrodes.

### 16.1. Relevance to your electroquasistatic simulation

This distinction is also important for the coupling with your RPC electroquasistatic model, where the avalanche-induced interface current density is represented through

\[
j_{\mathrm{av}}=\Phi\langle Q_{\mathrm{av}}\rangle.
\]

The existing model documentation describes this as an internal nonlinear current source dependent on the local gas electric field, rather than an externally imposed voltage boundary condition.  [file]

For this application, the required charge is the transported charge responsible for electrode charging, not simply the prompt charge measured by the readout electronics.

A validated avalanche model could therefore eventually supply a physically constrained constitutive relationship,

\[
\boxed{
j_{\mathrm{av}}(E)=
\Phi\langle Q_{\mathrm{transported}}(E)\rangle,
}
\]

replacing an independently assumed empirical field-dependent charge function.

This would establish a direct connection between the avalanche-physics investigation and the macroscopic electroquasistatic simulation.

---

# PART VI. RECOMMENDED ORDER OF DATA COLLECTION

## 17. Final prioritized experimental bibliography

| Rank | Experimental source | Main observable | Priority |
|---:|---|---|---|
| 1 | Fonte and Peskov, 2002 | Monogap spectra, prompt versus total charge | Critical |
| 2 | Ammosov et al., 2002 | Single-electron-induced charge versus voltage | Critical |
| 3 | Aielli et al., 2003 | Charge ratios versus voltage | Critical |
| 4 | Lopes, Fonte and Mangiarotti, 2012 | Timing RPC spectra for different gases | Critical |
| 5 | Proto et al., 2022 | Prompt and ionic charge, efficiency, spectra | Critical |
| 6 | Stocco et al., 2024 | Independently measured Townsend and transport coefficients | Critical |
| 7 | Fan et al., 2022 | Townsend coefficient at high atmospheric-pressure fields | Very high |
| 8 | Rigoletti et al., 2023 | Calibrated avalanche spectra and mean charges | Very high |
| 9 | ECOGas@GIF++, 2024 | Cross-mixture and cross-detector measurements | High |
| 10 | Lopes et al., 2004–2007 | Thin monogap timing RPC measurements | High |
| 11 | Photoelectric RPC study, 2026 | Controlled single-photoelectron gain | High |
| 12 | Cabanelas et al., 2009 | Dependence on primary ionization density | High |
| 13 | Blanco, Fonte and Lopes, 2023–2026 | Charge spectra and voltage dependence in sealed RPCs | Complementary |

## 18. What original measurements would be worth conducting at LIP?

Given the potential scientific value of an internally controlled experiment, I would consider the following configuration.

| Experimental parameter | Proposed configuration |
|---|---|
| Detector | Monogap RPC |
| Gap thicknesses | 0.1, 0.3, 1 and 2 mm |
| Gas mixtures | Pure R134a, standard timing mixture, standard trigger mixture |
| Ionization source | Cosmic muons and, if available, controlled UV illumination |
| Voltage range | Below detection threshold through the avalanche plateau |
| Prompt charge | Calibrated waveform integration |
| Ionic charge | Independent long-window measurement |
| Other measurements | Efficiency, streamer probability, signal rise time |
| Irradiation rate | Initially sufficiently low to neglect inter-event voltage loss |
| Environmental parameters | Continuously recorded |

I would place particular emphasis on simultaneous event-by-event measurements of

\[
Q_{\mathrm{prompt}}
\quad\text{and}\quad
Q_{\mathrm{ionic}},
\]

rather than collecting only their separate mean values.

The joint probability distribution

\[
P(Q_{\mathrm{prompt}},Q_{\mathrm{ionic}}\mid E)
\]

would provide considerably more information than either marginal distribution.

---

## 19. Limitations of the present literature investigation

This investigation has established a substantial theoretical bibliography, identified experimental datasets, recovered several numerical tables and identified specific figures suitable for further data extraction.

Nevertheless, the following limitations remain:

- Some original publications are access-restricted, including the likely Luís Lopes paper.
- The complete identification of the particular monogap experiment you remember remains unresolved.
- The exponent \(b\) in the generalized Fonte model has been treated here as a mathematical generalization; its attribution to a specific historical publication has not been conclusively established.
- Several experimental figures are available but have not yet been digitized into numerical charge spectra.
- PDF graphical retrieval failed for several sources. I have therefore not presented visually estimated histogram points as verified numerical data.
- The literature review is extensive but is not yet a formally exhaustive systematic review with documented inclusion criteria and complete citation-chain coverage.
- No experimental parameter fitting has been performed at this stage.

The tabulated measurements in this response are an initial quantitative collection, not yet a complete machine-readable experimental database.

## 20. Overall scientific conclusion

The literature strongly supports the necessity of nonlinear space-charge suppression in RPC avalanche evolution. However, it does not establish that one particular phenomenological dependence,

\[
\alpha_{\mathrm{eff}}(N),
\]

is universally applicable across different RPC configurations.

This leaves a well-defined research problem.

I would formulate the principal research question as:

> To what extent can a reduced-order, charge-dependent Townsend multiplication law reproduce and predict the avalanche development, induced charge distributions and transported charge in resistive plate chambers across different electric fields, gas compositions and gap thicknesses?

The strongest contribution would be to establish whether a common set of saturation parameters, or a physically motivated scaling of those parameters, can reproduce independent experimental measurements.

In particular, I would investigate:

\[
\boxed{
\text{Hard saturation}
\quad\text{vs.}\quad
\text{Logistic}
\quad\text{vs.}\quad
\text{Fonte}
\quad\text{vs.}\quad
\text{Generalized Fonte}.
}
\]

The work could establish not only which model fits best, but also **where each model ceases to be physically adequate, which experimental observables distinguish them, and whether their fitted parameters have transferable physical meaning.**

That would make the investigation substantially more valuable than a conventional empirical fit of RPC mean charge versus applied voltage.

| **Okay, but what has been done in this regard of simplified alpha models after Fonte? In these last 26 years, what has been done in this regard? Has someone proposed a simplified alpha model, or is this a topic which has remained unstudied, mostly because people went for more complex Monte Carlos?** |
| :--- |

# Evolution of simplified RPC avalanche models after Fonte (2000–2026)

**Your intuition is largely correct.** Simplified, charge-dependent Townsend models received significant theoretical attention between approximately 1999 and 2008, but subsequent research increasingly concentrated on self-consistent space-charge simulations, hydrodynamic models and microscopic Monte Carlo methods.

The development of simplified analytical growth laws appears to have remained relatively underexplored, particularly regarding systematic experimental validation and the physical interpretation of their parameters.

However, I found something substantially more important than simply an absence of recent publications: **Paulo Fonte himself explicitly identified this research gap at RPC2024.**

## 1. Direct confirmation that this remains an open research problem

In his retrospective presentation, *Timing RPCs: 25 years*, delivered at RPC2024 in Santiago de Compostela, Fonte dedicated his final scientific slide to unresolved problems in RPC physics.

On slide 32, he states:

> There are 3 empirical analytical models of space charge. It has been shown that for the practical ranges of interest they are almost equivalent.

He then identifies the outstanding problem as their comparison against experimental reality and numerical simulations.

He also explicitly identifies the analytical calculation of charge distributions in the space-charge regime as an outstanding research problem. ([indico.global](https://indico.global/event/6191/contributions/51306/attachments/25791/44533/P.Fonte%20tRPC%20RPC2024.pdf#page=32))

**Source:** [P. Fonte, Timing RPCs: 25 years, RPC2024, slide 32](https://indico.global/event/6191/contributions/51306/attachments/25791/44533/P.Fonte%20tRPC%20RPC2024.pdf)

This is arguably the most important reference for establishing the motivation of your proposed work. It is an explicit statement, made 24 years after the original Fonte model, that the comparative validation of these phenomenological models remained unresolved.

It also indicates that the scientific novelty should not necessarily be the introduction of another functional form for \(\alpha(N)\). A potentially more substantial contribution would be determining which functional forms are physically adequate, under what conditions, and whether their parameters are transferable.

---

## 2. Chronological development of simplified avalanche models

The following chronology distinguishes between publications that introduced a new analytical growth law, extended an existing law, compared competing laws, or adopted a fundamentally different modelling strategy.

| Year | Author(s) | Contribution | Relevance to your research |
|---|---|---|---|
| 1964 | Raether | Logarithmic suppression of avalanche multiplication | Fundamental historical model |
| 1998–1999 | Abbrescia et al. | Hard saturation at a prescribed avalanche population | Simplest saturation approximation |
| 2000 | Fonte | Rational population-dependent Townsend coefficient | Foundational analytical model |
| 2001–2003 | Aielli et al. | Logistic avalanche model | Alternative nonlinear growth law |
| 2004 | Lippmann and Riegler | Self-consistent 1.5D and 2D space-charge simulations | Physical reference model |
| 2005–2006 | Mangiarotti et al. | Comparison of analytical models and stochastic extensions | Direct precedent for your investigation |
| 2008–2009 | Lippmann, Vincke and Riegler | Extraction of the effective Townsend coefficient from numerical avalanches | Direct investigation of the limitations of simplified models |
| 2009 | Cabanelas et al. | Application of the Fonte model to relativistic ions | Partial experimental comparison |
| 2012 | Fonte | Review and mathematical generalization of analytical saturation models | Essential theoretical reference |
| 2013 | Fonte | Analytical charge spectra in the low-gain regime | Statistical theory, but without nonlinear space charge |
| 2014–2023 | Various groups | Microscopic, hydrodynamic and macroscopic Monte Carlo simulations | Increasing emphasis on numerical modelling |
| 2024 | Fonte | Identification of analytical model validation as an unresolved problem | Direct confirmation of the research gap |
| 2024 | Dey et al. | Parallelized microscopic space-charge simulation | Modern numerical reference |
| 2026 | TANGO_RD researchers | Simplified disk-based electrostatic avalanche model | Renewed interest in computationally efficient approximations |

The period **2003–2012** contains the most relevant developments for your specific research question.

---

## 3. Which simplified \(\alpha(N)\) models have actually been published?

Let us use the common notation

\[
\frac{\mathrm dN}{\mathrm dx}
=
\alpha_{\mathrm{eff}}(N)N,
\]

and define

\[
f(N)=\frac{\alpha_{\mathrm{eff}}(N)}{\alpha_0},
\]

where \(\alpha_0\) denotes the unsuppressed net multiplication coefficient in this comparison.

### 3.1. Raether model (1964)

This model predates the development of RPCs, but it is directly relevant and is explicitly included in Fonte's 2012 review.

The suppression law is

\[
\boxed{
f(N)=
\begin{cases}
1, & N\leq N_s,\\[2mm]
1-B\ln\left(\dfrac{N}{N_s}\right),
& N>N_s.
\end{cases}
}
\]

Here, \(N_s\) determines the onset of space-charge suppression, and \(B\) controls its strength.

The limiting population is

\[
\boxed{
N_{\max}=N_s e^{1/B}.
}
\]

This is an important model because it already contains **two adjustable space-charge parameters**.

Unlike the original Fonte model, it explicitly distinguishes the onset of space-charge effects from the asymptotic saturation population.

**Reference:** H. Raether, *Electron Avalanches and Breakdown in Gases*, Butterworths, 1964, Section 3.7. Reproduced in Fonte's 2012 review, equation (62). ([ResearchGate](https://www.researchgate.net/publication/323482558_Review_of_Simulation_and_Modeling))

### 3.2. Abbrescia model (1998–1999)

\[
\boxed{
f(N)=
\begin{cases}
1,&N<N_s,\\
0,&N\geq N_s.
\end{cases}
}
\]

The avalanche grows exponentially until a prescribed population is reached, after which the electrons continue drifting without further net multiplication.

This is primarily a computational approximation, rather than a physical constitutive model.

It has been extensively used in RPC simulations because of its numerical simplicity. ([Academia](https://www.academia.edu/17282740/Progresses_in_the_simulation_of_resistive_plate_chambers_in_avalanche_mode), [ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S0168900204013932))

### 3.3. Original Fonte model (2000)

\[
\boxed{
f(N)=\frac{1}{1+N/N_s}.
}
\]

The important distinction is that \(N_s\) is the population at which the multiplication coefficient is halved, not the maximum electron population.

The original model permits continued approximately linear population growth at sufficiently large \(N\).

Fonte explicitly acknowledged that the selected functional dependence was phenomenological. ([indico.cern.ch](https://indico.cern.ch/event/412699/attachments/842112/1171253/270999.pdf#page=30))

### 3.4. Aielli logistic model (2003)

\[
\boxed{
f(N)=1-\frac{N}{N_s}.
}
\]

The corresponding differential equation is the logistic equation.

An important qualification is that Aielli's complete published model distinguishes the multiplication-active electron population from other charge populations. Consequently, the complete model can allow continued cumulative charge production even when the active population has saturated.

It would therefore be incorrect to identify the entire Aielli model solely with the simplest logistic equation for the total free-electron population.

The paper also includes experimental investigations of prompt and total charge, making it more than a purely mathematical proposal. ([Academia](https://www.academia.edu/98886662/Saturated_logistic_avalanche_model), [ResearchGate](https://www.researchgate.net/publication/323482558_Review_of_Simulation_and_Modeling))

**Reference:** G. Aielli et al., *Saturated logistic avalanche model*, NIM A **508** (2003), 6–13. DOI: [10.1016/S0168-9002(03)01268-3](https://doi.org/10.1016/S0168-9002(03)01268-3).

### 3.5. Generalized Fonte model (2012)

This is another particularly important finding.

In Section 4.3.2 of his 2012 review, Fonte explicitly revisits and extends his original formulation, introducing an exponent denoted by \(m\).

The indexed equations (66)–(67) indicate the generalized form

\[
\boxed{
f(N)=
\frac{1}{
1+\left(\dfrac{N}{N_s}\right)^m
}.
}
\]

Thus, identifying \(m\equiv b\), this corresponds to

\[
\boxed{
\alpha_{\mathrm{eff}}(N)=
\frac{\alpha_0}{
1+\left(\dfrac{N}{N_s}\right)^b
}.
}
\]

This is precisely the two-parameter generalized Fonte-type model we discussed previously.

The review also supplies an analytical solution in terms of the Lambert \(W\) function. ([ResearchGate](https://www.researchgate.net/publication/323482558_Review_of_Simulation_and_Modeling))

**This is important for the novelty of your work:** the introduction of the exponent \(b\) should not, on its own, be presented as a new model. The indexed literature indicates that Fonte had already introduced this generalization by 2012.

I could recover the equations from indexed full-text content, although retrieval of the typeset PDF page failed. The exact notation should be checked against the original before publication.

**Reference:** P. Fonte, *Review of RPC simulation and modelling*, PoS(RPC2012)033, Section 4.3.2, equations (66)–(67). DOI: [10.22323/1.159.0033](https://doi.org/10.22323/1.159.0033).

---

## 4. Summary of the established analytical models

| Model | Normalized multiplication coefficient | Parameters | Behaviour at large \(N\) |
|---|---|---:|---|
| Townsend | \(1\) | 0 | Exponential growth |
| Abbrescia | \(\mathbf 1_{N<N_s}\) | 1 | Hard saturation |
| Raether | \(1-B\ln(N/N_s)\), above \(N_s\) | 2 | Finite equilibrium population |
| Aielli | \(1-N/N_s\) | 1 | Logistic saturation of active population |
| Fonte (2000) | \([1+N/N_s]^{-1}\) | 1 | Linear population growth |
| Fonte (2012) | \([1+(N/N_s)^b]^{-1}\) | 2 | Power-law population growth |

The first important conclusion is that **the historical literature already contains a reasonably complete family of simple phenomenological models**.

The second, more important conclusion is that their relative predictive performance remains insufficiently established.

---

## 5. Mangiarotti et al. (2006): the closest historical precedent for your proposed work

### On the deterministic and stochastic solutions of Space Charge models and their impact on high resolution timing

A. Mangiarotti, C. C. Bueno, P. Fonte, A. Gobbi, D. González-Díaz and L. Lopes.

*Nuclear Physics B – Proceedings Supplements*, **158** (2006), 118–122.

DOI: [10.1016/j.nuclphysbps.2006.07.024](https://doi.org/10.1016/j.nuclphysbps.2006.07.024).

This publication is probably the closest historical precedent for your intended comparative study.

The authors investigated the deterministic nonlinear descriptions of space-charge suppression and their stochastic interpretation. They treated the space-charge effect as a negative-feedback mechanism that reduces the multiplication fluctuations during the later stages of avalanche development.

The 2012 review reports that modified versions of the different analytical models described the available fluctuation data similarly. ([ScienceDirect](https://www.sciencedirect.com/science/article/pii/S0920563206004361), [ResearchGate](https://www.researchgate.net/publication/323482558_Review_of_Simulation_and_Modeling))

This is highly significant.

It suggests that the difficulty may not be finding a functional form capable of reproducing experimental measurements. Rather, the difficulty is finding observables capable of **discriminating between different functional forms**.

The paper does not establish a universal saturation law or a comprehensive validation of its parameters across detector geometries, gas mixtures and electric fields.

I would consider this publication mandatory reading before defining the novelty of your research.

---

## 6. Lippmann et al. (2009): evidence that the simplified models are physically incomplete

### Simulation of RPC Performance for 511 keV Photon Detection

C. Lippmann, H. Vincke and W. Riegler.

NIM A **602** (2009), 735–739.

**Full text:** [Download the original paper](https://web-docs.gsi.de/~lippmann/files/paper/NIMA-2009-602-735.pdf).

Despite the title referring to photon detection, Section 4 is directly concerned with your research question.

The authors calculated the electron-population-weighted effective Townsend coefficient using a two-dimensional avalanche simulation:

\[
\boxed{
\overline{\alpha}_{\mathrm{eff}}(t)
=
\frac{
\int_{\Omega}
n_e(\mathbf r,t)
\left[
\alpha(E(\mathbf r,t))
-
\eta(E(\mathbf r,t))
\right]
\,\mathrm dV
}{
\int_{\Omega}n_e(\mathbf r,t)\,\mathrm dV
}.
}
\]

They subsequently examined its evolution as a function of the instantaneous avalanche electron population.

Their main findings were that the effective multiplication coefficient:

1. Decreases as the avalanche initially grows.
2. Increases again as the avalanche approaches the anode.
3. Becomes negative during the final attachment-dominated stage.

This behaviour differs substantially from the monotonically decreasing, non-negative suppression prescribed by the ordinary Fonte model. ([GSI](https://web-docs.gsi.de/~lippmann/files/paper/NIMA-2009-602-735.pdf))

**Figure 8 of this publication is particularly important for your work.**

It contains a numerical reference for the evolution of

\[
\frac{\overline{\alpha}_{\mathrm{eff}}}{\alpha_0}
\]

as a function of electron population.

I would digitize that figure and use it alongside the experimental charge measurements.

### 6.1. The fundamental implication

Suppose that the effective multiplication coefficient were exclusively a function of the instantaneous electron population:

\[
\alpha_{\mathrm{eff}}=\alpha_{\mathrm{eff}}(N).
\]

Then two avalanche states with the same \(N\), at the same applied field, would necessarily have the same multiplication coefficient.

However, if the avalanche population initially increases and subsequently decreases while attachment becomes dominant, the system may revisit the same electron population at a different stage of its evolution.

The multiplication coefficient need not be the same in those two states.

This suggests that the actual physical closure may require additional variables:

\[
\boxed{
\alpha_{\mathrm{eff}}
=
\alpha_{\mathrm{eff}}
(E,N,x,\sigma_T,\rho_{\mathrm{ion}},\ldots).
}
\]

The instantaneous population \(N\) alone may not constitute a complete description of the avalanche state.

That is a much deeper scientific issue than the selection of a particular exponent \(b\).

---

## 7. What happened between 2013 and 2026?

The literature published during this period suggests a substantial change in research priorities.

Rather than introducing additional expressions of the form

\[
\alpha_{\mathrm{eff}}(N;N_s,b),
\]

researchers generally concentrated on four alternative approaches.

### 7.1. Analytical modelling in the absence of space charge

Considerable progress was made in calculating:

- Avalanche multiplication statistics.
- Time-response functions.
- Primary ionization statistics.
- Charge distributions in the Townsend regime.
- Detection efficiency.

A representative publication is Fonte's 2013 paper, *Analytical calculation of the charge spectrum generated by ionizing particles in Resistive Plate Chambers at low gas gain*.

Although mathematically sophisticated, its derivation explicitly assumes avalanches sufficiently small to neglect space charge. Interestingly, the resulting statistical distribution also appears to describe some experimental spectra outside this regime, for reasons that remain incompletely understood. ([arXiv](https://arxiv.org/pdf/1211.1743#page=2))

**Reference:** [Fonte (2013), full article](https://arxiv.org/abs/1211.1743).

This means that the analytical statistical theory advanced, but the nonlinear multiplication law itself received comparatively little additional attention.

### 7.2. Hydrodynamic simulations

Another research direction has been to solve coupled transport equations for the different charge carriers:

\[
\frac{\partial n_e}{\partial t}
+
\nabla\cdot\boldsymbol{\Gamma}_e
=
(\alpha-\eta)|\mathbf v_e|n_e
+
S_{\mathrm{ph}},
\]

\[
\frac{\partial n_+}{\partial t}
+
\nabla\cdot\boldsymbol{\Gamma}_+
=
\alpha|\mathbf v_e|n_e+S_{\mathrm{ph}},
\]

\[
\frac{\partial n_-}{\partial t}
+
\nabla\cdot\boldsymbol{\Gamma}_-
=
\eta|\mathbf v_e|n_e,
\]

coupled to Poisson's equation,

\[
\nabla\cdot(\epsilon\nabla V)
=
-e(n_+-n_--n_e).
\]

These methods allow the space-charge effect to emerge from the evolution of the local charge distribution.

Representative works include:

| Year | Publication | Approach |
|---|---|---|
| 2012 | [RPC simulation in avalanche and streamer modes using transport equations for electrons and ions](https://www.sciencedirect.com/science/article/pii/S0168900210021674) | Coupled transport equations with photoionization |
| 2020 | [Numerical study of space charge electric field inside Resistive Plate Chamber](https://iopscience.iop.org/article/10.1088/1748-0221/15/11/C11005/meta) | Ring-charge and line-charge approximations |
| 2022 | [Hydrodynamic simulation of RPC time resolution](https://iopscience.iop.org/article/10.1088/1742-6596/2349/1/012003/pdf#page=2) | COMSOL-based transport simulation |

These constitute advances in the physical modelling of space charge, but they do not directly extend the simplified Fonte-type constitutive equations.

### 7.3. Microscopic Monte Carlo simulations

More recent studies have emphasized the explicit calculation of electron transport and dynamically evolving space-charge fields.

| Year | Publication | Contribution |
|---|---|---|
| 2016 | [Description and simulation of physics of Resistive Plate Chambers](https://iopscience.iop.org/article/10.1088/1748-0221/11/05/C05023) | Multithreaded implementation of RPC detector physics |
| 2023 | [MATOQ: a Monte Carlo simulation of electron transport in environmental-friendly gas mixtures for Resistive Plate Chambers](https://link.springer.com/article/10.1140/epjp/s13360-023-04440-0) | Electron transport and avalanche simulations for alternative gases |
| 2024 | [Parallelization of Garfield++ and neBEM to simulate space-charge effects in RPCs](https://www.sciencedirect.com/science/article/pii/S0010465523002898) | Three-dimensional dynamical space-charge calculations |
| 2025 | [Numerical studies on streamer probability in resistive plate chambers for eco-friendly gases](https://www.sciencedirect.com/science/article/pii/S0168900225002104) | Garfield++ with axisymmetric space-charge modelling |

The focus has largely been on calculating

\[
\alpha_{\mathrm{eff}}(\mathbf r,t)
=
\alpha_0\left(E_{\mathrm{local}}(\mathbf r,t)\right)
-
\eta_0\left(E_{\mathrm{local}}(\mathbf r,t)\right),
\]

instead of deriving a universal population-dependent approximation.

### 7.4. Continued use of hard saturation

Interestingly, even relatively recent Garfield++ developments continue to use hard saturation as one of the computationally efficient alternatives.

A 2025 Garfield++ presentation describes two approaches for the evolution of developed RPC avalanches:

- Grid-based avalanche multiplication with a fixed maximum avalanche size.
- Axisymmetric grid-based simulations with explicit space-charge calculations.

The first approach is essentially a modern implementation of the original hard-saturation approximation. The second explicitly calculates the space-charge field. ([indico.cern.ch](https://indico.cern.ch/event/1489983/contributions/6363875/attachments/3021531/5331074/Slides.pdf#page=2))

This demonstrates that simplified descriptions remain practically useful. However, the intermediate possibility of a calibrated, smooth analytical suppression law does not appear to have received comparable development.

---

## 8. An important recent development: the 2026 simplified electrostatic model

### A standalone simulation program for resistive cylindrical chamber (RCC)

*European Physical Journal C*, 2026.

DOI: [10.1140/epjc/s10052-026-15576-5](https://link.springer.com/article/10.1140/epjc/s10052-026-15576-5).

This publication is particularly relevant because it explicitly returns to computationally efficient avalanche modelling.

Instead of following individual electrons, the authors approximate the ionic distribution using charged disks distributed along the avalanche path. The disk radii are related to transverse diffusion.

The approach reproduces experimental charge and efficiency measurements for conventional planar RPCs before being applied to cylindrical geometries.

The reported agreement is generally good for 1 and 2 mm gaps, with larger discrepancies for the 0.5 mm configuration. ([Springer](https://link.springer.com/article/10.1140/epjc/s10052-026-15576-5))

Nevertheless, this is **not another analytical \(\alpha(N)\) model**. It is an intermediate-complexity electrostatic model that explicitly retains information about the spatial distribution of avalanche charges.

This paper provides a contemporary justification for your work: detailed microscopic calculations remain computationally expensive, and efficient reduced descriptions continue to be scientifically relevant.

---

# 9. What has and has not been investigated?

Based on the literature identified, I would classify the current state of knowledge as follows.

| Research question | State of the literature |
|---|---|
| Is avalanche space-charge suppression physically necessary? | Well established |
| Can saturation be described using simple differential equations? | Established |
| Have different functional forms of \(\alpha(N)\) been proposed? | Yes, principally before 2012 |
| Has a generalized Fonte model with a shape exponent been proposed? | Yes, indicated in the 2012 review |
| Have simplified models been compared with each other? | Yes, particularly Mangiarotti et al., 2006 |
| Have individual models been compared with experimental measurements? | Yes, in several restricted configurations |
| Have analytical assumptions been challenged by detailed simulations? | Yes, particularly Lippmann et al., 2009 |
| Has a systematic comparison across numerous electric fields been performed? | No comprehensive study identified |
| Has the dependence of \(N_s\) on electric field been systematically established? | No general parametrization identified |
| Has the dependence of \(b\) on electric field been established? | No systematic study identified |
| Has the dependence of saturation parameters on gas-gap thickness been established? | Insufficiently investigated |
| Have these parameters been transferred successfully between gas mixtures? | No comprehensive demonstration identified |
| Has a general analytical charge spectrum been derived for the space-charge regime? | Still identified as an open problem in 2024 |
| Has a universal, physically validated reduced-order avalanche model emerged? | No evidence identified |

The distinction is important: the subject has not been entirely unstudied, but **the systematic identification, comparison and validation of reduced-order avalanche multiplication laws remains an unfinished research programme.**

---

# 10. Why might this research direction have stagnated?

I identify five plausible explanations. These are my interpretation of the literature, rather than established historical conclusions.

### 10.1. Different models can reproduce similar experimental observables

Suppose two growth laws satisfy

\[
N_1(d)\approx N_2(d)
\]

and

\[
\int_0^d N_1(x)\,\mathrm dx
\approx
\int_0^d N_2(x)\,\mathrm dx.
\]

Their predicted final and prompt charges may be nearly indistinguishable, even when their underlying multiplication coefficients differ considerably:

\[
\alpha_1(N)\neq\alpha_2(N).
\]

This is an inverse-problem identifiability issue.

The apparent equivalence of several historical models over practical operating ranges may have reduced the incentive to develop additional functional forms.

### 10.2. Detailed simulations appeared to offer greater physical generality

The self-consistent approach avoids introducing arbitrary saturation parameters:

\[
\alpha_{\mathrm{eff}}
=
\alpha_0(E_{\mathrm{applied}}+E_{\mathrm{sc}})
-
\eta_0(E_{\mathrm{applied}}+E_{\mathrm{sc}}).
\]

In principle, this provides a more fundamental description.

However, numerical accuracy does not automatically imply a simple physical interpretation or universal predictive accuracy. A computationally efficient analytical approximation can still be valuable.

### 10.3. The unsuppressed Townsend coefficient was itself uncertain

Since the avalanche depends exponentially on the multiplication coefficient,

\[
N=N_0e^{\alpha_0x},
\]

small uncertainties in \(\alpha_0\) can lead to substantial uncertainties in predicted charge.

For example, assuming

\[
\alpha_0d=20,
\]

a 10% increase in \(\alpha_0\) increases the unsaturated predicted population by

\[
e^2\approx7.39.
\]

This makes it difficult to distinguish errors in gas transport coefficients from errors in the saturation model.

### 10.4. Most RPC experiments are not designed to measure avalanche evolution

Experimental investigations generally prioritize detector-level observables:

\[
\varepsilon(V),\qquad
\sigma_t(V),\qquad
\langle Q(V)\rangle,\qquad
P_{\mathrm{streamer}}(V).
\]

These are essential for detector development, but provide only indirect information about

\[
\frac{\mathrm dN}{\mathrm dx}.
\]

A dedicated experimental investigation of avalanche evolution would require better-controlled primary ionization, propagation distance and charge measurements.

### 10.5. The population-only approximation may be fundamentally incomplete

The work of Lippmann et al. indicates that the instantaneous population is not necessarily sufficient to characterize the space-charge field.

For example, two avalanches with identical populations but different transverse radii can produce different space-charge fields:

\[
E_{\mathrm{sc}}\propto\frac{N}{\sigma_T^2}.
\]

A realistic simplified model may therefore need an additional state variable representing avalanche size, propagation distance or accumulated ionic charge.

This makes the problem more complicated than simply identifying the optimal functional form of \(\alpha(N)\).

---

# 11. Where I believe the scientific novelty of your work lies

I would distinguish four possible levels of contribution.

| Proposed contribution | Potential novelty |
|---|---|
| Introduce a new empirical function \(\alpha(N)\) | Limited on its own |
| Generalize Fonte by introducing an exponent \(b\) | Limited, given the 2012 precedent |
| Systematically compare existing analytical models against experimental data | Substantial |
| Establish physically motivated and transferable saturation parameters | Very substantial if demonstrated |
| Derive and validate a reduced-order closure from microscopic simulations and experiments | Potentially the strongest contribution |

## 11.1. First objective: establish a quantitative benchmark

Implement all historically relevant models within a common framework:

\[
\begin{aligned}
f_{\mathrm{Abbrescia}}(N)&=\mathbf 1_{N<N_s},\\
f_{\mathrm{Raether}}(N)&=1-B\ln(N/N_s),\quad N>N_s,\\
f_{\mathrm{Aielli}}(N)&=1-N/N_s,\\
f_{\mathrm{Fonte}}(N)&=\frac{1}{1+N/N_s},\\
f_{\mathrm{Fonte,gen}}(N)&=\frac{1}{1+(N/N_s)^b}.
\end{aligned}
\]

The objective would be to determine whether there are experimentally meaningful differences between these models when all other physical assumptions are held constant.

This is essential because previous comparisons may use different primary ionization models, weighting fields, electronics response functions and attachment prescriptions.

## 11.2. Second objective: identify the physical dependence of the saturation parameters

Investigate whether the fitted parameters satisfy reproducible relationships:

\[
N_s=N_s(E,d,\text{gas}),
\]

\[
b=b(E,d,\text{gas}).
\]

Then determine whether these dependencies can be reduced to combinations of independently established physical quantities.

For example, define the dimensionless space-charge parameter

\[
\boxed{
\chi_{\mathrm{sc}}
=
\frac{Ne}{4\pi\epsilon_0E_0\sigma_T^2}.
}
\]

Physically, this is an estimate of the ratio between the characteristic avalanche self-field and the applied electric field.

A possible generalization would be

\[
\frac{\alpha_{\mathrm{eff}}}{\alpha_0}
=
F(\chi_{\mathrm{sc}}),
\]

rather than

\[
\frac{\alpha_{\mathrm{eff}}}{\alpha_0}
=
F(N/N_s).
\]

Under a suitable approximation, this could imply

\[
N_s
=
C\frac{\epsilon_0E_0\sigma_T^2}{e},
\]

where \(C\) is a dimensionless geometry-dependent parameter.

This is a proposed physical scaling, not an established universal result.

If measurements from different gas mixtures and gap thicknesses collapsed onto a common normalized suppression curve, that would constitute a substantially stronger result than independently fitting each experimental dataset.

## 11.3. Third objective: determine the domain of validity of population-only models

Compare the nested descriptions

\[
\mathcal M_1:\quad
\alpha=\alpha(N),
\]

\[
\mathcal M_2:\quad
\alpha=\alpha(N,E),
\]

\[
\mathcal M_3:\quad
\alpha=\alpha(N,E,x),
\]

\[
\mathcal M_4:\quad
\alpha=\alpha(N,E,\sigma_T),
\]

\[
\mathcal M_5:\quad
\alpha=\alpha(N,E,\sigma_T,Q_{\mathrm{ion}}).
\]

The scientific objective is to determine the minimum number of state variables needed to describe avalanche development with acceptable accuracy.

Even a negative result would be scientifically informative. Demonstrating that no universal population-only model can simultaneously describe the available measurements would help establish the limitations of an approximation that has been used for more than two decades.

---

# 12. Essential reading list

For this specific research question, I would reduce the extensive bibliography to these eight principal references.

| Priority | Publication | What to examine |
|---:|---|---|
| 1 | [Fonte (2024), Timing RPCs: 25 years](https://indico.global/event/6191/contributions/51306/attachments/25791/44533/P.Fonte%20tRPC%20RPC2024.pdf) | Slide 32: explicit identification of outstanding problems |
| 2 | [Fonte (2012), Review of RPC simulation and modelling](https://www.researchgate.net/publication/323482558_Review_of_Simulation_and_Modeling) | Section 4.3.2 and equations 61–67 |
| 3 | [Mangiarotti et al. (2006), On the deterministic and stochastic solutions of Space Charge models](https://www.sciencedirect.com/science/article/pii/S0920563206004361) | Comparative analysis of simplified models |
| 4 | [Lippmann et al. (2009), Simulation of RPC Performance for 511 keV Photon Detection](https://web-docs.gsi.de/~lippmann/files/paper/NIMA-2009-602-735.pdf) | Section 4 and Figure 8 |
| 5 | [Aielli et al. (2003), Saturated logistic avalanche model](https://www.academia.edu/98886662/Saturated_logistic_avalanche_model) | Alternative nonlinear evolution equations |
| 6 | [Fonte (2000), High-resolution timing of MIPs with RPCs: a model](https://doi.org/10.1016/S0168-9002(00)00953-0) | Original rational suppression law |
| 7 | [Lippmann and Riegler (2004), Space charge effects in Resistive Plate Chambers](https://www.sciencedirect.com/science/article/abs/pii/S0168900203026421) | Self-consistent numerical reference |
| 8 | [A standalone simulation program for resistive cylindrical chamber (2026)](https://link.springer.com/article/10.1140/epjc/s10052-026-15576-5) | Modern justification for reduced-complexity simulations |

## 13. Overall assessment

The historical development can be summarized as follows:

| Period | Principal development |
|---|---|
| 1998–2003 | Introduction of phenomenological saturation models |
| 2003–2009 | Comparison of models and development of self-consistent simulations |
| 2009–2013 | Consolidation of analytical theory and identification of its limitations |
| 2013–2023 | Increasing emphasis on numerical simulation |
| 2024–2026 | Explicit recognition of unresolved analytical problems and renewed interest in efficient simulation methods |

I would not claim that simplified avalanche modelling has remained completely unstudied since Fonte. That would overlook Aielli, Mangiarotti, Lippmann and Fonte's own subsequent generalization.

However, I found no comprehensive modern investigation that systematically compares the historical analytical models, identifies their parameters using multiple experimental datasets, and tests their predictive capability across different fields, gas mixtures and gap thicknesses.

The search covered relevant journal publications, reviews and conference material through December 2026, but it was not an exhaustive systematic citation review. Some original typeset PDF pages could not be retrieved, particularly those required to verify the exact notation of the 2012 generalized expression. Accordingly, the absence of an identified comprehensive study should not be interpreted as definitive proof that none exists.

**Nevertheless, Fonte's explicit statement at RPC2024 provides unusually strong evidence that the central research problem you are considering remains open.**

I would therefore position your research around **systematic experimental validation and physically motivated generalization of reduced-order space-charge avalanche models**, rather than simply proposing another empirical equation for the Townsend coefficient.

| **this slide in fontes rpc2024 is insanely clear: Timing RPCs: 25 years**<br>**P. Fonte**<br>**Department of Radiation Oncology, Yonsei Cancer Center, Heavy Ion Therapy Research**<br>**Institute, Yonsei University College of Medicine, Seoul, Republic of Korea**<br>**Coimbra Institute of Engineering, Polytechnic University of Coimbra, Portugal**<br>**LIP - Laboratory of Instrumentation and Experimental Particle Physics, Coimbra, Portugal**<br>**RPC2024 Timing RPCs: 25 years P. Fonte**<br>**2**<br>**Outlook**<br>**The early (good old) days**<br>**tRPCs in the world**<br>**tRPC physics: what is done and what remains to be done**<br>**RPC2024 Timing RPCs: 25 years P. Fonte**<br>**3**<br>**ALICE TOF requirements**<br>**Requirements (ALICE TDP CERN/LHCC/95–71):**<br>**~150 m2 area**<br>**granularity (determined by occupancy) ~9 cm2 (160000 channels)**<br>**system time resolution <= 100 ps**<br>**Existing (and discarded by 1998) technologies**<br>**Plastic scintillators + PMs The Pestov spark counter**<br>**~60 ps resolution**<br>**Didn’t require fast amplifiers**<br>**RPC2024 Timing RPCs: 25 years P. Fonte**<br>**4**<br>**ALICE TOF candidate technologies (autumn 1998 – spring 1999)**<br>**• Parallel Plate Chamber (PPC)**<br>**Being studied for calorimetry since the early 1990s’ mainly by the ITEP group.**<br>**This was the baseline solution and had been under development for a long time**<br>**(see V.A.Akimov et al., Instrum. and Exp. Tech. 45:4 (2002) 493)**<br>**Time resolution ~200 ps (already a big step forward). Prone to sparking…**<br>**• Melamine or glass multigap RPC (MRPC)**<br>**Based on the muon trigger RPCs that were being studied by the LAA group for**<br>**ATLAS/CMS since 1996.**<br>**• Metal-glass symmetric multigap RPC**<br>**Proposed by the Coimbra group. Inspired by the Pestov spark counter and by both**<br>**detectors mentioned above.**<br>**There were two beamtimes: autumn 1998 and spring 1999.**<br>**The spring 1999 beamtime was supposed to demonstrate the “1m2” prototype as**<br>**the final step for the elaboration of the TOF TDR, which was due in July 1999.**<br>**The ALICE TOF R&D effort was coordinated by François Piuz and Wolfgang Klempt.**<br>**RPC2024 Timing RPCs: 25 years P. Fonte**<br>**5**<br>**Double PPC**<br>**ALICE TOF TDR CERN-LHCC-2000-012**<br>**Autumn 1998 Spring 1999**<br>**Chromium-coated ceramic plates 32 channels prototype**<br>**RPC2024 Timing RPCs: 25 years P. Fonte**<br>**6**<br>**Melamine/glass MRPC**<br>**ALICE TOF TDR CERN-LHCC-2000-012**<br>**Autumn 1998 Spring 1999**<br>**Single-channel glass MRPC**<br>**RPC2024 Timing RPCs: 25 years P. Fonte**<br>**7**<br>**Metal-glass symmetric MRPC**<br>**Autumn 1998 Spring 1999**<br>**Designed to allow to place shielding between**<br>**the cells to minimize crosstalk.**<br>**New dedicated electronics was produced.**<br>**A CERN/Coimbra/ITEP collaboration**<br>**P.Fonte et al., NIM A (2000) 201**<br>**32 channels**<br>**prototype**<br>**The metal plates were borrowed from**<br>**the ceramic PPCs.**<br>**RPC2024 Timing RPCs: 25 years P. Fonte**<br>**8**<br>**Results of the autumn 1998 beamtime**<br>**RPC2024 Timing RPCs: 25 years P. Fonte**<br>**9**<br>**Results of the spring 1999 beamtime**<br>**Later published as IEEE Trans. Nucl. Sci 48, 5 (2001) 1658**<br>**RPC2024 Timing RPCs: 25 years P. Fonte**<br>**10**<br>**Results of the spring 1999 beamtime**<br>**A. Akindinov et al., CERN EP 99-166 (28 Oct. 1999); IEEE Trans. Nucl. Sci 48, 5 (2001) 1658**<br>**RPC2024 Timing RPCs: 25 years P. Fonte**<br>**11**<br>**Results of the spring 1999 beamtime**<br>**A. Akindinov et al., CERN EP 99-166 (28 Oct. 1999); IEEE Trans. Nucl. Sci 48, 5 (2001) 1658**<br>**RPC2024 Timing RPCs: 25 years P. Fonte**<br>**12**<br>**Results of the spring 1999 beamtime**<br>**A. Akindinov et al., CERN EP 99-166 (28 Oct. 1999); IEEE Trans. Nucl. Sci 48, 5 (2001) 1658**<br>**A surprising but**<br>**resounding success!**<br>**Distribution of the**<br>**number of hits in**<br>**neighboring**<br>**non-illuminated cells**<br>**RPC2024 Timing RPCs: 25 years P. Fonte**<br>**13**<br>**Results of the spring 1999 beamtime**<br>**ALICE TOF TDR CERN-LHCC-2000-012; A. Akindinov et al., NIM A (2000) 16**<br>**RPC2024 Timing RPCs: 25 years P. Fonte**<br>**14**<br>**Results of the spring 1999 beamtime**<br>**ALICE TOF TDR CERN-LHCC-2000-012**<br>**RPC2024 Timing RPCs: 25 years P. Fonte**<br>**15**<br>**Results of the spring 1999 beamtime**<br>**RPC2024 Timing RPCs: 25 years P. Fonte**<br>**16**<br>**Results of the spring 1999 beamtime**<br>**Later published as**<br>**P. Fonte, V. Peskov. NIM A 477 (2002) 17**<br>**(study of single gaps)**<br>**RPC2024 Timing RPCs: 25 years P. Fonte**<br>**17**<br>**ALICE TOF 2×8 pads MRPC prototype**<br>**ALICE TOF TDR CERN-LHCC-2000-012**<br>**Crosstalk not measured**<br>**Final ALICE TOF design was**<br>**symmetric double-stack**<br>**RPC2024 Timing RPCs: 25 years P. Fonte**<br>**18**<br>**The HARP experiment The first experiment to use timing RPCs.**<br>**M. Bogomilov et al.,. NIM A 508 (2003) 152**<br>**Symmetric double-gap MRPCs**<br>**4 × 0.3 mm gaps**<br>**All electrodes glass**<br>**368 pads of 29×106 mm2 = 30.7 cm2**<br>**readout on one side only**<br>**Total area ~6 m2**<br>**Built in 5 months from December 2000!**<br>**RPC2024 Timing RPCs: 25 years P. Fonte**<br>**19**<br>**The HARP experiment The first experiment to use timing RPCs.**<br>**M. Bogomilov et al.,. NIM A 508 (2003) 152**<br>**Resolution 140 to 170 ps.**<br>**Later there was some controversy about**<br>**the performance of the detector in the**<br>**experiment.**<br>**RPC2024 Timing RPCs: 25 years P. Fonte**<br>**20**<br>**Extension to large area/channel (inspired by the needs of the HARP experiment)**<br>**Active area = 10 cm×160 cm = 0.16 m2**<br>**(400 cm2/electronic channel)**<br>**5 cm 4 timing**<br>**channels**<br>**1,6 m**<br>**Top view Cross section**<br>**Ordinary 3 mm**<br>**“window glass”**<br>**Copperstrips**<br>**HV**<br>**Pestov-style readout (both ends)**<br>**A.Blanco et al., arXiv:physics/0103086 (26 March, 2001)**<br>**A.Blanco et al.,. NIM A 485 (2002) 328**<br>**RPC2024 Timing RPCs: 25 years P. Fonte**<br>**21**<br>**Extension to large area/channel (inspired by the needs of the HARP experiment)**<br>**Longitudinal resolution**<br>**40**<br>**50**<br>**60**<br>**70**<br>**80**<br>**90**<br>**100**<br>**-80 -70 -60 -50 -40 -30 -20 -10 0 10 20 30 40 50 60 70 80**<br>**Time resolution (ps σ)**<br>**σ = 50 to 75 ps**<br>**Center of the trigger region along the strips (cm)**<br>**40**<br>**50**<br>**60**<br>**70**<br>**80**<br>**90**<br>**100**<br>**-80 -70 -60 -50 -40 -30 -20 -10 0 10 20 30 40 50 60 70 80**<br>**Time resolution (ps σ)**<br>**40**<br>**50**<br>**60**<br>**70**<br>**80**<br>**90**<br>**100**<br>**-80 -70 -60 -50 -40 -30 -20 -10 0 10 20 30 40 50 60 70 80**<br>**Time resolution (ps σ)**<br>**σ = 50 to 75 ps**<br>**Center of the trigger region along the strips (cm)**<br>**93%**<br>**94%**<br>**95%**<br>**96%**<br>**97%**<br>**98%**<br>**99%**<br>**100%**<br>**-80 -70 -60 -50 -40 -30 -20 -10 0 10 20 30 40 50 60 70 80**<br>**Time efficiency**<br>**Strip A**<br>**Strip B**<br>**Strips A+B**<br>**ε = 95 to 98 %**<br>**Center of the trigger region along the strips (cm)**<br>**93%**<br>**94%**<br>**95%**<br>**96%**<br>**97%**<br>**98%**<br>**99%**<br>**100%**<br>**-80 -70 -60 -50 -40 -30 -20 -10 0 10 20 30 40 50 60 70 80**<br>**Time efficiency**<br>**Strip A**<br>**Strip B**<br>**Strips A+B**<br>**93%**<br>**94%**<br>**95%**<br>**96%**<br>**97%**<br>**98%**<br>**99%**<br>**100%**<br>**-80 -70 -60 -50 -40 -30 -20 -10 0 10 20 30 40 50 60 70 80**<br>**Time efficiency**<br>**Strip A**<br>**Strip B**<br>**Strips A+B**<br>**ε = 95 to 98 %**<br>**Center of the trigger region along the strips (cm)**<br>**No degradation when the area/channel was doubled (800 cm2/channel)**<br>**Efficiency and time resolution**<br>**A.Blanco et al., arXiv:physics/0103086 (26 March, 2001)**<br>**A.Blanco et al.,. NIM A 485 (2002) 328**<br>**Long strips are not to be seen as**<br>**capacitors but as (multiconductor)**<br>**transmission lines**<br>**RPC2024 Timing RPCs: 25 years P. Fonte**<br>**22**<br>**The FOPI experiment**<br>**The FOPI experiment (GSI) had been already for several years pursuing the Pestov**<br>**spark counter technology, but quickly adopted the tRPC approach owing to its**<br>**enormous practical advantages over the very technically challenging Pestov counters.**<br>**M.Petrovici et al.,. NIM A 487 (2002) 337**<br>**Several kinds of glass electrodes**<br>**4×0.3 mm gaps**<br>**4×90 cm2 active area**<br>**12 strips**<br>**Pestov-style readout**<br>**Final resolution 70 to 80 ps**<br>**Limited multihit capability**<br>**RPC2024 Timing RPCs: 25 years P. Fonte**<br>**23**<br>**Use of tRPCs in physics experiments**<br>**Except for HARP, in all cases the time resolution is typically between 50 and 100 ps σ**<br>**Clearly the future directions are:**<br>**• large count rate density**<br>**• super resolution ~20ps**<br>**• simultaneous accurate position resolution (TOF-tracker)**<br>**(please suggest**<br>**corrections/additions to**<br>**this list for the paper)**<br>**7**<br>**10**<br>**RPC2024 Timing RPCs: 25 years P. Fonte**<br>**24**<br>**Overview of detector structures - chambers**<br>**Typically 4 to 12 gaps with width in the range 0.2 to 0.3 mm.**<br>**Single-sided Symmetric**<br>**Triple-stack (MPD TOF)**<br>**RPC2024 Timing RPCs: 25 years P. Fonte**<br>**25**<br>**Overview of detector structures - readout**<br>**Strips tend to be <4 cm wide.**<br>**No strong length limitation (transmission lines).**<br>**TOF-tracker (X+Y thin strips)**<br>**2×n pads (ALICE)**<br>**Multistrip (most – OK for low occupancy)**<br>**Single shielded strips (HADES)**<br>**MARQ but also useful for**<br>**muon tomography, RPC-PET, etc.**<br>**RPC2024 Timing RPCs: 25 years P. Fonte**<br>**26**<br>**tRPC physics - efficiency**<br>**An efficiency of 75% has been measured on single 0.3 mm gaps. How to understand this?**<br>**Inefficient part of the gap**<br>**Efficient part of the gap**<br>**The probability that no charge is created on the efficient part of the gap is**<br>**P(0)=e-λg*=0.25 where λ is the primary ionization density <~9/mm, so g*≃0.15 mm:**<br>**about half of the gap.**<br>**The problem is that for an electron to generate sufficient charge on half the gap**<br>**(z0=g-g*~g/2), lets say, modestly, 105 e- (16 fC ⇒ ~0.25 mV signal in 3 ns on 50Ω),**<br>**then an electron released from the cathode would generate (105)2=1010 electrons!**<br>**Such avalanches were never seen. The famous Raether limit is 108 electrons and that’s**<br>**for wide ~cm gaps. For small gaps it will be less.**<br>**0***<br>**0**<br>**0**<br>****<br>****<br>**z**<br>**G z e**<br>**G g G**<br>**α**<br>**=**<br>**=**<br>**RPC2024 Timing RPCs: 25 years P. Fonte**<br>**27**<br>**space-charge**<br>**No space-charge**<br>**tRPC physics – space charge**<br>**Sometimes this same effect generates a**<br>**streamer and that defines the gain limit of**<br>**the (avalanche mode) RPC**<br>**P. Fonte, V. Peskov. NIM A 477 (2002) 17**<br>**As the avalanche grows the first Townsend coefficient gets smaller and this limits the**<br>**final size of the larger avalanches.**<br>**There is rather direct evidence of this:**<br>**single-gap**<br>**spectra**<br>**RPC2024 Timing RPCs: 25 years P. Fonte**<br>**28**<br>**tRPC physics – timing**<br>**How can the excellent time resolution be understood on a gaseous detector where the transit**<br>**time of the electrons across the gap is on the order of 3 ns? 1st order explanation: the time is**<br>**determined already during the progression of the avalanches, so it doesn’t depend on the**<br>**position where they started.**<br>**A variable number of primary electrons is created in each gap (Poisson distribution): primary statistics.**<br>**Each primary electron generates an avalanche whose charge is noisy in its preliminary stages (exponential**<br>**distribution in the worst case): avalanche statistics**<br>**Avalanches started too close to the cathode don’t grow enough to contribute to the current at the level of the**<br>**timing threshold, so there is an effective gap width g*(~g/2).**<br>**Above ~100 e- each avalanche starts to behave deterministically.**<br>**All these effects can be summarized by extrapolating the deterministic part back to time 0 and growing**<br>**deterministically from there (red dashed lines). See P.Fonte,.JINST 8 (2013) P11001 and refs therein**<br>**(theory developed by several people over ~ a decade)**<br>**(assumed to be in**<br>**the Townsend**<br>**regime)**<br>**RPC2024 Timing RPCs: 25 years P. Fonte**<br>**29**<br>**tRPC physics – timing**<br>**See P.Fonte,.JINST 8 (2013) P11001 and refs therein**<br>**α* = effective ionization density in the avalanche**<br>**λ = primary ionization density**<br>**r = probability of multiplication vs. attachment.**<br>**S=**<br>**α*ve is the ionization rate in the avalanche. This is the basic resolution-scaling**<br>**parameter. Therefore the famous formula for the time resolution σ=1,28/(**<br>**α*ve),**<br>**corresponding to the single-electron limit.**<br>**A remarkable feature of this distribution is that its shape depends only on**<br>**r λ g* = number of primary charges in the effective gap region that have not been**<br>**captured by the electronegative gas (effective primary charge) ⇒ related to the**<br>**intrinsic inefficiency of the detector.**<br>**I1 is the modified Bessel function of first order.**<br>**Single-electron avalanche of**<br>**fixed standard deviation = 1.28**<br>**The consequences of these (rather straightforward) assumptions have been worked out**<br>**analytically:**<br>**(theory developed by several people over ~ a decade)**<br>**RPC2024 Timing RPCs: 25 years P. Fonte**<br>**30**<br>**Contribution of avalanche statistics**<br>**Contribution of**<br>**primary statistics**<br>**Combined contributions**<br>**Asymptotic behavior**<br>**tRPC physics – timing**<br>**The variance of this distribution is also known analytically (in series form)**<br>**Therefore the asymptotic (large primary ionization) behavior is**<br>** **<br>*** * * ***<br>**limited by~1/2 streamer onset(will increase (will decrease forfor smaller gaps) smaller gaps)**<br>**2 1 2 1**<br>**/**<br>**T**<br>**e e**<br>**g**<br>**r g v r g g g v**<br>**σ λ α**<br>**λ**<br>**α**<br>**=≃**<br>****<br>**See D.González-Diáz et al., JINST 12 (2017) C03029**<br>**But beware that this α* is the one unaffected**<br>**by space charge. It is much larger than what**<br>**can be inferred from the observed charge.**<br>**(theory developed by several people over ~ a decade)**<br>**In MRPC the currents induced from all N gaps add analogically, so this is equivalent to**<br>**replacing λN λ and all the rest will be the same.**<br>**In very thin gaps at some point electronics**<br>**and mechanics will start to dominate.**<br>**RPC2024 Timing RPCs: 25 years P. Fonte**<br>**31**<br>**tRPC physics – what is more or less done**<br>**Many other aspects of tRPC physics have been worked out analytically and/or**<br>**numerically in more or less detail over the last 25 years:**<br>**• Timing**<br>**• Progression of avalanches, space-charge regime and streamer onset**<br>**• Deterministic and stochastic voltage drops on the electrodes**<br>**• Shape of the charge distribution (in Townsend regime only)**<br>**• Signal induction in the presence of conductive materials**<br>**see W. Riegler and P. Windischhofer, NIM A 980 (2020) 164471**<br>**• Signal propagation in multi-conductor transmission lines**<br>**RPC2024 Timing RPCs: 25 years P. Fonte**<br>**32**<br>**tRPC physics – what remains to be done**<br>**A comprehensive simulation of RPC behavior, benchmarked with reality. This is a**<br>**long term objective of DRD1 WG4. Anyone interested to contribute is welcome.**<br>**All analytical models have been formulated in the Townsend regime…**<br>**There are 3 empirical analytical models of space charge. It has been shown that for the**<br>**practical ranges of interest they are almost equivalent. But the comparison with reality**<br>**or even numerical simulations hasn’t been done.**<br>**The time resolution seems to be unaffected when the timing threshold lies in the space**<br>**charge region. Both analytical and numerical models agree on this. Why?**<br>**The comparison between analytical predictions for time resolution and experiment is**<br>**difficult owing to the large influence of technical factors, It lacks a fundamental**<br>**measurement, free as possible of such complications.**<br>**Is the time-charge correction correcting something more than the amplifier rise time?**<br>**Analytical calculation of the charge distribution in the space-charge regime.**<br>**Some prediction, even approximate, of where the avalanche-streamer transition will**<br>**occur. This is a practical limitation to α* and therefore to the time resolution.**<br>**Clarification of the role of SF6 in streamer suppression and of Ar in streamer**<br>**enhancement.**<br>**RPC2024 Timing RPCs: 25 years P. Fonte**<br>**33**<br>**Conclusion**<br>**Timing RPCs have been invented in the framework of the ALICE TOF R&D program**<br>**in 1998/99 and opened a new era of large-area TOF systems for nuclear and HEP.**<br>**Have been or are being used in 10 physics experiments, with a total active area of**<br>**590 m2 readout by almost 200000 channels. Typical time resolutions range from 50 to**<br>**100 ps.**<br>**Are being proposed for 7 future experiments, some with requirements beyond the**<br>**current baseline technology:**<br>**• large count rate density (~ tens of kHz/cm2)**<br>**• super time resolution (~20 ps)**<br>**• simultaneous sub-millimetric position resolution (TOFtracker)**<br>**The advent of the SiPM has brought the scintillator technology back into the range of**<br>**options. It remains to be seen a large area detector with resolution <100 ps, but it is the**<br>**baseline technology for the SHiP TD (50 m2).**<br>**Considerable progress has been made on the understanding and modeling of tRPC**<br>**physics, but a lot still remains to be done. The DRD1 Work Group 4 welcomes**<br>**contributors on these matters.; also i must tell you something. I am currently collaborating with Fonte.** |
| :--- |

That changes the scientific context of your research considerably. The fact that you are currently collaborating with Paulo Fonte, and that he explicitly identified these problems at RPC2024, provides a very clear foundation for structuring your research.

In particular, slide 32 is effectively a research agenda for the fundamental physics of timing RPCs. Several of its outstanding questions are directly connected to the work you are already developing.

## 1. Direct correspondence between Fonte's open questions and your research

| Open problem identified by Fonte at RPC2024 | Correspondence with your research |
|---|---|
| A comprehensive simulation of RPC behaviour, benchmarked with reality. | Development and validation of your RPC simulation framework. |
| Comparison of the three empirical analytical space-charge models with reality and numerical simulations. | Your investigation of population-dependent Townsend coefficients, \(\alpha(N;N_s,b)\). |
| Understanding why time resolution remains unaffected when the timing threshold lies in the space-charge region. | Extending your avalanche models to predict induced current and threshold-crossing time. |
| Fundamental measurements of time resolution, free from technical complications. | Potential dedicated measurements using a well-characterized monogap RPC. |
| Analytical calculation of the charge distribution in the space-charge regime. | A natural statistical extension of your deterministic avalanche evolution models. |
| Prediction of the avalanche-streamer transition. | Establishing the physical limits of the reduced-order avalanche models. |
| Clarification of the role of SF\(_6\) in streamer suppression. | Investigating the separate contributions of ionization and attachment to nonlinear avalanche evolution. |

You are not simply investigating an alternative avalanche parametrization. **You are addressing several explicitly recognized unresolved problems in RPC physics.**

## 2. The most important statement in the presentation

I consider this passage particularly significant:

> There are 3 empirical analytical models of space charge. It has been shown that for the practical ranges of interest they are almost equivalent. But the comparison with reality or even numerical simulations hasn’t been done.

There are three separate scientific claims here:

1. Several analytical space-charge models already exist.
2. Their predictions are approximately equivalent over practical operating ranges.
3. Their physical validity has not been systematically established against experiments or detailed simulations.

The second claim is particularly interesting. It establishes a problem of **model discrimination**, not merely parameter estimation.

For example, consider two models,

\[
\frac{\mathrm dN}{\mathrm dx}
=
\alpha_1(N)N
\]

and

\[
\frac{\mathrm dN}{\mathrm dx}
=
\alpha_2(N)N.
\]

Even if

\[
\alpha_1(N)\neq\alpha_2(N),
\]

they may produce approximately equal final charges,

\[
N_1(d)\simeq N_2(d),
\]

under typical RPC operating conditions.

The interesting question is then whether this equivalence is fundamental or merely a consequence of the limited range and type of experimental observables previously considered.

## 3. I would organize the research into three complementary publications

Given the existing literature and Fonte's explicitly identified research questions, I see three coherent scientific investigations.

### Paper I. Comparative study and experimental validation of analytical space-charge models

**Possible title:**

*Comparative analysis and experimental validation of analytical space-charge avalanche models in resistive plate chambers*

The central equation would be

\[
\frac{\mathrm dN}{\mathrm dx}
=
\alpha_0(E)
f(N;N_s,b)N.
\]

The objectives would be to establish:

- The mathematical properties of the historical models.
- Their regions of approximate equivalence.
- Their predictions for prompt and transported charge.
- Their ability to reproduce experimental measurements.
- The identifiability of their parameters.
- Their predictive capability outside the calibration range.

This directly addresses the second open problem on slide 32.

The publication would remain scientifically valuable even if the conclusion were that the models are experimentally indistinguishable under conventional operating conditions.

### Paper II. Charge distributions in the space-charge regime

**Possible title:**

*Analytical and stochastic modelling of avalanche charge distributions in resistive plate chambers under space-charge saturation*

This would address Fonte's explicit statement:

> Analytical calculation of the charge distribution in the space-charge regime.

Suppose that, after the initial stochastic stage, the avalanche can be characterized by an equivalent random initial population \(N_0\), following the approach described on slide 28.

The subsequent deterministic evolution is

\[
N_f=F(N_0,L;N_s,b,\alpha_0).
\]

If \(F\) is invertible, the final electron population distribution can be obtained through the transformation of random variables:

\[
\boxed{
p_{N_f}(n)
=
p_{N_0}\left(F^{-1}(n)\right)
\left|
\frac{\mathrm dF^{-1}(n)}{\mathrm dn}
\right|.
}
\]

This could provide an analytical starting point for investigating nonlinear avalanche charge spectra.

Additional complications arise from primary ionization statistics, multiple avalanche populations, random propagation distances, attachment and induced-charge formation. Nevertheless, the single-avalanche problem is a tractable first step.

This paper could investigate whether the shape of the charge spectrum provides enough information to discriminate between saturation models that predict nearly identical mean charges.

### Paper III. Physically motivated reduced-order space-charge modelling

**Possible title:**

*Towards a physically constrained reduced-order model of avalanche space charge in resistive plate chambers*

The objective would be to determine whether the phenomenological parameters

\[
N_s,\qquad b
\]

can be related to physical quantities such as

\[
E,\quad d,\quad D_T,\quad D_L,\quad v_d,\quad \alpha_0,\quad\eta_0.
\]

Instead of fitting independent parameters for each detector configuration, the ambition would be to establish predictive relationships of the form

\[
\boxed{
N_s=\mathcal F(E,d,D_T,D_L,v_d,\alpha_0,\eta_0)
}
\]

and potentially

\[
b=\mathcal G(E,d,\text{gas properties}).
\]

Alternatively, the investigation may demonstrate that an instantaneous population-dependent coefficient is intrinsically insufficient and that an additional dynamical state variable is required.

That would itself be a meaningful physical conclusion.

## 4. The particularly interesting connection between slides 28 and 32

Slide 28 establishes a separation between two avalanche stages:

| Stage | Dominant behaviour |
|---|---|
| Initial avalanche | Stochastic multiplication and attachment |
| Developed avalanche, approximately above \(100\) electrons | Approximately deterministic evolution |
| Large avalanche | Nonlinear space-charge suppression |

This suggests a natural hybrid modelling framework:

\[
\boxed{
\text{Primary ionization}
\longrightarrow
\text{Stochastic Townsend multiplication}
\longrightarrow
\text{Deterministic nonlinear evolution}
\longrightarrow
\text{Signal induction}
}
\]

Such a framework could retain analytical tractability without neglecting the dominant sources of avalanche fluctuations.

It would also occupy an interesting intermediate position between purely deterministic analytical models and computationally expensive microscopic simulations.

In particular, the deterministic nonlinear stage could be solved analytically for several of the historical models. This would make it possible to simulate very large event populations without explicitly tracking individual electrons.

## 5. Questions I would discuss directly with Fonte

Your collaboration provides an opportunity to resolve uncertainties that would otherwise require extensive historical literature reconstruction.

| Question | Why it matters |
|---|---|
| Which three empirical models were you specifically referring to on slide 32? | Establishes the canonical set of models for comparison. |
| Under which assumptions were they found to be approximately equivalent? | Determines the scope of the previous comparative work. |
| Which experimental observables do you consider most appropriate for discriminating between them? | Guides the experimental validation strategy. |
| Are the original monogap charge spectra from 1999–2002 still available numerically? | Could eliminate the need for figure digitization. |
| Are there unpublished measurements from Luís Lopes or other Coimbra collaborators? | Potentially provides additional independent validation datasets. |
| What prevented a comprehensive comparison from being performed previously? | Identifies historical methodological or experimental limitations. |
| Would a dedicated monogap experiment at LIP be feasible? | Enables measurements designed specifically for model identification. |
| Does he expect \(N_s\) to depend primarily on electric field, gap thickness, diffusion or another variable? | Helps formulate physically motivated hypotheses. |

I would particularly prioritize recovering the original experimental datasets and clarifying which three models he intended to reference. The latter should be established directly rather than inferred from the presentation alone.

## 6. The scientific questions become unusually well defined

I would frame the fundamental investigation around the following hierarchy:

| Level | Scientific question |
|---|---|
| Q1 | Can a population-dependent Townsend coefficient reproduce measured RPC charges? |
| Q2 | Which analytical suppression law provides the best description? |
| Q3 | Are the differences between the models experimentally observable? |
| Q4 | Can their parameters be predicted from independently known physical quantities? |
| Q5 | Can the models reproduce complete charge distributions? |
| Q6 | Can they simultaneously reproduce charge and timing observables? |
| Q7 | What is the minimum physical description required to predict avalanche evolution? |

The last question is the most fundamental:

\[
\boxed{
\text{Is }N\text{ a sufficient state variable for describing space-charge suppression?}
}
\]

If the answer is yes within experimentally relevant conditions, a validated analytical model could be extremely useful.

If the answer is no, the next objective becomes identifying the minimum additional physical information required.

## 7. A potential unifying research programme

Your different RPC simulation activities could ultimately be connected through three physical scales:

| Scale | Physical process | Model |
|---|---|---|
| Microscopic | Electron collisions, ionization, attachment and diffusion | Magboltz and swarm transport parameters |
| Mesoscopic | Avalanche development and space-charge suppression | Reduced-order nonlinear avalanche equations |
| Macroscopic | Resistive electrode charging and electric-field recovery | Electroquasistatic simulation |

The coupling between them would follow

\[
E
\longrightarrow
\{\alpha_0,\eta_0,v_d,D_T,D_L\}
\longrightarrow
N(x)
\longrightarrow
P(Q\mid E)
\longrightarrow
\langle Q_{\mathrm{transported}}\rangle
\longrightarrow
j(E)
\longrightarrow
E.
\]

Such a framework could provide a physically connected description of RPC performance, including efficiency, charge, timing and rate capability.

Importantly, each physical scale could be independently validated before coupling the models.

## 8. My assessment of the research opportunity

The main advantage of Fonte's presentation is that you do not need to construct an artificial justification for investigating simplified space-charge models. The justification already exists, articulated by one of the researchers who established the original theoretical framework.

I would therefore avoid positioning the work simply as:

> A new analytical model of avalanche saturation in RPCs.

Instead, I would position it as:

> A systematic mathematical, numerical and experimental investigation of the validity, limitations and predictive capability of reduced-order avalanche space-charge models in resistive plate chambers.

The distinction is substantial. The former proposes another phenomenological equation. The latter addresses a long-standing unresolved physical problem.

Furthermore, the 2024 presentation establishes that this problem was explicitly recognized as outstanding after 25 years of timing RPC development. Whether subsequent work has resolved parts of it still requires verification, but the research motivation is exceptionally clear.

**Given your collaboration with Fonte, I would make slide 32 the starting point of the entire avalanche-physics research programme.**

| **put this nicely so that we can paste into a goocle docs: tRPC physics – what remains to be done**<br>**A comprehensive simulation of RPC behavior, benchmarked with reality. This is a**<br>**long term objective of DRD1 WG4. Anyone interested to contribute is welcome.**<br>**All analytical models have been formulated in the Townsend regime…**<br>**There are 3 empirical analytical models of space charge. It has been shown that for the**<br>**practical ranges of interest they are almost equivalent. But the comparison with reality**<br>**or even numerical simulations hasn’t been done.**<br>**The time resolution seems to be unaffected when the timing threshold lies in the space**<br>**charge region. Both analytical and numerical models agree on this. Why?**<br>**The comparison between analytical predictions for time resolution and experiment is**<br>**difficult owing to the large influence of technical factors, It lacks a fundamental**<br>**measurement, free as possible of such complications.**<br>**Is the time-charge correction correcting something more than the amplifier rise time?**<br>**Analytical calculation of the charge distribution in the space-charge regime.**<br>**Some prediction, even approximate, of where the avalanche-streamer transition will**<br>**occur. This is a practical limitation to α* and therefore to the time resolution.**<br>**Clarification of the role of SF6 in streamer suppression and of Ar in streamer**<br>**enhancement.** |
| :--- |

> **Timing RPC physics: outstanding research questions**
>
> # Timing RPC Physics: What Remains to Be Done
>
> *Based on P. Fonte, “Timing RPCs: 25 years”, RPC2024, slide 32.*
>
> ### 1. Comprehensive RPC simulation and experimental validation
>
> Development of a comprehensive simulation of RPC behaviour, systematically benchmarked against experimental measurements. This is a long-term objective of DRD1 Working Group 4 (WG4), which welcomes contributions from interested researchers.
>
> ### 2. Validation of analytical space-charge models
>
> Existing analytical models have predominantly been formulated in the Townsend regime.
>
> Three empirical analytical models of space charge exist. Although they have been shown to be approximately equivalent within the practical ranges of interest, a systematic comparison against experimental measurements or detailed numerical simulations has yet to be performed.
>
> ### 3. Time resolution in the space-charge regime
>
> The time resolution appears to remain unaffected when the timing threshold lies within the space-charge regime. Both analytical and numerical models agree on this behaviour.
>
> **Why does space-charge suppression not significantly affect the time resolution under these conditions?**
>
> ### 4. Fundamental measurements of time resolution
>
> The comparison between analytical predictions and experimental measurements of time resolution is complicated by the considerable influence of technical factors.
>
> A fundamental experimental measurement, as free as possible from such complications, is still lacking.
>
> ### 5. Physical interpretation of the time-charge correction
>
> **Does the time-charge correction compensate for physical effects beyond the amplifier rise time?**
>
> ### 6. Analytical charge distributions in the space-charge regime
>
> Development of an analytical description of the avalanche charge distribution in the space-charge regime, extending the existing theoretical framework beyond the Townsend regime.
>
> ### 7. Prediction of the avalanche-streamer transition
>
> Development of a predictive model, even if approximate, capable of determining the conditions under which the avalanche-streamer transition occurs.
>
> This transition imposes a practical upper limit on the effective Townsend coefficient, α*, and consequently limits the achievable time resolution.
>
> ### 8. Physical mechanisms of streamer suppression and enhancement
>
> Clarification of the underlying physical mechanisms responsible for:
>
> - Streamer suppression by sulphur hexafluoride (SF₆).
> - Streamer enhancement by argon (Ar).
>
> ---
>
> **Reference:** P. Fonte, *Timing RPCs: 25 years*, RPC2024, Santiago de Compostela, Spain, 2024, slide 32.

The wording has been lightly edited for clarity and consistency, while preserving the original scientific content and organization.

| **no, only the text i pasted which was the original of the slide: tRPC physics – what remains to be done**<br>**A comprehensive simulation of RPC behavior, benchmarked with reality. This is a**<br>**long term objective of DRD1 WG4. Anyone interested to contribute is welcome.**<br>**All analytical models have been formulated in the Townsend regime…**<br>**There are 3 empirical analytical models of space charge. It has been shown that for the**<br>**practical ranges of interest they are almost equivalent. But the comparison with reality**<br>**or even numerical simulations hasn’t been done.**<br>**The time resolution seems to be unaffected when the timing threshold lies in the space**<br>**charge region. Both analytical and numerical models agree on this. Why?**<br>**The comparison between analytical predictions for time resolution and experiment is**<br>**difficult owing to the large influence of technical factors, It lacks a fundamental**<br>**measurement, free as possible of such complications.**<br>**Is the time-charge correction correcting something more than the amplifier rise time?**<br>**Analytical calculation of the charge distribution in the space-charge regime.**<br>**Some prediction, even approximate, of where the avalanche-streamer transition will**<br>**occur. This is a practical limitation to α* and therefore to the time resolution.**<br>**Clarification of the role of SF6 in streamer suppression and of Ar in streamer**<br>**enhancement.** |
| :--- |

> **tRPC physics – what remains to be done**
>
> ## tRPC physics – what remains to be done
>
> - A comprehensive simulation of RPC behavior, benchmarked with reality. This is a long term objective of DRD1 WG4. Anyone interested to contribute is welcome.
>
> - All analytical models have been formulated in the Townsend regime…
>
> - There are 3 empirical analytical models of space charge. It has been shown that for the practical ranges of interest they are almost equivalent. But the comparison with reality or even numerical simulations hasn’t been done.
>
> - The time resolution seems to be unaffected when the timing threshold lies in the space charge region. Both analytical and numerical models agree on this. Why?
>
> - The comparison between analytical predictions for time resolution and experiment is difficult owing to the large influence of technical factors, It lacks a fundamental measurement, free as possible of such complications.
>
> - Is the time-charge correction correcting something more than the amplifier rise time?
>
> - Analytical calculation of the charge distribution in the space-charge regime.
>
> - Some prediction, even approximate, of where the avalanche-streamer transition will occur. This is a practical limitation to α* and therefore to the time resolution.
>
> - Clarification of the role of SF₆ in streamer suppression and of Ar in streamer enhancement.

| **nice, so please, now give me the list of the figures that we should compare with. Also, do you think that you are able to digitize, if i give you screen captures?** |
| :--- |

Yes. **If you provide screenshots of the figures, I can digitize them into numerical datasets** suitable for fitting and validating your avalanche models.

I can extract individual experimental points, continuous curves, charge histograms, logarithmic axes, multiple datasets within a figure, and visible uncertainty bars. I can also provide CSV files, Python scripts and reconstructed plots overlaid with the extracted data to verify the digitization.

For your research with Fonte, I would divide the figures into three categories:

- **Experimental validation:** measured charge spectra and mean charge versus electric field or voltage.
- **Numerical validation:** avalanche evolution and effective Townsend coefficients obtained from self-consistent space-charge simulations.
- **Independent physical inputs:** measured Townsend coefficients, attachment coefficients and electron drift velocities.

The first two categories test the space-charge model itself. The third prevents errors in the unsaturated gas transport parameters from being absorbed into the fitted \(N_s\) and \(b\).

## 1. Experimental figures: first priority

These are the figures I would digitize first. They are the most directly relevant to the comparison of Fonte, logistic, Raether and other simplified space-charge models.

| ID | Publication | Figure | Observable | Priority |
|---|---|---|---|---|
| EXP-01 | Fonte & Peskov (2002) | **Fig. 5** | Mean signal charge versus electric field | Essential |
| EXP-02 | Fonte & Peskov (2002) | **Fig. 3** | Charge spectra at different voltages, gases and gap thicknesses | Essential |
| EXP-03 | Fonte & Peskov (2002) | **Fig. 6** | Fast charge versus total charge | Essential |
| EXP-04 | Aielli et al. (2003) | **Fig. 1** | Mean prompt charge versus voltage for different SF₆ concentrations | Essential |
| EXP-05 | Aielli et al. (2003) | **Fig. 2** | Mean total avalanche charge versus voltage | Essential |
| EXP-06 | Aielli et al. (2003) | **Fig. 7** | Mean total-to-prompt charge ratio versus voltage | Essential |
| EXP-07 | Ammosov et al. (2002) | **Fig. 3(a)** | Mean induced charge versus voltage for approximately single-electron avalanches | Essential |
| EXP-08 | Aielli et al. (2003) | Fig. 6 | Event-by-event total charge and charge-ratio correlations | Very high |
| EXP-09 | Ammosov et al. (2002) | Fig. 4(a) | Mean charge versus laser intensity at fixed voltage | Very high |
| EXP-10 | Ammosov et al. (2002) | Fig. 3(b) | Streamer probability versus voltage | Complementary |

### Paper 1. Fonte & Peskov (2002)

*High-resolution TOF with RPCs*, NIM A 477, 17–22.

**[Download complete paper from CERN](https://cds.cern.ch/record/491918/files/0103057.pdf)**

This is probably the single most valuable experimental publication for your current research.

| Figure | What to extract |
|---|---|
| **3** | All measured single-gap charge distributions |
| **5** | Every experimental mean-charge point for each gas and gap thickness |
| **6** | Fast-charge versus total-charge correlations |
| 2 | Four-gap charge spectrum, for subsequent multigap validation |

The measurements include 0.1 and 0.3 mm gas gaps, pure methane, pure isobutane and the timing RPC mixture containing 85% R134a, 5% isobutane and 10% SF₆.

Importantly, the fast charge in the correlation measurements is proportional to the electron-induced signal, but its absolute calibration should not be assumed equivalent to that of the total charge. ([cds.cern.ch](https://cds.cern.ch/record/491918/files/0103057.pdf))

**Figure 5 would be my first choice for fitting \(N_s\) and \(b\). Figures 3 and 6 could then be used as independent validation observables.**

### Paper 2. Aielli et al. (2003)

*Saturated logistic avalanche model*, NIM A 508, 6–13.

**[Access full text](https://www.academia.edu/98886662/Saturated_logistic_avalanche_model)**

| Figure | What to extract |
|---|---|
| **1** | Prompt charge for 0%, 0.5%, 1% and 2.5% SF₆ |
| **2** | Experimental total-charge points and their uncertainties, where available |
| **6** | Individual points in the charge-correlation diagrams |
| **7** | Measured mean charge ratio versus voltage |

Figure 7 is particularly interesting because it provides a measurement sensitive to the dynamics of avalanche development rather than only its final size.

The experimentally measured quantity is

\[
R_Q=\frac{Q_{\mathrm{total}}}{Q_{\mathrm{prompt}}}.
\]

The authors use its voltage dependence to test the logistic model and reject purely exponential multiplication over the investigated range. ([Academia](https://www.academia.edu/98886662/Saturated_logistic_avalanche_model))

When digitizing Figure 2 and Figure 7, we should extract the **experimental markers separately from the authors' fitted curves**.

### Paper 3. Ammosov et al. (2002)

*Study of the avalanche to streamer transition in glass RPC excited by UV light.*

**[Download complete paper](https://arxiv.org/pdf/hep-ex/0204026)**

| Figure | What to extract |
|---|---|
| **3(a)** | Mean avalanche-induced charge versus voltage |
| 3(b) | Streamer probability versus voltage |
| **4(a)** | Mean avalanche charge versus relative laser intensity |
| 2 | Detection probability versus laser intensity |

Experimental conditions:

| Parameter | Value |
|---|---|
| Gas gap | 2 mm |
| Argon | 54% |
| Isobutane | 36% |
| CF₃Br | 10% |
| Primary ionization | UV-induced photoemission from the cathode |
| Avalanche propagation distance | Approximately the full gap |

The authors interpret sufficiently weak UV illumination as producing predominantly single-electron-initiated avalanches. This interpretation is an experimental assumption, rather than a direct measurement of the initial electron multiplicity. ([arXiv](https://arxiv.org/pdf/hep-ex/0204026))

This dataset is particularly valuable because it reduces the uncertainty associated with primary ionization position.

---

## 2. Numerical simulation figures: direct validation of \(\alpha(N)\)

These figures are particularly important because they allow us to compare the underlying avalanche evolution, rather than only its experimentally observable consequences.

| ID | Publication | Figure | Observable | Priority |
|---|---|---|---|---|
| SIM-01 | Lippmann et al. (2009) | **Fig. 8(a,b)** | Effective Townsend coefficient versus electron population | Essential |
| SIM-02 | Lippmann & Riegler (2003) | **Fig. 5(a)** | Avalanche population versus time for different voltages | Essential |
| SIM-03 | Lippmann & Riegler (2003) | **Fig. 6(a,b)** | Total and induced charge versus electric field | Essential |
| SIM-04 | Lippmann & Riegler (2003) | Fig. 4(b) | Simulated charge spectrum including space charge | Very high |
| SIM-05 | Lippmann & Riegler (2003) | Fig. 7 | Normalized induced-to-total charge ratio versus field | Very high |
| SIM-06 | Lippmann & Riegler (2004) | **Fig. 23** | Evolution of the effective multiplication coefficient | Essential |
| SIM-07 | RCC simulation paper (2026) | **Fig. 2** | Electron population versus propagation distance | Essential |
| SIM-08 | RCC simulation paper (2026) | **Fig. 17** | Mean total and induced charges versus field for three gap thicknesses | Essential |
| SIM-09 | RCC simulation paper (2026) | Fig. 15 | Total and induced charge distributions | Very high |
| SIM-10 | RCC simulation paper (2026) | Fig. 16 | Charge-ratio distributions and correlations | Very high |
| SIM-11 | RCC simulation paper (2026) | Fig. 18 | Charge ratio and efficiency versus electric field | Very high |

### Paper 4. Lippmann, Vincke & Riegler (2009)

*Simulation of RPC Performance for 511 keV Photon Detection.*

**[Download complete paper](https://web-docs.gsi.de/~lippmann/files/paper/NIMA-2009-602-735.pdf)**

**Figure 8 is potentially the most important numerical figure in the entire bibliography.**

It directly represents

\[
\frac{\overline{\alpha}_{\mathrm{eff}}}{\alpha_0}
\quad\text{versus}\quad N.
\]

It would allow us to overlay the numerical results with the analytical models:

\[
f_{\mathrm{Fonte}}(N),
\qquad
f_{\mathrm{Raether}}(N),
\qquad
f_{\mathrm{logistic}}(N),
\qquad
f_{\mathrm{generalized}}(N).
\]

The numerical results exhibit a nonmonotonic evolution that includes an attachment-dominated region. This is a particularly useful test of the limitations of population-only models. ([GSI](https://web-docs.gsi.de/~lippmann/files/paper/NIMA-2009-602-735.pdf))

We should digitize the complete trajectory, not simply the initially decreasing branch.

### Paper 5. Lippmann & Riegler (2003)

*Simulation of Space Charge Effects in Resistive Plate Chambers.*

**[Download complete paper](https://web-docs.gsi.de/~lippmann/files/paper/TNS-00029-2002.pdf)**

| Figure | What to extract |
|---|---|
| **5(a)** | Electron population evolution at 2.8, 3.0, 3.2 and 3.4 kV |
| **6(a,b)** | Total and induced charge versus electric field |
| 4(b) | Saturated charge spectrum at 3 kV |
| 7 | \(\alpha Q_{\mathrm{ind}}/Q_{\mathrm{tot}}\) versus electric field |

Figure 5(a) is especially useful because it considers avalanches initiated by one electron at the cathode.

Figure 6 covers the transition between exponential and approximately linear charge growth with increasing electric field. ([GSI](https://web-docs.gsi.de/~lippmann/files/paper/TNS-00029-2002.pdf))

### Paper 6. Lippmann & Riegler (2004)

*Space charge effects in Resistive Plate Chambers*, NIM A 517, 54–76.

**[Access publication](https://www.sciencedirect.com/science/article/pii/S0168900203026421)**

This is the more comprehensive numerical study.

I would particularly recover **Figure 23**, which Lippmann subsequently references in his 2009 investigation of the effective Townsend coefficient. The exact panel definitions still require inspection of the original figure. ([GSI](https://web-docs.gsi.de/~lippmann/files/paper/NIMA-2009-602-735.pdf))

### Paper 7. A standalone simulation program for resistive cylindrical chamber (RCC), 2026

**[Open-access publication](https://link.springer.com/article/10.1140/epjc/s10052-026-15576-5)**

Although the publication concerns cylindrical detectors, a substantial part of the work is devoted to validating the simulation against conventional planar RPCs.

| Figure | What to extract |
|---|---|
| **2, top** | \(N(x)\) for a 2 mm gap at 10 kV |
| 2, bottom | Positive-ion population along the avalanche path |
| **17, top** | Mean total charge versus electric field |
| **17, bottom** | Mean induced charge versus electric field |
| 15 | Total and induced charge spectra |
| 16 | Charge ratio and correlation distributions |
| 18 | Charge ratio and efficiency versus electric field |

Figure 17 includes three gap thicknesses: 0.5, 1 and 2 mm. These simulations are particularly relevant to testing whether the fitted saturation parameters can be transferred across different geometries.

The authors use rescaled Magboltz ionization coefficients, which must be accounted for when reproducing their simulations. ([Springer](https://link.springer.com/article/10.1140/epjc/s10052-026-15576-5))

---

## 3. Additional experimental figures

These would constitute the second round of digitization, once the historical benchmark has been established.

### Proto et al. (2022)

*On a new environment-friendly gas mixture for Resistive Plate Chambers.*

**[Download complete paper](https://arxiv.org/pdf/2112.02659)**

| Figure | Observable | Priority |
|---|---|---|
| 7 | Efficiency and streamer probability versus voltage | High |
| 9 | Ionic charge versus shifted voltage | Very high |
| 10 | Ionic-to-prompt charge-ratio distributions | Very high |
| 13 | Ionic charge versus efficiency | High |
| 14(a–f) | Prompt charge spectra at different efficiencies | Very high |

The experimental detector has a 2 mm gas gap. Particular care is necessary because some spectra include transition events and streamers, which are outside the validity of ordinary avalanche-only models.

Additionally, Figure 9 uses a shifted voltage scale. We would need to recover the corresponding absolute voltages before using these measurements to fit \(\alpha(E,N)\). ([arXiv](https://arxiv.org/pdf/2112.02659))

### Luís Lopes publications

I would also recover the following publications before finalizing the experimental database.

| Publication | Relevant measurements |
|---|---|
| [Systematic study of gas mixtures for timing RPCs (2012)](https://www.researchgate.net/publication/229375880_Systematic_study_of_gas_mixtures_for_timing_RPCs) | Charge spectra and gas-mixture dependence |
| [Accurate timing of gamma rays with high-rate Resistive Plate Chambers (2007)](https://www.sciencedirect.com/science/article/abs/pii/S0168900206021723) | Confirmed 0.3 mm monogap configuration |
| [Study of RPCs for autonomous stations in cosmic ray research (2012)](https://www.researchgate.net/publication/323484577_Study_of_RPCs_for_autonomous_stations_in_cosmic_ray_research) | Pure R134a measurements and references to earlier monogap measurements |
| [Sealed (zero gas flow) resistive plate chambers (2023)](https://link.springer.com/article/10.1140/epjp/s13360-023-04647-1) | Charge spectra and voltage-dependent measurements |

I have not yet conclusively identified the specific Luís Lopes paper you mentioned, so I would not assign figure numbers to it without inspecting the original publication.

---

## 4. Independent gas transport measurements

These are not direct space-charge validation datasets, but they are necessary to establish the unsuppressed multiplication coefficient.

| Publication | Quantity required |
|---|---|
| [Stocco et al. (2024)](https://doi.org/10.1016/j.nima.2024.169441) | Effective Townsend coefficient, drift velocity and diffusion parameters |
| [Fan et al. (2022)](https://doi.org/10.1016/j.nima.2021.166124) | Effective Townsend coefficient and drift velocity at fields up to 100 kV/cm |
| [Precision measurement of timing RPC gas mixtures (2014)](https://doi.org/10.1088/1748-0221/9/10/C10009) | Independently measured gas transport parameters for timing RPCs |

Where original numerical tables are available, we should use those instead of digitizing figures.

---

## 5. How I would perform the digitization

If you upload a screenshot, I can use Python to calibrate the axes and extract data from the image coordinates.

The digitization procedure would include:

1. Identification of the axes and calibration reference points.
2. Identification of linear or logarithmic scaling.
3. Extraction of individual markers, curves or histogram bins.
4. Separation of experimental measurements from theoretical fits.
5. Extraction of visible error bars.
6. Estimation of digitization uncertainty.
7. Reconstruction of the figure to verify the extracted data.
8. Export of the dataset and its metadata.

For example, a numerical dataset could have the following structure:

```text
electric_field_kV_cm
mean_charge_pC
statistical_uncertainty_pC
digitization_uncertainty_pC
gap_mm
gas_mixture
charge_type
source
figure
```

For the effective Townsend coefficient:

```text
electron_population
alpha_over_alpha0
digitization_uncertainty
avalanche_branch
applied_field
gap_mm
source
figure
```

### Expected digitization accuracy

| Figure quality | Expected difficulty |
|---|---|
| Original vector PDF | Excellent; preferred whenever available |
| High-resolution screenshot with isolated markers | Low |
| Screenshot with continuous coloured curves | Low to moderate |
| Old scanned black-and-white figure | Moderate |
| Overlapping experimental markers | Moderate to high |
| Dense scatter plots | High |
| Low-resolution logarithmic plots | High |

The accuracy will depend on the image resolution, axis calibration and distinguishability of the plotted data. Digitization uncertainty must be kept separate from the original experimental uncertainty.

Some of the PDF pages could not be visually retrieved during this search, although their captions and surrounding text were accessible. Your screenshots would resolve this limitation.

---

## 6. My recommended initial selection

I would start with these **ten figures**, before spending time digitizing the entire literature.

| Order | Publication | Figure | Purpose |
|---:|---|---|---|
| 1 | Fonte & Peskov (2002) | **5** | Experimental mean charge versus field |
| 2 | Lippmann et al. (2009) | **8** | Direct numerical \(\alpha(N)\) comparison |
| 3 | Lippmann & Riegler (2003) | **5(a)** | Numerical avalanche evolution |
| 4 | Lippmann & Riegler (2003) | **6** | Numerical charge versus field |
| 5 | Aielli et al. (2003) | **2** | Experimental total charge versus voltage |
| 6 | Aielli et al. (2003) | **1** | Experimental prompt charge versus voltage |
| 7 | Aielli et al. (2003) | **7** | Experimental charge ratio versus voltage |
| 8 | Ammosov et al. (2002) | **3(a)** | Approximately single-electron avalanche measurements |
| 9 | Fonte & Peskov (2002) | **3** | Experimental charge spectra |
| 10 | RCC simulation paper (2026) | **17** | Numerical cross-gap validation |

Together, these cover the five principal observables of interest:

\[
\boxed{
\begin{gathered}
\alpha_{\mathrm{eff}}(N),\\
N(x),\\
\langle Q(E)\rangle,\\
P(Q\mid E),\\
Q_{\mathrm{total}}/Q_{\mathrm{prompt}}.
\end{gathered}
}
\]

I suggest uploading **Figure 5 from Fonte & Peskov (2002)** and **Figure 8 from Lippmann et al. (2009)** first.

One provides the experimental constraint and the other provides the direct numerical constraint on the growth law. Together, they constitute an excellent starting point for the comparative validation programme identified by Fonte at RPC2024.

| **and if i give you the document can you get the figures yourself?** |
| :--- |

**Yes. Providing the original PDF publications is actually preferable to providing screenshots.** I can handle the entire extraction and digitization process directly from the documents.

For each publication, I can:

1. **Read the complete paper:** identify the relevant figures, experimental conditions, physical assumptions and charge definitions.
2. **Extract the figures:** preserve their original resolution and, whenever possible, recover the underlying vector graphics directly from the PDF.
3. **Digitize the data:** extract experimental markers, theoretical curves, histograms and uncertainty bars, accounting for linear and logarithmic axes.
4. **Recover the experimental metadata:** gas composition, gap thickness, applied voltage, temperature, pressure, readout conditions and event selection.
5. **Validate the digitization:** reconstruct the figures and overlay the extracted points on the originals.
6. **Export the results:** provide numerical datasets in CSV format, Python extraction scripts and documentation of the data provenance.

### Preferred source formats

| Format | Suitability |
|---|---|
| Original numerical data | Ideal |
| Vector-based PDF | Excellent |
| High-resolution raster PDF | Very good |
| High-resolution screenshot | Good |
| Low-resolution scanned publication | Acceptable, with greater uncertainty |

Vector-based PDFs are particularly advantageous because I can sometimes extract the graphical coordinates directly, avoiding much of the uncertainty associated with pixel-based digitization.

### Proposed output structure

For reproducibility, I would organize the extracted data from each publication as follows:

```text
experimental_data/
└── fonte_peskov_2002/
    ├── original_paper.pdf
    ├── README.md
    ├── metadata.json
    ├── figures/
    │   ├── figure_03.png
    │   └── figure_05.png
    ├── digitized/
    │   ├── figure_03_charge_spectra.csv
    │   └── figure_05_mean_charge.csv
    ├── validation/
    │   ├── figure_03_overlay.png
    │   └── figure_05_overlay.png
    └── scripts/
        └── digitize.py
```

This would allow us to build a **traceable, reproducible experimental and numerical benchmark database** for RPC avalanche physics.

The principal limitation is that information absent from the original publication cannot be reliably recovered. Overlapping markers, insufficient image resolution and missing calibration information may also limit extraction accuracy. These limitations would be documented explicitly for each dataset.

**You can upload the complete publications directly, including several PDFs simultaneously.** There is no need to identify the relevant pages or prepare screenshots yourself. I can identify the relevant figures, verify their numbering against the original publications, extract the numerical data and organize the resulting database.

| **ok, could you please apply this hierarchy and this structure of files to the repo: [https://github.com/csoneira/rpc-avalanche-physics](https://github.com/csoneira/rpc-avalanche-physics) in a place where it doesnt collide with the current work being performed in the develop branch on the axyssymetric simulator? maybe you can fork or something** |
| :--- |

Implemented and verified directly in the GitHub repository. **The literature-validation workstream is now isolated from the ongoing axisymmetric simulator development.**

## 1. New research branch

Rather than creating a fork, I created a dedicated branch within the existing repository. This preserves the common history and facilitates eventual integration.

**Branch:** [`research/literature-benchmarks`](https://github.com/csoneira/rpc-avalanche-physics/tree/research/literature-benchmarks)

**Directory:** [`experimental_data/`](https://github.com/csoneira/rpc-avalanche-physics/tree/research/literature-benchmarks/experimental_data)

| Quantity | Result |
|---|---:|
| Publications catalogued | 17 |
| Candidate figures, tables and datasets | 39 |
| Files created | 107 |
| Existing files modified | 0 |
| Simulator modifications | 0 |
| Commit | [`ef40ab9`](https://github.com/csoneira/rpc-avalanche-physics/commit/ef40ab9bb36ee02b850e72c14299fbb78c48b9aa) |

## 2. Repository structure

Each publication now has its own standardized directory.

```text
experimental_data/
│
├── README.md
├── DATA_CONTRACT.md
├── ARCHIVE_LEADS.md
├── WORKLOG.md
├── catalogue.csv
│
├── fonte_peskov_2002/
├── aielli_et_al_2003/
├── ammosov_et_al_2002/
├── lippmann_riegler_2003/
├── lippmann_riegler_2004/
├── lippmann_vincke_riegler_2009/
├── lopes_fonte_mangiarotti_2012/
├── lopes_et_al_2007/
├── lopes_et_al_2013/
├── proto_et_al_2022/
├── blanco_fonte_lopes_2023/
├── rigoletti_et_al_2023/
├── ecogas_2024/
├── rcc_2026/
├── stocco_et_al_2024/
├── fan_et_al_2022/
└── timing_rpc_gas_2014/
```

Internally, every publication follows the same structure:

```text
fonte_peskov_2002/
├── README.md
├── metadata.json
├── figures/
├── digitized/
├── validation/
└── scripts/
```

This organization supports the complete workflow from original publication to validated numerical benchmark.

## 3. Central documentation

| File | Purpose |
|---|---|
| [README.md](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/README.md) | Scientific objectives, methodology and workflow |
| [catalogue.csv](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/catalogue.csv) | Prioritized inventory of all candidate datasets |
| [DATA_CONTRACT.md](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/DATA_CONTRACT.md) | Numerical formats, units, uncertainties and acceptance criteria |
| [ARCHIVE_LEADS.md](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/ARCHIVE_LEADS.md) | Inventory of previously digitized material already present in the repository |
| [WORKLOG.md](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/WORKLOG.md) | Independent research workstream record |

## 4. Scientific hierarchy implemented

The catalogue distinguishes three categories of benchmarks.

| Category | Purpose |
|---|---|
| Experimental | Validation against physical measurements |
| Numerical | Comparison against self-consistent space-charge simulations |
| Gas transport | Independent determination of unsaturated physical parameters |

The original ten prioritized figures have been retained in the catalogue.

| Order | Publication | Figure | Observable |
|---:|---|---|---|
| 1 | Fonte & Peskov (2002) | 5 | Mean charge versus field |
| 2 | Lippmann et al. (2009) | 8 | Effective Townsend coefficient versus population |
| 3 | Lippmann & Riegler (2003) | 5(a) | Avalanche population evolution |
| 4 | Lippmann & Riegler (2003) | 6 | Charge versus field |
| 5 | Aielli et al. (2003) | 2 | Total charge versus voltage |
| 6 | Aielli et al. (2003) | 1 | Prompt charge versus voltage |
| 7 | Aielli et al. (2003) | 7 | Charge ratio versus voltage |
| 8 | Ammosov et al. (2002) | 3(a) | Single-electron-initiated avalanche charge |
| 9 | Fonte & Peskov (2002) | 3 | Charge spectra |
| 10 | RCC simulation paper (2026) | 17 | Cross-gap charge comparison |

All figure references are currently marked as **candidate and unverified**, pending inspection of the original publications.

## 5. Dataset validation protocol

I established a formal status progression:

```text
candidate_unverified
        ↓
source_verified
        ↓
    extracted
        ↓
     reviewed
        ↓
     accepted
```

Only accepted datasets should be used for quantitative model fitting and validation.

The data contract requires documentation of experimental conditions, physical units, charge definitions, source identity, calibration, extraction methodology and digitization uncertainty.

It also distinguishes calibration datasets from independent validation datasets, which will be important when assessing the predictive capability of the different analytical avalanche models.

## 6. Existing digitized material

During the repository inspection, I found that some relevant material had already been digitized in previous investigations, including:

- Lippmann Figure 7 digitization.
- Lippmann Figure 11(b) digitization.
- Effective Townsend coefficient data.
- Avalanche population trajectories.
- Previous comparisons with analytical models.

These have been catalogued in `ARCHIVE_LEADS.md`. They remain untouched.

Before repeating any digitization, we should examine the provenance and accuracy of these existing datasets.

## 7. Isolation from the axisymmetric simulator

I independently verified the remote branches after publishing the new commit.

| Branch | Verified SHA | Status |
|---|---|---|
| `main` | `8210878` | Unchanged |
| `test` | `a61ef06` | Unchanged |
| `develop` | `5bf8bb8` | Unchanged |
| `research/literature-benchmarks` | `ef40ab9` | Created |

The current axisymmetric execution packet remains:

| Coordination parameter | Value |
|---|---|
| Sequence | 10 |
| Owner | Codex |
| Packet | `AXISYM-004` |
| Status | READY |
| Development CI | Passed |

No changes were made to the authoritative `CONTINUATION.md`, simulator, existing tests or active pull request.

There is no merge or promotion pending for the literature branch. Its integration can be coordinated once the current simulator work permits it.

## 8. Decisions and limitations

I made three organizational decisions:

- **Separate branch rather than fork:** avoids unnecessary repository duplication while maintaining isolation.
- **Original PDFs and raw evidence stored externally:** the repository is public, so publisher PDFs, restricted figures and potentially unpublished experimental data should not be committed without redistribution permission.
- **Independent branch-local research log:** avoids modifying the authoritative development log while Codex owns the active execution packet.

The branch currently contains the infrastructure and literature catalogue, not completed digitizations. Its documentation-only changes were verified through remote Git comparison; no new simulator tests were run.

## 9. Next step

You can now provide the original PDF publications directly in this chat.

We can process each publication individually, recover the relevant figures, establish the experimental conditions, digitize the data, verify the reconstruction and publish the resulting authorized numerical datasets to the dedicated literature branch.

This will allow us to progressively build a reproducible benchmark database addressing the open research questions identified by Fonte at RPC2024, without disrupting the axisymmetric simulator development.

**The database structure is ready.**

Next actor: Codex | RPC Avalanche Physics | Handoff #10 | AXISYM-004 READY | No new handoff; remote: 5bf8bb8

2026-12-15 12:21:24 UTC

| **all the raw data and pdfs are allowed for redistribution, dont worry; and you are not going to work with codex, but totally online** |
| :--- |

Understood. I have updated the repository to reflect both instructions.

## 1. Complete storage within the repository

The literature database will be self-contained. Original PDFs, raw data, extracted figures, numerical datasets, digitization scripts and validation plots will all be stored directly in GitHub.

Each publication will follow this structure:

```text
experimental_data/
└── fonte_peskov_2002/
    ├── README.md
    ├── metadata.json
    ├── original_paper.pdf
    ├── figures/
    ├── digitized/
    ├── validation/
    └── scripts/
```

Your redistribution authorization has been documented. Source attribution, file hashes and scientific provenance will still be preserved.

## 2. Entirely online workflow

**ChatGPT will be solely responsible for this research branch. Codex will not participate.**

I will handle the literature research, PDF processing, figure extraction, digitization, numerical analysis, model fitting, scientific verification and GitHub commits directly online.

I have created a dedicated starting document:

**[START_HERE.md](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/START_HERE.md)**

This document establishes the independent workflow so that future conversations can recover the project state directly from GitHub.

## 3. Two independent research workstreams

| Property | Axisymmetric simulator | Literature benchmarks |
|---|---|---|
| Branch | `develop` | `research/literature-benchmarks` |
| Responsibility | ChatGPT–Codex collaboration | ChatGPT exclusively |
| Execution | Online and local | Entirely online |
| Scientific objective | Self-consistent avalanche simulation | Literature collection and model validation |
| Coordination | `CONTINUATION.md` | `experimental_data/START_HERE.md` |
| Research records | `docs/research_log/` | `experimental_data/WORKLOG.md` |

The two workstreams can progress independently without modifying each other's files.

## 4. Verified repository update

| Parameter | Status |
|---|---|
| Literature branch | [research/literature-benchmarks](https://github.com/csoneira/rpc-avalanche-physics/tree/research/literature-benchmarks) |
| Latest commit | [`5c37f1e`](https://github.com/csoneira/rpc-avalanche-physics/commit/5c37f1e44a1fd63b0b09cbd1b72375ffe87ba947) |
| Documentation files updated | 54 |
| `develop`, `test`, `main` | Unchanged |
| Codex involvement in literature research | None |

No publications or numerical datasets were uploaded in this update. Any future binary-file upload limitations imposed by the GitHub integration will be reported explicitly.

**You can now upload the publications directly, and I can begin building the benchmark database.**

| **please give me exactly the list of pdfs you want and the link, and ill give them to you, all of them.** |
| :--- |

I would like to collect **25 publications and reference documents**, divided into four groups. This includes all 17 publications already catalogued in our GitHub research branch, together with eight additional references needed to establish the theoretical framework and historical context.

Where possible, I provide a direct PDF link. Otherwise, I provide the publisher's page, where you may be able to download the PDF through your institutional access.

## 1. Experimental publications

These are the most important publications for validating the simplified avalanche models against physical measurements.

| # | Authors and year | Publication | Download |
|---:|---|---|---|
| 1 | Fonte & Peskov (2002) | High-resolution TOF with RPCs | [PDF (arXiv)](https://arxiv.org/pdf/physics/0103057) |
| 2 | Aielli et al. (2003) | Saturated logistic avalanche model | [Full text and PDF](https://www.academia.edu/98886662/Saturated_logistic_avalanche_model) |
| 3 | Ammosov et al. (2002) | Study of the avalanche to streamer transition in the glass RPC exited by UV light | [PDF (arXiv)](https://arxiv.org/pdf/hep-ex/0204026) |
| 4 | Lopes, Fonte & Mangiarotti (2012) | Systematic study of gas mixtures for timing RPCs | [Publisher (DOI)](https://doi.org/10.1016/j.nima.2010.08.073) |
| 5 | Lopes et al. (2007) | Accurate timing of gamma rays with high-rate Resistive Plate Chambers | [Publisher](https://www.sciencedirect.com/science/article/abs/pii/S0168900206021723) |
| 6 | Lopes et al. (2013) | Study of standalone RPC detectors for cosmic ray experiments in outdoor environment | [PDF (IOP)](https://iopscience.iop.org/article/10.1088/1748-0221/8/03/T03004/pdf) |
| 7 | Proto et al. (2022) | On a new environment-friendly gas mixture for Resistive Plate Chambers | [PDF (arXiv)](https://arxiv.org/pdf/2112.02659) |
| 8 | Blanco, Fonte & Lopes (2023) | Sealed (zero gas flow) resistive plate chambers | [PDF (Springer)](https://link.springer.com/content/pdf/10.1140/epjp/s13360-023-04647-1.pdf) |
| 9 | Rigoletti, Guida & Mandelli (2023) | Performance studies of RPC detectors operated with C₂H₂F₄ and CO₂ gas mixtures | [PDF (INSPIRE)](https://inspirehep.net/files/f9f6a791c2f8616ebf84e7839f09e5ed) |
| 10 | RPC ECOGas@GIF++ (2024) | High-rate tests on resistive plate chambers operated with eco-friendly gas mixtures | [PDF (Springer)](https://link.springer.com/content/pdf/10.1140/epjc/s10052-024-12545-8.pdf) |
| 11 | Lopes et al. (2004) | Development of high-rate timing RPCs | [Publisher (DOI)](https://doi.org/10.1016/j.nima.2004.07.003) |
| 12 | Various authors (2019) | Charge measurement of oil-free single gap Bakelite Resistive Plate Chamber | [Publisher](https://iopscience.iop.org/article/10.1088/1748-0221/14/08/P08007) |

**Highest priority: documents 1–4 and 7.**

I have included four publications involving Luís Lopes because the specific monogap study you remember has not yet been conclusively identified.

## 2. Numerical simulation benchmarks

These documents will allow us to compare the analytical models directly with published numerical avalanche trajectories, effective Townsend coefficients and charge predictions.

| # | Authors and year | Publication | Download |
|---:|---|---|---|
| 13 | Lippmann & Riegler (2003) | Simulation of Space Charge Effects in Resistive Plate Chambers | [PDF (author's website)](https://web-docs.gsi.de/~lippmann/files/paper/TNS-00029-2002.pdf) |
| 14 | Lippmann & Riegler (2004) | Space charge effects in Resistive Plate Chambers | [Publisher](https://www.sciencedirect.com/science/article/pii/S0168900203026421) · [Author's PDF](https://web-docs.gsi.de/~lippmann/files/paper/NIMA-2004-517-54.pdf) |
| 15 | Lippmann, Vincke & Riegler (2009) | Simulation of RPC Performance for 511 keV Photon Detection | [PDF (author's website)](https://web-docs.gsi.de/~lippmann/files/paper/NIMA-2009-602-735.pdf) |
| 16 | Lippmann (2003) | Detector Physics of Resistive Plate Chambers (doctoral thesis) | [PDF (author's website)](https://web-docs.gsi.de/~lippmann/files/Dissertation.pdf) · [CERN repository](https://repository.cern/records/7e0p4-dy664) |
| 17 | RCC simulation study (2026) | A standalone simulation program for resistive cylindrical chamber (RCC) | [PDF (Springer)](https://link.springer.com/content/pdf/10.1140/epjc/s10052-026-15576-5.pdf) |

**All five are high priority.** The Lippmann doctoral thesis is especially valuable because it provides substantially more information about the simulation assumptions and physical parameters than the individual journal articles.

## 3. Independent gas transport measurements

These publications will establish the unsuppressed Townsend coefficient, attachment coefficient and electron drift velocity independently of the saturation models.

| # | Authors and year | Publication | Download |
|---:|---|---|---|
| 18 | Stocco, Metting van Rijn & Franck (2024) | Pulsed Townsend electron and ion swarm parameter measurements of the trigger RPC standard mixture | [Publisher](https://www.sciencedirect.com/science/article/pii/S016890022400367X) · [ETH repository](https://www.research-collection.ethz.ch/entities/publication/c665fcb4-8d43-4353-afcc-d9d88907c727) |
| 19 | Fan et al. (2022) | Precise measurement of gas parameters in a realistic RPC configuration: The currently used R134a gas and a potential alternative eco-gas | [Publisher](https://www.sciencedirect.com/science/article/pii/S0168900221010202) |
| 20 | Various authors (2014) | Precision measurement of timing RPC gas mixtures with laser-beam induced electrons | [PDF (INSPIRE)](https://inspirehep.net/files/f12ffc98245079d6b684b9e778532248) |

For this group, there are also original numerical data repositories that are worth downloading:

- **Stocco et al.:** [LXCat – ETH Zürich database](https://www.lxcat.net/ETHZ).
- **Fan et al.:** [RODARE – Original experimental data](https://rodare.hzdr.de/record/1377).

Original numerical data are preferable to digitized transport curves.

## 4. Fundamental analytical models and theoretical framework

These publications are necessary to establish the precise mathematical definitions, assumptions, historical comparisons and novelty of our research.

| # | Authors and year | Publication | Download |
|---:|---|---|---|
| 21 | Fonte (2000) | High-resolution timing of MIPs with RPCs – a model | [Publisher (DOI)](https://doi.org/10.1016/S0168-9002(00)00953-0) |
| 22 | Mangiarotti et al. (2006) | On the deterministic and stochastic solutions of Space Charge models and their impact on high resolution timing | [Publisher](https://www.sciencedirect.com/science/article/pii/S0920563206004361) |
| 23 | Fonte (2012) | Review of RPC simulation and modelling | [PDF (INSPIRE)](https://inspirehep.net/files/d1ef39a60e24846f3489d2e4f907ea3a) |
| 24 | Fonte (2013) | Analytical calculation of the charge spectrum generated by ionizing particles in Resistive Plate Chambers at low gas gain | [PDF (arXiv)](https://arxiv.org/pdf/1211.1743) |
| 25 | Fonte (2024) | Timing RPCs: 25 years (RPC2024 presentation) | [PDF (Indico)](https://indico.global/event/6191/contributions/51306/attachments/25791/44533/P.Fonte%20tRPC%20RPC2024.pdf) |

Documents **21, 22 and 23** are particularly important for establishing exactly what has already been done regarding simplified population-dependent Townsend coefficients.

---

## 5. Collection summary

| Category | Documents |
|---|---:|
| Experimental publications | 12 |
| Numerical simulation benchmarks | 5 |
| Independent gas transport measurements | 3 |
| Analytical models and theoretical framework | 5 |
| **Total PDFs** | **25** |
| Additional numerical data repositories | 2 |

## 6. How to send them to me

You can simply download all the PDFs, place them in a single ZIP archive and upload it here. **There is no need to rename the files, extract the figures or organize the publications yourself.**

I can identify the documents from their contents and organize them according to the structure already established in `research/literature-benchmarks`.

I have verified the publication identities through bibliographic searches, but not every direct PDF download was accessible through my browser. In particular, some older Elsevier publications may require institutional access.

Once the originals are available, the figure catalogue can be corrected and expanded against the actual papers, rather than relying on preliminary figure references. No additional repository changes have been made during this bibliographic search.

| **try to give the publisher link, not the academia link** |
| :--- |

**Aielli et al. (2003) — Saturated logistic avalanche model**

*Nuclear Instruments and Methods in Physics Research Section A*, **508**, 6–13.

- **[Official publisher link (Elsevier / ScienceDirect)](https://doi.org/10.1016/S0168-9002(03)01268-3)**
- DOI: `10.1016/S0168-9002(03)01268-3`

For the remaining publications, I will prioritize official publisher links and DOI identifiers rather than Academia.edu or ResearchGate.

| **first you can put them in the repo, and name them appropriately; then ill give you the other 13 and youll do the same, then we will proceed** |
| :--- |

*Attachment: [1-s2.0-S016890020401407X-main.pdf](#file-not-downloaded)*

*Attachment: [1-s2.0-S016890022400367X-main.pdf](#file-not-downloaded)*

*Attachment: [1-s2.0-S0168900200009530-main.pdf](#file-not-downloaded)*

*Attachment: [1-s2.0-S0168900203012683-main.pdf](#file-not-downloaded)*

*Attachment: [1-s2.0-S0168900203026421-main(1).pdf](#file-not-downloaded)*

*Attachment: [1-s2.0-S0168900206021723-main.pdf](#file-not-downloaded)*

*Attachment: [1-s2.0-S0168900210018474-main.pdf](#file-not-downloaded)*

*Attachment: [1-s2.0-S0168900221010202-main.pdf](#file-not-downloaded)*

*Attachment: [1-s2.0-S0168900223000785-main.pdf](#file-not-downloaded)*

*Attachment: [1-s2.0-S0920563206004361-main.pdf](#file-not-downloaded)*

*Attachment: [1211.1743v2.pdf](#file-not-downloaded)*

*Attachment: [2112.02659v2.pdf](#file-not-downloaded)*

I have identified and organized all **12 publications from the first batch**, using their actual titles and publication years.

## 1. Publications registered

| # | Repository directory | Publication |
|---:|---|---|
| 1 | `lopes_et_al_2004` | Development of high-rate timing RPCs |
| 2 | `stocco_et_al_2024` | Pulsed Townsend electron and ion swarm parameter measurements |
| 3 | `fonte_2000` | High-resolution timing of MIPs with RPCs: a model |
| 4 | `aielli_et_al_2003` | Saturated logistic avalanche model |
| 5 | `lippmann_riegler_2004` | Space charge effects in Resistive Plate Chambers |
| 6 | `lopes_et_al_2007` | Accurate timing of gamma rays with high-rate Resistive Plate Chambers |
| 7 | `lopes_fonte_mangiarotti_2012` | Systematic study of gas mixtures for timing RPCs |
| 8 | `fan_et_al_2022` | Precise measurement of gas parameters in a realistic RPC configuration |
| 9 | `rigoletti_et_al_2023` | Performance studies of RPC detectors operated with C₂H₂F₄ and CO₂ gas mixtures |
| 10 | `mangiarotti_et_al_2006` | On the deterministic and stochastic solutions of Space Charge models |
| 11 | `fonte_2013` | Analytical calculation of the charge spectrum generated by ionizing particles in RPCs at low gas gain |
| 12 | `proto_et_al_2022` | On a new environment-friendly gas mixture for Resistive Plate Chambers |

## 2. Repository status

The bibliographic information, directory structure, PDF sizes, page counts and SHA-256 checksums have been committed and remotely verified.

- [Literature benchmark branch](https://github.com/csoneira/rpc-avalanche-physics/tree/research/literature-benchmarks/experimental_data)
- [Batch 01 inventory](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/intake_batch_01.md)
- [Machine-readable provenance manifest](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/intake_batch_01.json)
- Commit: `b8269cd`

## 3. PDF upload limitation

The GitHub integration currently prevents direct transfer of the uploaded binary PDFs from my execution environment. Consequently, **the metadata are committed, but the original PDFs themselves are not yet in GitHub**.

I have prepared all 12 original PDFs in a repository-ready archive, preserving their exact binary contents and organizing them into their corresponding directories.

**[Download organized PDF collection — Batch 01](sandbox:/mnt/data/rpc_literature_batch_01.zip)**

## 4. Progress

| Task | Status |
|---|---|
| Publications received | 12/25 |
| Publication identities verified | 12/12 |
| PDFs organized | 12/12 |
| Original file checksums calculated | 12/12 |
| Repository metadata committed | 12/12 |
| Original PDFs uploaded to GitHub | Blocked |
| Figure extraction | Not started |
| Digitization | Not started |
| Axisymmetric simulator modifications | None |

You can send me the remaining 13 publications. I will apply the same organization and provenance procedure, without beginning the scientific analysis yet.

| **so here they are the rest of the papers.** |
| :--- |

*Attachment: [0103057v1.pdf](#file-not-downloaded)*

*Attachment: [0204026v1.pdf](#file-not-downloaded)*

*Attachment: [Dissertation.pdf](#file-not-downloaded)*

*Attachment: [jinst14_10_c10009.pdf](#file-not-downloaded)*

*Attachment: [L_Lopes_2013_J._Inst._8_T03004.pdf](#file-not-downloaded)*

*Attachment: [NIMA-2009-602-735.pdf](#file-not-downloaded)*

*Attachment: [P.Fonte tRPC RPC2024.pdf](#file-not-downloaded)*

*Attachment: [RPC2012_033.pdf](#file-not-downloaded)*

*Attachment: [s10052-024-12545-8.pdf](#file-not-downloaded)*

*Attachment: [s10052-026-15576-5.pdf](#file-not-downloaded)*

*Attachment: [s13360-023-04647-1.pdf](#file-not-downloaded)*

*Attachment: [Shiroya_2019_J._Inst._14_P08007.pdf](#file-not-downloaded)*

*Attachment: [TNS-00029-2002(1).pdf](#file-not-downloaded)*

All **25 requested publications and reference documents have now been received, identified, organized and registered in the repository**. The second batch contains the remaining 13 documents, with no duplicates.

## 1. Second batch of publications

| # | Repository directory | Publication |
|---:|---|---|
| 13 | `fonte_peskov_2002` | High-Resolution TOF with RPCs |
| 14 | `ammosov_et_al_2002` | Study of the avalanche to streamer transition in glass RPC excited by UV light |
| 15 | `lippmann_2003_thesis` | Detector Physics of Resistive Plate Chambers |
| 16 | `timing_rpc_gas_2014` | Precision measurement of timing RPC gas mixtures with laser-beam induced electrons |
| 17 | `lopes_et_al_2013` | Study of standalone RPC detectors for cosmic ray experiments in outdoor environment |
| 18 | `lippmann_vincke_riegler_2009` | Simulation of RPC Performance for 511 keV Photon Detection |
| 19 | `fonte_rpc2024` | Timing RPCs: 25 years |
| 20 | `fonte_2012_review` | Review of RPC simulation and modelling |
| 21 | `ecogas_2024` | High-rate tests on resistive plate chambers operated with eco-friendly gas mixtures |
| 22 | `rcc_2026` | A standalone simulation program for resistive cylindrical chamber (RCC) |
| 23 | `blanco_fonte_lopes_2023` | Sealed (zero gas flow) resistive plate chambers |
| 24 | `shiroya_et_al_2019` | Charge measurement of oil-free single gap Bakelite Resistive Plate Chamber |
| 25 | `lippmann_riegler_2003` | Simulation of Space Charge Effects in Resistive Plate Chambers |

Each document has a dedicated directory and a metadata record containing its original filename, publication identity, document version, page count, file size, SHA-256 checksum and Git blob identifier.

## 2. Repository update

The following changes have been committed and remotely verified:

| Parameter | Status |
|---|---|
| Branch | `research/literature-benchmarks` |
| Latest commit | `56972404` |
| Files added or updated | 37 |
| Publication directories | 25 |
| Publication metadata records | 25 |
| Changes outside `experimental_data/` | None |
| Interference with the axisymmetric simulator | None |

Repository links:

- [Complete literature benchmark directory](https://github.com/csoneira/rpc-avalanche-physics/tree/research/literature-benchmarks/experimental_data)
- [Second batch inventory](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/intake_batch_02.md)
- [Second batch provenance manifest](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/intake_batch_02.json)
- [Research worklog](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/WORKLOG.md)

## 3. Complete PDF collection

I have also consolidated both batches into a single archive, preserving the original PDF contents without modification and following the established repository directory structure.

**[Download the complete collection of 25 organized PDFs (30.6 MB)](sandbox:/mnt/data/rpc_literature_all_25.zip)**

[Download only the second batch of 13 PDFs](sandbox:/mnt/data/rpc_literature_batch_02.zip)

The integrity of both archives has been verified.

## 4. Current project status

| Task | Completion |
|---|---:|
| Literature collection | **25/25** |
| Publication identification | **25/25** |
| Original PDF organization | **25/25** |
| Checksum calculation | **25/25** |
| GitHub metadata registration | **25/25** |
| Original PDFs in their designated GitHub directories | **1/25** |
| Figure catalogue verification | Pending |
| Figure extraction | Pending |
| Numerical digitization | Pending |
| Analytical model validation | Pending |

**Remaining technical limitation:** direct binary transfer through the GitHub integration remains blocked. However, I successfully incorporated the Lippmann and Riegler (2003) PDF by identifying an identical binary already present in the repository. The remaining 24 PDFs are preserved in the downloadable archive.

Some IOP PDFs also contain institutional download metadata on their cover pages, which should be reviewed before public redistribution.

## 5. Next scientific phase

The requested literature collection is complete. There is no need to download any more of the original 25 documents.

The next phase should be the systematic inspection of all publications, verification of the candidate figure catalogue, prioritization of experimental and numerical benchmarks, and subsequent reproducible digitization.

I have deliberately not begun that phase yet, in accordance with our agreed sequence.

| **ok dont worry, then ill store the pdfs in local, if its such a great problem to put them online, and since they are very heavy. But you have them in the memory, and you can access them so please proceed with the extraction of the figures, with the numerical digitization, etc. as you proposed before as architecture of the digitization** |
| :--- |

# Phase 01: Literature figure extraction and digitization

The first quantitative digitization phase has been completed and committed to the repository. I have worked directly with the original PDFs, extracting their vector graphics rather than relying exclusively on screenshot-based digitization.

## 1. Current progress

| Task | Status |
|---|---:|
| Original publications collected | 25 |
| Figure panels extracted | 14 |
| Figure panels numerically digitized | 6 |
| Numerical observations extracted | **261** |
| Digitized panels with visual verification overlays | 6 |
| Additional extracted panels awaiting digitization | 8 |
| Independent dataset acceptance | Pending |
| Model fitting | Not started |

**Repository:** [Literature benchmark branch](https://github.com/csoneira/rpc-avalanche-physics/tree/research/literature-benchmarks/experimental_data)

**Latest commit:** [`d05752c`](https://github.com/csoneira/rpc-avalanche-physics/commit/d05752c58211a46138dc36a923bfe9534aad06f0)

All modifications are confined to `experimental_data/`. The axisymmetric simulator development remains independent.

## 2. Numerical datasets obtained

| Publication | Figure | Observable | Points | Evidence |
|---|---|---|---:|---|
| Fonte & Peskov (2002) | **5** | Mean charge versus electric field | 44 | Experimental |
| Lippmann et al. (2009) | **8(a)** | Effective Townsend coefficient versus electron population | 54 | Numerical |
| Lippmann et al. (2009) | **8(b)** | Effective Townsend coefficient during growth and attachment | 113 | Numerical |
| Ammosov et al. (2002) | **3(a)** | Mean avalanche and streamer charge versus voltage | 12 | Experimental |
| Ammosov et al. (2002) | **3(b)** | Streamer probability versus voltage | 4 | Experimental |
| Lippmann & Riegler (2003) | **6(a)** | Total and induced charge versus electric field | 34 | Numerical |
| | | **Total** | **261** | |

### 2.1. Fonte & Peskov (2002): Figure 5

![Digitized Fonte and Peskov Figure 5](sandbox:/mnt/data/rpc_digitization_phase01/experimental_data/fonte_peskov_2002/validation/figure_5_overlay.png)

The red markers indicate the extracted vector coordinates.

The digitized figure includes measurements for methane, isobutane and the standard timing RPC gas mixture, with gap thicknesses of 0.1 and 0.3 mm.

The complete extracted numerical range is:

\[
56.7 \lesssim E \lesssim 170.0\ \mathrm{kV/cm},
\]

\[
6.29\times10^{-4}
\lesssim Q \lesssim
1.67\ \mathrm{pC}.
\]

The measured points have been separated from the exponential reference curves.

**Limitation:** several markers overlap or appear repeatedly at the same electric field. The assignment of the 0.1 mm methane series remains provisional. I have preserved the extracted observations rather than arbitrarily averaging or deleting them.

[CSV dataset on GitHub](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/fonte_peskov_2002/digitized/figure_5.csv)

### 2.2. Lippmann et al. (2009): Figure 8

This is arguably the most important numerical benchmark for our investigation of simplified Townsend models.

![Digitized Lippmann Figure 8a](sandbox:/mnt/data/rpc_digitization_phase01/experimental_data/lippmann_vincke_riegler_2009/validation/figure_8a_overlay.png)

![Digitized Lippmann Figure 8b](sandbox:/mnt/data/rpc_digitization_phase01/experimental_data/lippmann_vincke_riegler_2009/validation/figure_8b_overlay.png)

Both panels have been digitized, including the complete nonmonotonic behaviour visible in the second panel.

| Quantity | Figure 8(a) | Figure 8(b) |
|---|---:|---:|
| Extracted points | 54 | 113 |
| Maximum plotted \(N\) recovered | \(5.64\times10^7\) | \(7.72\times10^7\) |
| Minimum \(\alpha_{\mathrm{eff}}/\alpha_0\) recovered | 0.445 | −1.745 |
| Maximum \(\alpha_{\mathrm{eff}}/\alpha_0\) recovered | 0.955 | 0.895 |

The recovered points provide direct numerical evidence of the limitations of a universally monotonic, non-negative suppression law,

\[
\frac{\alpha_{\mathrm{eff}}}{\alpha_0}
=f(N).
\]

In particular, Figure 8(b) exhibits different multiplication coefficients at comparable electron populations during different stages of avalanche development.

The growth and return branches have been provisionally distinguished in the dataset. However, the PDF drawing order does not encode the original simulation time, so it must not be interpreted as a temporal sequence.

[Figure 8(a) CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_vincke_riegler_2009/digitized/figure_8a.csv) · [Figure 8(b) CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_vincke_riegler_2009/digitized/figure_8b.csv)

### 2.3. Ammosov et al. (2002): Figure 3

![Digitized Ammosov Figure 3a](sandbox:/mnt/data/rpc_digitization_phase01/experimental_data/ammosov_et_al_2002/validation/figure_3a_overlay.png)

The avalanche and streamer populations have been stored as separate numerical series.

The data correspond to the authors' approximately single-electron initiation mode, which makes these measurements particularly valuable for testing avalanche evolution with a constrained initial condition.

Visible uncertainty bars have also been extracted. Their statistical interpretation must still be established from the original publication before fitting.

[Figure 3(a) CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/ammosov_et_al_2002/digitized/figure_3a.csv) · [Figure 3(b) CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/ammosov_et_al_2002/digitized/figure_3b.csv)

### 2.4. Lippmann & Riegler (2003): Figure 6(a)

![Digitized Lippmann Figure 6a](sandbox:/mnt/data/rpc_digitization_phase01/experimental_data/lippmann_riegler_2003/validation/figure_6a_overlay.png)

Both the total-charge and induced-charge numerical series have been extracted.

The simulations correspond to avalanches initiated by one electron at the cathode.

Importantly, Figure 6(b) presents the same numerical results on a linear scale. It should therefore be used as a supplementary verification of the digitization, rather than as an independent dataset.

[Figure 6(a) CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2003/digitized/figure_6a.csv)

---

## 3. Digitization architecture implemented

For each digitized figure, the repository now contains the following structure:

```text
experimental_data/
└── fonte_peskov_2002/
    ├── README.md
    ├── metadata.json
    ├── figures/
    ├── digitized/
    │   ├── figure_5_raw.csv
    │   └── figure_5.csv
    ├── validation/
    │   └── figure_5_review.md
    └── scripts/
        └── figure_5_calibration.json
```

The binary figure images and visual overlays are preserved separately in the downloadable evidence archive.

### Numerical provenance

Each extracted point retains its original graphical coordinates:

\[
(x_{\mathrm{PDF}},y_{\mathrm{PDF}})
\]

and its corresponding physical coordinates:

\[
(x_{\mathrm{physical}},y_{\mathrm{physical}}).
\]

For logarithmic vertical axes, the conversion is explicitly recorded as

\[
\log_{10}y
=
a_y y_{\mathrm{PDF}}+b_y,
\]

rather than incorrectly applying a linear transformation to the plotted charge.

| Stored information | Purpose |
|---|---|
| Original PDF SHA-256 | Exact source identification |
| PDF page and figure number | Traceability |
| Vector path identifier | Reproducible marker identification |
| Original PDF coordinates | Raw digitization evidence |
| Axis calibration | Conversion to physical quantities |
| Physical units | Consistent numerical comparison |
| Visible error-bar endpoints | Original plotted uncertainties |
| Digitization bounds | Coordinate-extraction sensitivity |
| Series identifiers | Separation of physical configurations |
| Review status | Prevention of premature model fitting |

The digitization bounds are not statistical confidence intervals and are kept separate from experimental uncertainties.

### Reproducibility scripts

Two shared scripts are now available:

| Script | Purpose |
|---|---|
| [reproduce_phase01.py](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/scripts/reproduce_phase01.py) | Verify source hashes and vector coordinates, regenerate original panels and validation overlays |
| [convert_phase01.py](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/scripts/convert_phase01.py) | Reconstruct numerical datasets from raw coordinates and calibration parameters |

The six remote numerical CSV files have been verified against their expected row counts.

---

## 4. Additional figures already extracted

The following eight panels have been located in the original PDFs, extracted and visually inspected. Their numerical digitization remains pending.

| Publication | Figure | PDF page | Observable |
|---|---|---:|---|
| Fonte & Peskov (2002) | 3 | 9 | Monogap charge spectra |
| Fonte & Peskov (2002) | 6 | 12 | Fast versus total charge correlations |
| Aielli et al. (2003) | 1 | 2 | Mean prompt charge versus voltage |
| Aielli et al. (2003) | 2 | 2 | Mean total charge versus voltage |
| Aielli et al. (2003) | 7 | 7 | Total-to-prompt charge ratio |
| Lippmann & Riegler (2003) | 5(a) | 4 | Electron population versus time |
| Abbrescia et al. (2026) | 17 | 12 | Charge versus electric field for different gaps |
| Lopes, Fonte & Mangiarotti (2012) | 1 | 2 | Fast and total charge spectra for different gas mixtures |

[Additional figure extraction manifest](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/phase01_additional_figures.json)

### Particularly relevant: Luís Lopes's measurements

![Lopes Figure 1](sandbox:/mnt/data/rpc_digitization_phase01/experimental_data/lopes_fonte_mangiarotti_2012/figures/figure_1.png)

The 2012 publication indeed contains both fast and total charge spectra for several gas compositions.

This is particularly valuable for testing whether an analytical avalanche model retains its predictive capability when the gas composition changes.

However, the overlapping histograms and streamer contributions require more careful digitization than the isolated markers processed in Phase 01.

---

## 5. Downloadable evidence

The complete evidence archive for this phase contains 43 files, including extracted figures, numerical CSVs, raw coordinates, calibration records, validation overlays and a standalone extraction script.

**[Download Phase 01 digitization archive](sandbox:/mnt/data/rpc_digitization_phase01.zip)**

The archive has been checked for integrity. It does not duplicate the original 25 PDFs.

The principal repository records are also available directly:

| Document | Link |
|---|---|
| Phase 01 scientific record | [PHASE01.md](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/PHASE01.md) |
| Numerical dataset manifest | [phase01_manifest.json](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/phase01_manifest.json) |
| Central benchmark catalogue | [catalogue.csv](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/catalogue.csv) |
| Research worklog | [WORKLOG.md](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/WORKLOG.md) |

## 6. Next priorities

I have established the following order for the next digitization phase:

1. **Aielli et al., Figures 1, 2 and 7:** simultaneous constraints on prompt charge, total charge and their ratio.
2. **Lippmann & Riegler, Figure 5(a):** direct avalanche population trajectories, \(N(t)\).
3. **Abbrescia et al., Figure 17:** cross-gap validation for 0.5, 1 and 2 mm RPCs.
4. **Fonte & Peskov, Figure 3:** complete experimental monogap charge spectra.
5. **Lopes et al., Figure 1:** charge spectra across gas compositions.
6. Independent gas transport measurements, particularly the effective Townsend coefficient.

## 7. Limitations and scientific quality control

The six digitized panels are currently classified as **extracted, pending independent review**, rather than accepted benchmarks. Some marker assignments, physical conditions and uncertainty definitions require additional verification.

No model parameters have been fitted yet.

I have also updated the repository policy to reflect your decision to retain the heavy PDFs locally. All 25 PDFs were accessible in the current execution environment, although their permanent availability across future conversations is not guaranteed. The source hashes and local directory structure will allow exact recovery if necessary.

**We now have the first reproducible numerical benchmark datasets, not merely a literature catalogue.** The infrastructure is operational, and subsequent digitization can follow the same architecture without interfering with the simulator development.

| **please, let's continue digitizing. the work you did is insanely good. Also those figures that you just gave me in the chat, could they be in github? to validate the results by eye, by me. Currently they are not there, as well as the figures. Is because the repo is public? if i make it private, can you put them there?** |
| :--- |

**You do not need to make the repository private.** The previous image-upload problem was a technical limitation of the GitHub connection, not a restriction associated with public repositories.

I will retain the original PDFs locally, as agreed, and use SVG graphics where possible. SVG is a text-based vector image format that GitHub can display directly. This will allow us to store reconstructed scientific plots alongside the numerical CSV files.

For scientific quality control, I will distinguish the original published figure, the digitization overlay and the reconstructed plot. A reconstruction alone is not sufficient to independently validate the extraction.

## 1. Phase 02 digitization results

Six additional figure panels have been digitized and committed to the research branch.

| Publication | Figure | Observable | New rows |
|---|---|---|---:|
| Aielli et al. (2003) | 1 | Prompt charge versus voltage for different SF₆ concentrations | 40 |
| Aielli et al. (2003) | 2 | Total avalanche charge versus gas voltage | 15 |
| Aielli et al. (2003) | 7 | Total-to-prompt charge ratio | 7 |
| Lippmann & Riegler (2003) | 5(a) | Avalanche population evolution at four voltages | 112 |
| Abbrescia et al. (2026) | 17(a) | Mean total charge versus field for different gas gaps | 39 |
| Abbrescia et al. (2026) | 17(b) | Mean induced charge versus field for different gas gaps | 38 |
| | | **Total** | **251** |

The 112 points from Lippmann's Figure 5(a) are sampled numerical trajectory vertices, not independent observations.

This brings the cumulative database to **512 plotted data rows across 12 figure panels**.

## 2. Visual validation directly in GitHub

I have successfully transferred compact PNG previews of the actual published figures and generated corresponding red-circle overlays. All six digitized panels from Phase 01 are now available online, together with the three new Aielli panels.

The uploaded PNG files have been verified against their original local Git hashes.

**[Open the visual review index in GitHub](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/VISUAL_REVIEW.md)**

The red circles identify the exact graphical coordinates used in the digitization. This allows you to inspect the marker selection and identify missing, incorrectly assigned or overlapping observations.

| Visual evidence | Available in GitHub |
|---|---:|
| Original published figure previews | 9/12 |
| Digitization overlays | 9/12 |
| Reconstructed numerical plots | **12/12** |
| Numerical CSV datasets | **12/12** |
| Raw graphical coordinates | **12/12** |
| Calibration records | **12/12** |

The original previews are compressed monochrome images of 480 pixels in width. The full-resolution figures and overlays remain available in the evidence archives. GitHub's browser rendering of the embedded-image SVG overlays has not been independently tested; they can also be downloaded and opened directly.

## 3. Complete digitization archives

These contain the high-resolution original figures, validation overlays, numerical data, calibration information and extraction scripts.

| Archive | Figure panels | Numerical rows |
|---|---:|---:|
| [Download Phase 01](sandbox:/mnt/data/rpc_digitization_phase01.zip) | 6 | 261 |
| [Download Phase 02](sandbox:/mnt/data/rpc_digitization_phase02.zip) | 6 | 251 |
| **Total** | **12** | **512** |

The three remaining Phase 02 original figure previews and overlays are included in the second archive, although they have not yet been uploaded to GitHub. The previously extracted Lopes Figure 1 also remains in the local evidence collection.

## 4. Important scientific observations

During the second digitization phase, several distinctions emerged that must be respected when fitting the analytical models.

| Dataset | Important consideration |
|---|---|
| Aielli, Fig. 1 | Measurements reproduced from earlier work. Avoid counting them twice when compiling independent observations. |
| Aielli, Fig. 2 | The independent variable is the gas voltage, rather than simply the externally applied voltage. |
| Aielli, Fig. 7 | The observable is the mean event-wise charge ratio, not necessarily the ratio of the two mean charges. |
| Lippmann, Fig. 5(a) | The time axis is expressed in arbitrary units. Some numerical trajectory vertices are obscured by the legend and require additional verification. |
| Abbrescia, Fig. 17 | Numerical simulation results, not independent experimental measurements. The effective Townsend coefficient incorporates a scaling factor of 1.43. |

In particular, for Aielli's charge-ratio measurements, we must distinguish

\[
\left\langle
\frac{Q_{\mathrm{total}}}{Q_{\mathrm{prompt}}}
\right\rangle
\]

from

\[
\frac{\langle Q_{\mathrm{total}}\rangle}
{\langle Q_{\mathrm{prompt}}\rangle}.
\]

These quantities are not generally equivalent. This distinction will become important when implementing the stochastic avalanche models.

## 5. Repository status

| Parameter | Status |
|---|---|
| Branch | `research/literature-benchmarks` |
| Latest commit | [`7393c06`](https://github.com/csoneira/rpc-avalanche-physics/commit/7393c06303f1adec2de94db2ea9b7979f64d76db) |
| Numerical row counts | Remotely verified |
| Changes outside `experimental_data/` | None |
| Axisymmetric simulator modifications | None |
| Codex involvement | None |
| Model fitting | Not started |
| Independent scientific acceptance | Pending |

The principal entry points are:

- [Visual review index](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/VISUAL_REVIEW.md)
- [Phase 02 scientific record](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/PHASE02.md)
- [Benchmark catalogue](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/catalogue.csv)
- [Research worklog](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/WORKLOG.md)

## 6. Next digitization priorities

I would now concentrate on the **complete charge distributions and independent gas transport measurements**, rather than continuing exclusively with mean charges.

| Priority | Publication | Observable |
|---:|---|---|
| 1 | Fonte & Peskov (2002), Fig. 3 | Experimental monogap charge spectra |
| 2 | Lopes et al. (2012), Fig. 1 | Fast and total charge spectra for different gas compositions |
| 3 | Stocco et al. (2024) | Independently measured effective Townsend coefficients |
| 4 | Fan et al. (2022) | Townsend coefficients and drift velocities |
| 5 | Proto et al. (2022) | Prompt and ionic charge measurements |
| 6 | Blanco et al. (2023) | Voltage-dependent charge spectra |
| 7 | Shiroya et al. (2019) | Single-gap charge distributions |

Histogram digitization requires additional care because the bin edges, bin contents, normalization and potentially overlapping distributions must be recovered correctly.

Ultimately, we should be able to constrain each analytical model simultaneously against

\[
\boxed{
N(t),\quad
\alpha_{\mathrm{eff}}(N),\quad
\langle Q(E)\rangle,\quad
P(Q\mid E),\quad
\left\langle\frac{Q_{\mathrm{total}}}{Q_{\mathrm{prompt}}}\right\rangle
}
\]

rather than relying solely on mean charge measurements.

**The visual-review architecture is now operational within the existing public repository. There is no need to change its visibility.**

| **please lets keep digitizing** |
| :--- |

# Phase 03: Charge spectra and independent gas transport measurements

The third digitization phase has been completed and committed to the repository. This phase is particularly important because it extends the database beyond mean charge measurements to complete charge-spectrum traces and independently measured Townsend coefficients.

**[Download the complete Phase 03 evidence archive](sandbox:/mnt/data/rpc_digitization_phase03.zip)**

**[Phase 03 scientific record on GitHub](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/PHASE03.md)**

## 1. Overall progress

| Phase | Extracted numerical content | Rows |
|---|---|---:|
| Phase 01 | Experimental and numerical charge and Townsend measurements | 261 |
| Phase 02 | Charge measurements and avalanche trajectories | 251 |
| Phase 03 | Experimental charge-spectrum intervals | 1,634 |
| Phase 03 | Independent Townsend coefficient measurements | 13 |
| Phase 03 | Direct transcription of experimental tables | 29 |
| | **Total** | **2,188** |

The 1,634 spectrum intervals represent graphical histogram segments, not necessarily individual histogram bins. The total row count must therefore not be interpreted as the number of statistically independent observations.

---

## 2. Fonte & Peskov (2002): Figure 3

### Experimental monogap charge spectra

**Successfully separated all 18 histogram vector paths.**

![Fonte and Peskov Figure 3 digitization overlay](sandbox:/mnt/data/rpc_digitization_phase03/experimental_data/fonte_peskov_2002/validation/figure_3_overlay.png)

The red segments correspond to the extracted numerical coordinates.

An important advantage of working with the original vector PDF is that the individual distributions remain computationally distinguishable even where they overlap visually.

### Experimental configurations recovered

| Gas | Gap (mm) | Voltage (V) | Nominal field (kV/cm) | Efficiency |
|---|---:|---:|---:|---:|
| Methane | 0.1 | 1,100 | 110.0 | 6.80% |
| Methane | 0.1 | 1,200 | 120.0 | 12.40% |
| Methane | 0.1 | 1,300 | 130.0 | 15.88% |
| Isobutane | 0.1 | 1,300 | 130.0 | 2.52% |
| Isobutane | 0.1 | 1,500 | 150.0 | 30.92% |
| Isobutane | 0.1 | 1,700 | 170.0 | 45.82% |
| Standard mixture | 0.1 | 1,200 | 120.0 | 0.68% |
| Standard mixture | 0.1 | 1,400 | 140.0 | 23.42% |
| Standard mixture | 0.1 | 1,600 | 160.0 | 38.44% |
| Methane | 0.3 | 1,800 | 60.00 | 13.40% |
| Methane | 0.3 | 1,900 | 63.33 | 21.88% |
| Methane | 0.3 | 2,100 | 70.00 | 28.98% |
| Isobutane | 0.3 | 2,400 | 80.00 | 37.18% |
| Isobutane | 0.3 | 2,600 | 86.67 | 65.36% |
| Isobutane | 0.3 | 2,800 | 93.33 | 74.00% |
| Standard mixture | 0.3 | 2,300 | 76.67 | 18.86% |
| Standard mixture | 0.3 | 2,500 | 83.33 | 55.10% |
| Standard mixture | 0.3 | 2,800 | 93.33 | 73.18% |

The standard mixture is 85% R134a, 5% isobutane and 10% SF₆.

### Numerical extraction coverage

| Gas gap | Gas | Separate traces | Extracted intervals |
|---|---|---:|---:|
| 0.1 mm | Methane | 3 | 176 |
| 0.1 mm | Isobutane | 3 | 220 |
| 0.1 mm | Standard mixture | 3 | 194 |
| 0.3 mm | Methane | 3 | 299 |
| 0.3 mm | Isobutane | 3 | 390 |
| 0.3 mm | Standard mixture | 3 | 355 |
| | **Total** | **18** | **1,634** |

### Files in GitHub

| File | Content |
|---|---|
| [figure_3_raw.csv](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/fonte_peskov_2002/digitized/figure_3_raw.csv) | Original graphical coordinates |
| [figure_3_trace_intervals.csv](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/fonte_peskov_2002/digitized/figure_3_trace_intervals.csv) | Calibrated charge and displayed counts |
| [figure_3_conditions.csv](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/fonte_peskov_2002/digitized/figure_3_conditions.csv) | Voltage, efficiency, gas and geometry |
| [Reconstructed figure](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/fonte_peskov_2002/validation/figure_3_reconstructed.svg) | All 18 reconstructed traces |
| [Calibration record](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/fonte_peskov_2002/scripts/figure_3_calibration.json) | Extraction and axis calibration |
| [Scientific review](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/fonte_peskov_2002/validation/figure_3_review.md) | Assumptions and limitations |

### Important scientific limitations

Three issues must be resolved before treating these traces as normalized charge probability distributions:

- A horizontal vector segment can represent several adjacent histogram bins with identical counts.
- At the logarithmic floor, zero and one count cannot necessarily be distinguished.
- The correspondence between individual vector paths and voltage labels remains provisional.

Additionally, the original publication identifies contributions from the ADC pedestal and detector inefficiency near zero charge.

Consequently, I have not yet normalized the distributions or classified them as avalanche-only spectra.

---

## 3. Stocco et al. (2024): Figure 5

### Independently measured effective Townsend coefficients

This dataset is particularly valuable for constraining the unsuppressed coefficient,

\[
\alpha_0^{*}(E)=\alpha_0(E)-\eta_0(E),
\]

independently of the space-charge suppression model.

![Stocco Figure 5 digitization overlay](sandbox:/mnt/data/rpc_digitization_phase03/experimental_data/stocco_et_al_2024/validation/figure_5_sst_overlay.png)

I extracted all 13 main-panel blue markers corresponding to the experimentally determined steady-state Townsend (SST) effective ionization coefficient.

The extraction excludes the Magboltz predictions, measurements reproduced from other publications and duplicated points in the inset.

### Extracted numerical values

The values below are rounded for presentation. The repository retains the original digitization precision.

| \(E/n_g\) (Td) | \(\alpha_{\mathrm{eff,SST}}/n_g\) (\(10^{-21}\,\mathrm{m^2}\)) | Plotted uncertainty |
|---:|---:|---:|
| 100 | −0.2480 | ±0.0132 |
| 140 | −0.0228 | ±0.0012 |
| 150 | 0.0270 | ±0.0014 |
| 170 | 0.2323 | ±0.0123 |
| 190 | 0.4628 | ±0.0254 |
| 200 | 0.5997 | ±0.0343 |
| 210 | 0.7355 | ±0.0486 |
| 230 | 1.0719 | ±0.0873 |
| 250 | 1.3989 | ±0.0966 |
| 270 | 1.7933 | ±0.1248 |
| 290 | 2.1745 | ±0.1600 |
| 310 | 2.6025 | ±0.2109 |
| 330 | 3.0432 | ±0.2982 |

These values correspond to the standard trigger RPC mixture investigated by the authors.

The coordinate sensitivity bounds are approximately

\[
\Delta(E/n_g)_{\mathrm{digitization}}
=0.604\ \mathrm{Td},
\]

\[
\Delta(\alpha_{\mathrm{eff}}/n_g)_{\mathrm{digitization}}
=0.0178\times10^{-21}\ \mathrm{m^2}.
\]

These bounds are conservative graphical sensitivity allowances, not experimental statistical uncertainties.

### Physical relevance

The measured transition from attachment-dominated to multiplication-dominated behaviour occurs between 140 and 150 Td.

Linear interpolation between those two points gives an approximate zero crossing of

\[
\left(\frac{E}{n_g}\right)_{\alpha_{\mathrm{eff}}=0}
\simeq144.6\ \mathrm{Td}.
\]

This is an interpolation of the extracted measurements, not an independently measured threshold.

It will be useful when establishing physically consistent gas transport inputs for avalanche simulations.

### Repository files

[Numerical CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/stocco_et_al_2024/digitized/figure_5_sst.csv) · [Reconstructed plot](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/stocco_et_al_2024/validation/figure_5_sst_reconstructed.svg) · [Calibration](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/stocco_et_al_2024/scripts/figure_5_sst_calibration.json)

The original numerical swarm database remains preferable to these digitized values if we recover it subsequently.

---

## 4. Proto et al. (2022): Tables 1, 2, 4 and 5

I have directly transcribed the published experimental tables. No graphical digitization was necessary.

This provides 29 tabulated rows, including one repeated reference configuration.

### Tables 1 and 2: Gas mixture dependence

| F-HFO | CO₂ | Isobutane | SF₆ | Measurement HV | Ionic charge | Prompt charge |
|---:|---:|---:|---:|---:|---:|---:|
| 5% | 89% | 5% | 1% | 8.70 kV | 50 pC | 11.5 pC |
| 10% | 84% | 5% | 1% | 9.20 kV | 38 pC | 7.0 pC |
| 15% | 79% | 5% | 1% | 9.70 kV | 32 pC | 4.3 pC |
| 20% | 74% | 5% | 1% | 10.10 kV | 31 pC | 4.0 pC |
| 25% | 69% | 5% | 1% | 10.60 kV | 34 pC | 5.0 pC |
| 5% | 84% | 10% | 1% | 8.65 kV | 37 pC | 7.3 pC |
| 5% | 79% | 15% | 1% | 8.60 kV | 30 pC | 5.3 pC |

The measurement voltages have been calculated using the authors' specified condition,

\[
V_{\mathrm{measurement}}=V_{\mathrm{knee}}+200\ \mathrm V.
\]

The repeated reference mixture has been retained and explicitly flagged in the CSV.

### Tables 4 and 5: Simultaneous charge and streamer measurements

These tables are particularly interesting because they provide simultaneous measurements of

\[
Q_{\mathrm{ionic}},\quad
Q_{\mathrm{prompt}},\quad
P_{\mathrm{streamer}},\quad
P_{\mathrm{transition}},
\]

for seven different Cl-HFO concentrations and three detection efficiencies.

For example, at 95% efficiency:

| Cl-HFO | Ionic charge | Prompt charge | Streamers | Transition events |
|---:|---:|---:|---:|---:|
| 0% | 240 pC | 209 pC | 86% | 0% |
| 1% | 40 pC | 10 pC | 5% | 50% |
| 2% | 36 pC | 6 pC | 0% | 45% |
| 3% | 39 pC | 7 pC | 2% | 54% |
| 4% | 42 pC | 7 pC | 1% | 57% |
| 5% | 52 pC | 9 pC | 2% | 74% |
| 6% | 45 pC | 7 pC | 0% | 60% |

This illustrates why excluding streamers alone is insufficient to guarantee a clean avalanche dataset. Transition events can constitute a substantial fraction of the measured signals.

The complete CSV also includes the 90% and 96% efficiency configurations.

[Tables 1–2 CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/proto_et_al_2022/digitized/tables_1_2.csv) · [Tables 4–5 CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/proto_et_al_2022/digitized/tables_4_5.csv)

---

## 5. Lopes, Fonte & Mangiarotti (2012): Figure 1

I have inspected the original graphical structure of this figure.

![Lopes Figure 1 original charge spectra](sandbox:/mnt/data/rpc_digitization_phase03/experimental_data/lopes_fonte_mangiarotti_2012/figures/figure_1_raster_source.png)

Unfortunately, unlike the Fonte–Peskov spectra, this figure is embedded in the publisher PDF as a grayscale raster image of 690 × 887 pixels.

It contains five overlapping distributions in each panel. There are no separate vector paths from which the original histogram contents can be directly recovered.

| Property | Status |
|---|---|
| Original figure identified | Yes |
| Experimental interpretation established | Yes |
| Individual vector paths available | No |
| Complete numerical spectra recovered | Not yet |
| Original experimental histograms desirable | **Yes** |

Given your collaboration with Fonte, these histograms would be particularly worthwhile to request from Lopes or Fonte directly. Original data would eliminate much of the ambiguity associated with digitizing the overlapping distributions.

---

## 6. Repository and reproducibility

| Parameter | Status |
|---|---|
| Branch | `research/literature-benchmarks` |
| Latest commit | [`56e9e3a`](https://github.com/csoneira/rpc-avalanche-physics/commit/56e9e3a5f19f7fb535b21e2b40e94a7ac90d3b9a) |
| Phase 03 numerical row counts | Remotely verified |
| Source PDF checksums | Verified locally |
| Visual overlays | Inspected locally |
| Reconstructed SVGs | Committed |
| Changes outside `experimental_data/` | None |
| Model fitting | Not started |

The new reproduction script verifies the original PDF hashes and source coordinates before regenerating the figures.

**[reproduce_phase03.py](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/scripts/reproduce_phase03.py)**

The actual Phase 03 high-resolution source figures and overlays are in the downloadable archive. The GitHub visual index currently contains the corresponding reconstructed SVGs, rather than uploaded source-image overlays for these new panels.

[Complete visual review index](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/VISUAL_REVIEW.md)

---

## 7. Next digitization priorities

| Priority | Publication | Figure | Observable |
|---:|---|---|---|
| 1 | Fan et al. (2022) | 5 | Signal charge versus controlled avalanche propagation distance |
| 2 | Fan et al. (2022) | 7 | Effective Townsend coefficient versus field |
| 3 | Fan et al. (2022) | 8 | Electron drift velocity versus field |
| 4 | Stocco et al. (2024) | 2–4 | Ionization rate, drift velocity and longitudinal diffusion |
| 5 | Proto et al. (2022) | 9, 13, 14 | Ionic charge and prompt charge distributions |
| 6 | Blanco et al. (2023) | 2 | Mean charge and charge spectra versus voltage |
| 7 | Shiroya et al. (2019) | 2–3 | Charge spectra and mean charge versus voltage |

**Fan et al.'s Figure 5 deserves particularly high priority.** Its measurement of charge as a function of controlled avalanche propagation distance is more directly related to the underlying avalanche evolution law than a conventional mean-charge-versus-voltage scan.

All extracted datasets remain provisional pending scientific acceptance. The database is becoming sufficiently diverse to support a meaningful comparison of the analytical avalanche models, provided that we resolve the histogram calibration and experimental selection issues before fitting.

| **please lets keep digitizing** |
| :--- |

# Phase 04: Controlled avalanche development and gas transport measurements

The fourth digitization phase has been completed, adding **103 experimental measurements across seven figure panels** from Fan et al. (2022) and Stocco et al. (2024).

All numerical datasets, raw graphical coordinates, calibration records, reconstructed plots and reproduction scripts have been committed to the literature research branch.

**[Download the complete Phase 04 evidence archive](sandbox:/mnt/data/rpc_digitization_phase04.zip)**

**[Phase 04 scientific record on GitHub](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/PHASE04.md)**

## 1. Overall progress

| Phase | Numerical content | Rows |
|---|---|---:|
| 01 | Charge measurements and effective Townsend coefficients | 261 |
| 02 | Avalanche trajectories and charge measurements | 251 |
| 03 | Charge-spectrum intervals | 1,634 |
| 03 | Townsend coefficient measurements | 13 |
| 03 | Experimental tables | 29 |
| **04** | **Controlled avalanche development and gas transport** | **103** |
| | **Total** | **2,291** |

These rows represent different kinds of numerical information, including histogram intervals and sampled simulation trajectories. They should not be interpreted as statistically independent experimental observations.

## 2. New datasets

| Publication | Figure | Observable | Points |
|---|---|---|---:|
| Fan et al. (2022) | **5** | Signal charge versus avalanche propagation distance | 37 |
| Fan et al. (2022) | 7 | Effective Townsend coefficient versus electric field | 14 |
| Fan et al. (2022) | 8(a) | Electron drift velocity in trigger RPC gas | 4 |
| Fan et al. (2022) | 8(b) | Electron drift velocity in timing RPC gas | 10 |
| Stocco et al. (2024) | 2 | Effective ionization rate coefficient | 14 |
| Stocco et al. (2024) | 3 | Bulk electron drift velocity | 13 |
| Stocco et al. (2024) | 4 | Longitudinal electron diffusion | 11 |
| | | **Total** | **103** |

---

## 3. Fan et al. (2022): Figure 5

### Experimental avalanche development versus propagation distance

This is one of the most relevant experimental figures collected so far for our investigation of nonlinear avalanche evolution.

![Fan Figure 5 digitization overlay](sandbox:/mnt/data/rpc_digitization_phase04/experimental_data/fan_et_al_2022/validation/figure_5_overlay.png)

All 37 experimental markers have been recovered, including the region identified by the authors as saturation.

### Experimental conditions

| Parameter | Value |
|---|---|
| Detector | Ceramic RPC(II) |
| Gas gap | 0.5 mm |
| Electric field | 100 kV/cm |
| R134a | 85% |
| Isobutane | 5% |
| SF₆ | 10% |
| Primary ionization | Spatially controlled laser |
| Laser repetition rate | 10 Hz |
| Recovered drift-distance range | Approximately 20–92 µm |
| Recovered charge-equivalent electron range | \(7.87\times10^5\) to \(1.28\times10^7\) |
| Townsend coefficient reported by authors | \(47.2\ \mathrm{mm^{-1}}\) |

### Important physical distinction

Although the vertical axis is labelled *Number of Electrons*, the publication explains that the plotted quantity was obtained by integrating the measured signal waveform.

It must therefore be interpreted as a charge-equivalent electron count,

\[
N_Q=\frac{Q_{\mathrm{signal}}}{e},
\]

rather than automatically identified with the instantaneous electron population,

\[
N_e(x).
\]

For our simplified models, the appropriate comparison must account for signal induction. Under the previously discussed constant-weighting-field approximation,

\[
Q_{\mathrm{prompt}}(L)
=
eE_w\int_0^L N_e(x)\,\mathrm dx.
\]

The distinction between these observables is important when identifying the saturation parameter \(N_s\).

Nevertheless, the controlled propagation distance makes this dataset especially valuable. It provides experimental information on the transition from approximately exponential multiplication to nonlinear space-charge suppression at a fixed applied field.

### Available in GitHub

| File | Link |
|---|---|
| Original published figure preview | [PNG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/fan_et_al_2022/figures/figure_5_source_preview.png) |
| Digitization overlay | [SVG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/fan_et_al_2022/validation/figure_5_overlay.svg) |
| Reconstructed plot | [SVG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/fan_et_al_2022/validation/figure_5_reconstructed.svg) |
| Numerical dataset | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/fan_et_al_2022/digitized/figure_5.csv) |
| Calibration | [JSON](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/fan_et_al_2022/scripts/figure_5_calibration.json) |

The uploaded original preview has been verified against its local Git blob hash.

---

## 4. Fan et al. (2022): Figure 7

### Effective Townsend coefficient versus electric field

![Fan Figure 7 digitization overlay](sandbox:/mnt/data/rpc_digitization_phase04/experimental_data/fan_et_al_2022/validation/figure_7_overlay.png)

I have extracted 14 measurements performed by the authors:

- Ten measurements for the timing RPC mixture containing 10% SF₆.
- Four clearly distinguishable measurements for the trigger RPC mixture containing 0.3% SF₆.

Several overlapping low-field markers have been excluded because their individual graphical positions cannot be assigned reliably.

The Magboltz predictions and experimental measurements reproduced from other publications have not been included.

### Scientific relevance

The timing RPC measurements exhibit an apparent plateau in the experimentally inferred Townsend coefficient at higher fields.

This is particularly interesting for our investigation because it raises the question of whether an experimentally determined coefficient can always be interpreted as the unsuppressed coefficient,

\[
\alpha_0^{*}(E),
\]

or whether it may already incorporate additional physical effects associated with developed avalanches, signal formation or the experimental methodology.

The publication discusses discrepancies between the measured coefficients and the corresponding Magboltz predictions. I have therefore explicitly avoided classifying all these measurements as independently established space-charge-free coefficients.

[Numerical CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/fan_et_al_2022/digitized/figure_7.csv) · [Reconstructed plot](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/fan_et_al_2022/validation/figure_7_reconstructed.svg)

---

## 5. Fan et al. (2022): Figure 8

### Electron drift velocity

#### Trigger RPC gas mixture

![Fan Figure 8a digitization overlay](sandbox:/mnt/data/rpc_digitization_phase04/experimental_data/fan_et_al_2022/validation/figure_8a_overlay.png)

| Electric field (kV/cm) | Drift velocity (µm/ns) |
|---:|---:|
| 50 | 87.8 |
| 51 | 105.9 |
| 52 | 119.8 |
| 53 | 125.1 |

#### Timing RPC gas mixture

![Fan Figure 8b digitization overlay](sandbox:/mnt/data/rpc_digitization_phase04/experimental_data/fan_et_al_2022/validation/figure_8b_overlay.png)

Ten measurements have been recovered over approximately 70–110 kV/cm.

The last measurement, at 110 kV/cm, requires particular care because the authors report a streamer fraction of approximately 50%, compared with 10–12% below that field.

These datasets provide an independent constraint on the temporal avalanche evolution,

\[
\frac{\mathrm dN}{\mathrm dt}
=
v_d(E)\alpha_{\mathrm{eff}}(E,N)N.
\]

[Trigger RPC CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/fan_et_al_2022/digitized/figure_8a.csv) · [Timing RPC CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/fan_et_al_2022/digitized/figure_8b.csv)

---

## 6. Stocco et al. (2024): Figures 2–4

Unlike the Fan publication, the Stocco figures contain vector graphics. Their experimental marker positions and uncertainty-bar endpoints have been recovered directly from the PDF graphical objects.

### 6.1. Figure 2: Effective ionization rate coefficient

![Stocco Figure 2 digitization overlay](sandbox:/mnt/data/rpc_digitization_phase04/experimental_data/stocco_et_al_2024/validation/figure_2_overlay.png)

**14 experimental measurements extracted.**

The logarithmic vertical axis represents the absolute magnitude of the effective rate coefficient divided by gas number density.

The physical sign has been stored separately:

\[
R_{\mathrm{eff}}<0
\qquad \text{at }100,\ 120,\ 140\ \mathrm{Td},
\]

with positive values for the remaining measurements.

This prevents the attachment-dominated measurements from being inadvertently interpreted as positive ionization rates.

[CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/stocco_et_al_2024/digitized/figure_2.csv) · [Reconstructed plot](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/stocco_et_al_2024/validation/figure_2_reconstructed.svg)

### 6.2. Figure 3: Bulk electron drift velocity

![Stocco Figure 3 digitization overlay](sandbox:/mnt/data/rpc_digitization_phase04/experimental_data/stocco_et_al_2024/validation/figure_3_overlay.png)

**13 experimental measurements extracted.**

The measured bulk drift velocity ranges approximately from

\[
71.8\ \mathrm{\mu m/ns}
\]

at 100 Td to

\[
165.6\ \mathrm{\mu m/ns}
\]

at 330 Td.

The dataset distinguishes the measured bulk drift velocity from the flux drift velocity predicted by Magboltz. These are not necessarily interchangeable in an ionizing or attaching gas.

[CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/stocco_et_al_2024/digitized/figure_3.csv) · [Reconstructed plot](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/stocco_et_al_2024/validation/figure_3_reconstructed.svg)

### 6.3. Figure 4: Longitudinal electron diffusion

![Stocco Figure 4 digitization overlay](sandbox:/mnt/data/rpc_digitization_phase04/experimental_data/stocco_et_al_2024/validation/figure_4_overlay.png)

**11 experimental measurements extracted**, including the visible uncertainty bars.

Longitudinal diffusion is particularly relevant when investigating whether space-charge suppression can be adequately described by the electron population alone or whether the spatial distribution of the avalanche must also be included.

For example, a reduced-order description might eventually require

\[
\alpha_{\mathrm{eff}}
=
\alpha_{\mathrm{eff}}
(E,N,\sigma_L,\sigma_T),
\]

where \(\sigma_L\) and \(\sigma_T\) characterize the longitudinal and transverse dimensions of the avalanche.

The present measurements constrain longitudinal diffusion, not transverse diffusion. Additional information would be required to constrain both.

[CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/stocco_et_al_2024/digitized/figure_4.csv) · [Reconstructed plot](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/stocco_et_al_2024/validation/figure_4_reconstructed.svg)

---

## 7. A useful combined transport benchmark

With Phases 03 and 04, we have now recovered 51 measurements from Stocco's principal electron-transport figures.

| Observable | Symbol | Measurements |
|---|---|---:|
| Effective rate coefficient | \(R_{\mathrm{eff}}/n_g\) | 14 |
| Bulk drift velocity | \(W_r\) | 13 |
| Longitudinal diffusion | \(D_Ln_g\) | 11 |
| Effective SST Townsend coefficient | \(\alpha_{\mathrm{eff,SST}}/n_g\) | 13 |
| | **Total** | **51** |

The publication establishes a relationship between these quantities through

\[
\alpha_{\mathrm{eff,PT}}
=
\frac{R_{\mathrm{eff}}}{W_r}
\]

and the approximate SST expression

\[
\alpha_{\mathrm{eff,SST}}
\approx
\frac{W_r}{2D_L}
-
\sqrt{
\left(\frac{W_r}{2D_L}\right)^2
-
\frac{R_{\mathrm{eff}}}{D_L}
}.
\]

This provides an additional consistency check for the digitized transport data and is useful when deciding which effective ionization coefficient should enter the avalanche evolution model.

These derived quantities are correlated, however, and should not be treated as independent measurements in a combined statistical fit.

---

## 8. Repository verification

| Parameter | Status |
|---|---|
| Branch | `research/literature-benchmarks` |
| Latest commit | [`8ab7c68`](https://github.com/csoneira/rpc-avalanche-physics/commit/8ab7c680b34a048f71bae39d1d94290d81250ad4) |
| New numerical datasets | 7 |
| New numerical rows | 103 |
| Remote row counts verified | Yes |
| Numerical coordinate conversions verified remotely | Yes |
| Source overlays visually inspected | 7/7 |
| New reconstructed plots in GitHub | 7/7 |
| New original-source previews in GitHub | 1/7 |
| Changes outside `experimental_data/` | None |
| Codex involvement | None |
| Model fitting | Not started |

**Repository resources:**

[Visual review index](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/VISUAL_REVIEW.md) · [Phase 04 manifest](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/phase04_manifest.json) · [Reproduction script](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/scripts/reproduce_phase04.py)

The complete high-resolution source figures and overlays are included in the downloadable archive. Only the compact Fan Figure 5 original preview and overlay were additionally transferred to GitHub in this phase.

All datasets remain provisional pending independent scientific review. Fan's raster-based uncertainty endpoints are approximate, and the original numerical transport data remain preferable where available.

## 9. Next digitization priorities

I would now return to macroscopic experimental charge measurements, since we have collected a substantial independent gas transport benchmark.

| Priority | Publication | Figure | Observable |
|---:|---|---|---|
| 1 | Blanco et al. (2023) | 2 | Mean charge and charge spectra versus voltage |
| 2 | Shiroya et al. (2019) | 2–3 | Charge spectra and mean charge versus voltage |
| 3 | Proto et al. (2022) | 9, 13, 14 | Ionic charge and prompt charge distributions |
| 4 | Rigoletti et al. (2023) | 8, Table 3 | Avalanche charge distributions and mean charges |
| 5 | Ammosov et al. (2002) | 4 | Dependence on primary laser intensity |
| 6 | Lippmann & Riegler (2004) | Relevant avalanche evolution figures | Further numerical benchmarks |
| 7 | Fonte & Peskov (2002) | 6 | Fast-to-total charge correlations |

**The database now covers controlled avalanche propagation distance, numerical avalanche evolution, charge spectra, mean charge, ionization coefficients, drift velocity and diffusion.** This combination provides a considerably stronger foundation for validating the simplified space-charge models than charge-versus-voltage measurements alone.

| **fantastic, lets keep going with the digitization** |
| :--- |

# Phase 05: Experimental charge distributions and voltage dependence

The fifth digitization phase has added data from **five further publications**, with particular emphasis on experimental charge spectra, voltage-dependent charge measurements and the influence of primary ionization.

The cumulative database now contains **2,816 numerical representation rows**, although these include histogram bins, sampled trajectories and correlated observables rather than exclusively independent measurements.

## 1. New datasets

| Publication | Figure or table | Observable | New rows |
|---|---|---|---:|
| Blanco et al. (2023) | 2(a) | Efficiency versus voltage | 18 |
| Blanco et al. (2023) | 2(a) | Mean induced charge versus voltage | 15 |
| Blanco et al. (2023) | 2(b) | Streamer fraction versus voltage | 15 |
| Blanco et al. (2023) | 2(c) | Four experimental charge spectra | 400 |
| Ammosov et al. (2002) | 4(a) | Avalanche and streamer charge versus laser intensity | 12 |
| Ammosov et al. (2002) | 4(b) | Streamer fraction versus laser intensity | 7 |
| Shiroya et al. (2019) | 2 | Published Polya fit mean charges | 5 |
| Shiroya et al. (2019) | 3 | Mean charge versus voltage | 5 |
| Shiroya et al. (2019) | 3 | Calculated gain versus voltage | 5 |
| Proto et al. (2022) | 9 | Ionic charge versus shifted voltage, partial extraction | 39 |
| Rigoletti et al. (2023) | Table 3 | Mean avalanche and streamer charges | 4 |
| | | **Total** | **525** |

All numerical datasets have been committed to the dedicated literature branch. No simulator files have been modified.

**[Download the complete Phase 05 evidence archive](sandbox:/mnt/data/rpc_digitization_phase05.zip)**

The archive contains 72 files, including high-resolution source figures, digitization overlays, numerical datasets, calibration records and the extraction script.

[Phase 05 scientific record on GitHub](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/PHASE05.md)

## 2. Blanco et al. (2023): Sealed resistive plate chambers

### 2.1. Figure 2(c): Experimental charge spectra

![Blanco charge spectra digitization overlay](sandbox:/mnt/data/rpc_digitization_phase05/experimental_data/blanco_fonte_lopes_2023/validation/figure_2c_overlay.png)

All four histogram traces have been extracted directly from the original PDF vector paths.

Unlike the Fonte–Peskov spectra extracted during Phase 03, these distributions have a linear vertical axis. This allowed me to establish the bin contents with considerably less ambiguity.

The 357 horizontal vector segments are consistent with 400 histogram bins, each one arbitrary charge unit wide. The maximum discrepancy between the calibrated graphical height and its nearest integer count is less than 0.005 count.

| Voltage per gap | Recovered bins | Sum of displayed counts | Maximum bin count |
|---:|---:|---:|---:|
| 5,800 V | 100 | 2,389 | 673 |
| 6,000 V | 100 | 3,820 | 418 |
| 6,200 V | 100 | 4,188 | 166 |
| 6,400 V | 100 | 4,107 | 80 |

These count totals correspond only to the displayed charge range, not necessarily to the complete experimental event samples.

### Experimental conditions

| Parameter | Value |
|---|---|
| Number of gaps | 2 |
| Individual gap thickness | 1 mm |
| R134a | 97.5% |
| SF₆ | 2.5% |
| Irradiation | Cosmic-ray muons |
| Average temperature | 20.3 °C |
| Average atmospheric pressure | 1,001 mbar |
| Charge definition | Sum of induced strip charges |
| Charge units | Arbitrary units |

**Important limitation:** the published charge scale is not calibrated in pC. Consequently, these spectra are suitable for comparing distribution shapes and relative charge evolution, but absolute charge fitting requires an independent readout calibration.

[Numerical histogram bins](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/blanco_fonte_lopes_2023/digitized/figure_2c_bins.csv) · [Reconstructed spectra](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/blanco_fonte_lopes_2023/validation/figure_2c_reconstructed.svg)

### 2.2. Figures 2(a) and 2(b): Voltage scans

![Blanco mean charge digitization](sandbox:/mnt/data/rpc_digitization_phase05/experimental_data/blanco_fonte_lopes_2023/validation/figure_2a_charge_overlay.png)

![Blanco streamer fraction digitization](sandbox:/mnt/data/rpc_digitization_phase05/experimental_data/blanco_fonte_lopes_2023/validation/figure_2b_overlay.png)

All three observables have been extracted separately for the two front-end electronics thresholds, −30 mV and −40 mV.

These data will allow simultaneous comparisons of

\[
\varepsilon(V),\qquad
\langle Q(V)\rangle,\qquad
P_{\mathrm{streamer}}(V).
\]

The original paper reports that at the selected operating voltage of 6,200 V per gap, the efficiency is 95.7%, the mean charge is 22 arbitrary units and the streamer probability is 0.5%.

These reported values provide useful cross-checks of the graphical calibration.

[Efficiency CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/blanco_fonte_lopes_2023/digitized/figure_2a_eff.csv) · [Mean charge CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/blanco_fonte_lopes_2023/digitized/figure_2a_charge.csv) · [Streamer fraction CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/blanco_fonte_lopes_2023/digitized/figure_2b.csv)

---

## 3. Ammosov et al. (2002): Figure 4

### Influence of primary ionization on avalanche development

![Ammosov Figure 4a digitization](sandbox:/mnt/data/rpc_digitization_phase05/experimental_data/ammosov_et_al_2002/validation/figure_4a_overlay.png)

This experiment is particularly relevant because the applied voltage is held constant while the laser intensity varies.

| Experimental parameter | Value |
|---|---|
| Gas gap | 2 mm |
| Applied voltage | 7.8 kV |
| Nominal electric field | 39 kV/cm |
| Argon | 54% |
| Isobutane | 36% |
| CF₃Br | 10% |
| Independent variable | Relative laser intensity, \(I/I_0\) |
| Measured quantity | Mean induced charge |

The avalanche and streamer-B populations have been digitized separately.

![Ammosov Figure 4b digitization](sandbox:/mnt/data/rpc_digitization_phase05/experimental_data/ammosov_et_al_2002/validation/figure_4b_overlay.png)

Figure 4(b) additionally establishes the dependence of streamer-B probability on laser intensity.

### Scientific relevance

Most charge measurements investigate the response to a changing electric field:

\[
Q=Q(E).
\]

This experiment instead provides a constraint on the response to changing primary ionization at fixed field:

\[
Q=Q(N_0)\big|_E.
\]

For our nonlinear avalanche equation,

\[
\frac{\mathrm dN}{\mathrm dx}
=
\alpha_0 f(N;N_s,b)N,
\]

this represents a complementary validation direction.

However, the conversion from laser intensity to initial electron population has not been independently calibrated. We should therefore retain \(I/I_0\) as the measured independent variable rather than assume a known proportionality to \(N_0\).

[Charge CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/ammosov_et_al_2002/digitized/figure_4a.csv) · [Streamer fraction CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/ammosov_et_al_2002/digitized/figure_4b.csv)

---

## 4. Shiroya et al. (2019): Monogap charge measurements

### Figures 2 and 3

![Shiroya mean charge digitization](sandbox:/mnt/data/rpc_digitization_phase05/experimental_data/shiroya_et_al_2019/validation/figure_3_charge_overlay.png)

The publication provides the mean charges directly in the printed Polya fit parameter boxes in Figure 2. I have therefore transcribed those values rather than relying exclusively on Figure 3 digitization.

### Experimental conditions

| Parameter | Value |
|---|---|
| Detector | Oil-free bakelite monogap RPC |
| Gas gap | Approximately 2 mm |
| Argon | 34% |
| R134a | 57% |
| Isobutane | 9% |
| Irradiation | Cosmic-ray muons |

### Published mean charge measurements

| Voltage (V) | Nominal field (kV/cm) | Polya mean charge (pC) | Printed fit uncertainty (pC) |
|---:|---:|---:|---:|
| 8,200 | 41 | 166.3 | 0.1146 |
| 8,400 | 42 | 168.8 | 0.09988 |
| 8,600 | 43 | 170.7 | 0.1031 |
| 8,800 | 44 | 164.6 | 0.09701 |
| 9,000 | 45 | 186.0 | 0.1835 |

The decrease at 8,800 V is explicitly acknowledged by the authors, who do not establish its cause. I have retained it without modification.

The printed uncertainties correspond to the fitted parameter and should not be interpreted as the complete experimental systematic uncertainty.

The calculated gain has also been digitized, but it is derived from the charge measurements and the authors' primary ionization estimate. It is therefore **not an independent observable**.

### Available in GitHub

| Evidence | Link |
|---|---|
| Original figure preview | [PNG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/shiroya_et_al_2019/figures/figure_3_source_preview.png) |
| Combined digitization overlay | [SVG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/shiroya_et_al_2019/validation/figure_3_overlay.svg) |
| Exact published mean charges | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/shiroya_et_al_2019/digitized/figure_2_polya_mean.csv) |
| Digitized gain | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/shiroya_et_al_2019/digitized/figure_3_gain.csv) |

For subsequent fitting, the directly transcribed charge values should take precedence over their digitized graphical equivalents. The full charge spectra in Figure 2 remain to be digitized.

---

## 5. Proto et al. (2022): Figure 9

### Ionic charge versus shifted voltage

![Proto Figure 9 digitization overlay](sandbox:/mnt/data/rpc_digitization_phase05/experimental_data/proto_et_al_2022/validation/figure_9_ionic_subset_overlay.png)

I have extracted a conservative subset of 39 clearly distinguishable ionic-charge markers from the embedded raster image.

| Cl-HFO concentration | Recovered points |
|---:|---:|
| 0% | 2 |
| 1% | 5 |
| 2% | 6 |
| 3% | 5 |
| 4% | 8 |
| 5% | 7 |
| 6% | 6 |
| **Total** | **39** |

The colour of every selected marker was checked against the native source image to verify its gas-mixture assignment.

The original horizontal axis is

\[
\Delta V=V-V_{50\%},
\]

where \(V_{50\%}\) differs between gas mixtures.

This dataset therefore cannot yet be used directly to determine

\[
\alpha_{\mathrm{eff}}(E,N)
\]

without recovering the absolute operating voltages.

Overlapping markers and uncertainty bars remain unresolved. The current extraction is deliberately classified as partial.

[Numerical CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/proto_et_al_2022/digitized/figure_9_ionic_subset.csv) · [Reconstructed plot](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/proto_et_al_2022/validation/figure_9_ionic_subset_reconstructed.svg)

---

## 6. Rigoletti et al. (2023): Table 3

### Separately measured avalanche and streamer charges

This table is particularly useful because the authors explicitly distinguish avalanche charge from streamer charge.

| Gas mixture | Mean avalanche charge (pC) | Mean streamer charge (pC) | Streamer probability |
|---|---:|---:|---:|
| Standard | 1.90 ± 0.01 | 70.4 ± 0.4 | 0.8 ± 0.1% |
| 30% CO₂ + 0.6% SF₆ | 2.40 ± 0.01 | 102.5 ± 1.1 | 3.9 ± 0.2% |
| 30% CO₂ + 0.9% SF₆ | 2.40 ± 0.01 | 99.9 ± 0.9 | 2.9 ± 0.2% |
| 40% CO₂ + 0.9% SF₆ | 2.10 ± 0.10 | 86.0 ± 0.8 | 3.0 ± 0.2% |

The measurements were performed with a muon beam at each gas mixture's respective working point.

The numerical file additionally preserves the reported time resolution, cluster size and time-over-threshold measurements.

[Complete Table 3 CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/rigoletti_et_al_2023/digitized/table_3.csv)

I also inspected Figure 8. Its charge distributions are vertically displaced for visual comparison and have no calibrated vertical axis. Consequently, their shape could be extracted, but absolute histogram counts cannot be established from that figure alone.

---

## 7. Cumulative database progress

| Phase | Principal contribution | Numerical rows |
|---|---|---:|
| 01 | Mean charge and effective Townsend coefficient | 261 |
| 02 | Avalanche trajectories and cross-gap charge dependence | 251 |
| 03 | Charge-spectrum intervals, Townsend measurements and tables | 1,676 |
| 04 | Controlled avalanche path length and gas transport | 103 |
| **05** | **Experimental charge spectra, voltage scans and primary intensity** | **525** |
| | **Total** | **2,816** |

## 8. Repository verification

| Parameter | Status |
|---|---|
| Branch | `research/literature-benchmarks` |
| Latest commit | [`682de6f`](https://github.com/csoneira/rpc-avalanche-physics/commit/682de6f3896eb994d5ba254252472b55d9a563cd) |
| New repository files added or updated | 65 |
| Numerical row counts | Verified remotely |
| Graphical-to-physical coordinate conversions | Verified remotely |
| Histogram interval-to-bin reconstruction | Verified remotely |
| Source overlays | Inspected locally |
| Reconstructed plots | Committed |
| Original source previews | Shiroya Figure 3 added |
| Changes outside `experimental_data/` | None |
| Codex involvement | None |
| Model fitting | Not started |

The development branch has advanced independently during this work. I have not modified it.

All new datasets remain provisional. In particular, Ammosov's visible error bars, the remaining Proto markers and the complete Shiroya spectra still require extraction. Most new original figure images remain in the downloadable evidence archive, although their reconstructed plots and numerical data are available in GitHub.

**Repository entry points:**

[Visual review index](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/VISUAL_REVIEW.md) · [Benchmark catalogue](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/catalogue.csv) · [Phase 05 manifest](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/phase05_manifest.json) · [Reproduction script](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/scripts/reproduce_phase05.py)

## 9. Next digitization priorities

| Priority | Publication | Figure | Observable |
|---:|---|---|---|
| 1 | Lippmann & Riegler (2004) | 23 and related figures | Effective Townsend evolution and spatial avalanche development |
| 2 | Lippmann (2003), doctoral thesis | Relevant numerical figures | Avalanche evolution under different physical conditions |
| 3 | Abbrescia et al. (2026) | 2 | Electron and positive-ion population versus propagation distance |
| 4 | Shiroya et al. (2019) | 2(a–e) | Five experimental charge spectra |
| 5 | Proto et al. (2022) | 13–14 | Charge versus efficiency and prompt-charge distributions |
| 6 | RPC ECOGas@GIF++ (2024) | Relevant charge figures | Gas-mixture and irradiation-rate dependence |
| 7 | Rigoletti et al. (2023) | 4 and 8 | Relative charge-distribution shapes |
| 8 | Mangiarotti et al. (2006) | Relevant comparison figures | Historical comparison of analytical space-charge models |

I would prioritize the Lippmann numerical results in the next phase. We now have a substantially broader experimental charge database, and additional direct numerical constraints on \(\alpha_{\mathrm{eff}}(N)\) and \(N(x)\) would help balance the experimental and numerical validation components of the research programme.

| **ok lets keep going. but please, make sure the pngs are ni the github as well, i see some of the "see in local" or something like that, and i dont like it** |
| :--- |

## Visual evidence policy

I agree that the GitHub repository should be self-contained for scientific review, without requiring you to download separate evidence archives.

The intended standard for every digitized figure is:

| Artifact | Required in GitHub |
|---|---|
| Original published figure, PNG | Yes |
| Digitization overlay, PNG | Yes |
| Reconstructed numerical plot | Yes |
| Numerical CSV | Yes |
| Raw graphical coordinates | Yes |
| Calibration parameters | Yes |
| Reproduction script | Yes |
| Scientific review notes | Yes |
| Complete original PDF | No, retained locally |

A reconstructed plot alone does not satisfy the visual validation requirement. Existing entries marked “Local archive” need to be supplemented with their actual source images and overlays.

## Phase 06: Numerical avalanche development

I have recovered the original source material and prepared the next numerical extraction, concentrating on Lippmann and Riegler (2004) and the 2026 RCC simulation publication.

| Publication | Figure | Observable | Extracted rows |
|---|---|---|---:|
| Lippmann & Riegler (2004) | 18(a) | Electron population versus time, logarithmic scale | 52 |
| Lippmann & Riegler (2004) | 18(b) | Electron population versus time, linear scale | 31 |
| Lippmann & Riegler (2004) | 18(c) | Induced current versus time | 30 |
| Lippmann & Riegler (2004) | 18(d) | Induced charge versus time | 26 |
| Lippmann & Riegler (2004) | 23 | Printed electron populations at six simulation times | 6 |
| RCC simulation (2026) | 2 | Electron population versus propagation distance | 26 |
| RCC simulation (2026) | 2 | Positive-ion production per propagation step | 26 |
| | | **Total** | **197** |

These numerical extractions are prepared locally but have not yet been committed or independently accepted.

### Scientific relevance

The Lippmann Figure 18 datasets are particularly valuable because they provide three related observables:

\[
N_e(t),\qquad i_{\mathrm{ind}}(t),\qquad Q_{\mathrm{ind}}(t).
\]

This permits a comparison of both avalanche multiplication and induced-signal formation, rather than merely the final avalanche population.

Figures 18(a) and 18(b) represent the same trajectories on different scales and must not be treated as independent measurements.

## PNG publication status

I confirmed that 90 PNG files are available across the six local digitization directories.

However, the GitHub connection still lacks a direct mechanism for reading binary files from the execution container. Individual compact PNGs can be transferred through base64 encoding, as demonstrated in previous phases, but the complete image collection has not yet been transferred.

**I will not classify Phase 06 as completed or claim that the PNGs are published when they are not.** No new repository commit has been made in this turn.

The existing [GitHub visual review index](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/VISUAL_REVIEW.md) remains the authoritative record of currently available online visual evidence.

The outstanding priority is now both numerical extraction and complete publication of its visual evidence. Your requirement is clear: the repository should contain the actual PNGs necessary to independently assess digitization quality.

| **i just think that having the comparison with the original figure is essential for validation. so please keep going** |
| :--- |

## 1. Visual validation improvement

I have now added **11 native PNG digitization overlays** to GitHub, covering every original-source PNG preview that was previously published.

These are generated from the actual source images and the existing extraction coordinates, not from reconstructed numerical curves.

| Publication | Figures with native PNG comparisons |
|---|---|
| Aielli et al. (2003) | 1, 2, 7 |
| Ammosov et al. (2002) | 3(a), 3(b) |
| Fonte & Peskov (2002) | 5 |
| Lippmann & Riegler (2003) | 6(a) |
| Lippmann et al. (2009) | 8(a), 8(b) |
| Fan et al. (2022) | 5 |
| Shiroya et al. (2019) | 3 |

For example, you can now open these pairs directly:

| Benchmark | Published figure | Digitization comparison |
|---|---|---|
| Fan, Fig. 5 | [Original PNG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/fan_et_al_2022/figures/figure_5_source_preview.png) | [Overlay PNG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/fan_et_al_2022/validation/figure_5_overlay.png) |
| Lippmann, Fig. 8(b) | [Original PNG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_vincke_riegler_2009/figures/figure_8b_source_preview.png) | [Overlay PNG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_vincke_riegler_2009/validation/figure_8b_overlay.png) |
| Aielli, Fig. 2 | [Original PNG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/aielli_et_al_2003/figures/figure_2_source_preview.png) | [Overlay PNG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/aielli_et_al_2003/validation/figure_2_overlay.png) |

These images remain compact source previews rather than full-resolution renders. No numerical data were changed during this conversion.

## 2. New side-by-side validation gallery

I have created a dedicated page where the published figures and digitization overlays are displayed side by side, directly within GitHub.

**[Open the PNG comparison gallery](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/PNG_GALLERY.md)**

This is now the recommended starting point for your visual inspection.

I have also updated the repository's data contract: **a graphical dataset cannot be classified as accepted unless both the original source figure and its digitization overlay are available as PNG files in the repository.**

## 3. Phase 06: Numerical avalanche development

The previously prepared numerical extractions have now been committed, adding 197 numerical rows.

| Publication | Figure | Observable | Rows |
|---|---|---|---:|
| Lippmann & Riegler (2004) | 18(a) | \(N_e(t)\), logarithmic scale | 52 |
| Lippmann & Riegler (2004) | 18(b) | \(N_e(t)\), linear scale | 31 |
| Lippmann & Riegler (2004) | 18(c) | Induced current | 30 |
| Lippmann & Riegler (2004) | 18(d) | Induced charge | 26 |
| Lippmann & Riegler (2004) | 23 | Printed electron populations | 6 |
| RCC simulation (2026) | 2 | Electron population versus distance | 26 |
| RCC simulation (2026) | 2 | Positive-ion spatial profile | 26 |
| | | **Total** | **197** |

### Lippmann & Riegler: Figure 18

![Lippmann Figure 18 digitization overlay](https://raw.githubusercontent.com/csoneira/rpc-avalanche-physics/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/validation/figure_18_overlay.png)

[Original published figure](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/figures/figure_18_source_preview.png) · [PNG overlay](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/validation/figure_18_overlay.png)

This benchmark provides simultaneous constraints on

\[
N_e(t),\qquad i_{\mathrm{ind}}(t),\qquad Q_{\mathrm{ind}}(t).
\]

The 1.5-D and 2-D simulations represent separate random avalanche histories. Consequently, differences between their maximum electron populations cannot be attributed exclusively to simulation dimensionality.

### RCC simulation: Figure 2

![RCC electron and positive-ion digitization overlay](https://raw.githubusercontent.com/csoneira/rpc-avalanche-physics/research/literature-benchmarks/experimental_data/rcc_2026/validation/figure_2_overlay.png)

[Original published figure](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/rcc_2026/figures/figure_2_source_preview.png) · [PNG overlay](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/rcc_2026/validation/figure_2_overlay.png)

The lower panel represents the final spatial distribution of positive ions per 4 µm propagation step, rather than the cumulative ion population.

Both uploaded overlay images were retrieved from GitHub and visually inspected. All six new digitized graphical panels now have online source comparisons.

## 4. Cumulative progress

| Phase | Numerical rows |
|---|---:|
| Phase 01 | 261 |
| Phase 02 | 251 |
| Phase 03 | 1,676 |
| Phase 04 | 103 |
| Phase 05 | 525 |
| Phase 06 | 197 |
| **Total** | **3,013** |

These include histogram intervals, sampled trajectories and correlated observables, rather than exclusively independent experimental measurements.

### Online visual evidence

| Parameter | Current status |
|---|---:|
| Original-source PNG files | 13 |
| Native overlay PNG files | 13 |
| Digitized graphical records with online comparisons | 18/36 |
| New Phase 06 graphical panels with online comparisons | **6/6** |
| Remaining graphical records requiring PNG publication | 18 |

The remaining images still require transfer. I have explicitly marked them as pending publication rather than implying that they are available for online validation.

The six directly transcribed populations from Lippmann's Figure 23 also require an online source image.

## 5. Repository status

| Parameter | Status |
|---|---|
| Branch | `research/literature-benchmarks` |
| Latest commit | [`3f0b7c2`](https://github.com/csoneira/rpc-avalanche-physics/commit/3f0b7c219f20983a67828403045b5427ad4ef71a) |
| Files added or updated | 62 |
| Published PNG pairs | Remotely verified |
| New numerical row counts | Remotely verified |
| Changes outside `experimental_data/` | None |
| Simulator modifications | None |
| Model fitting | Not started |

**Principal repository resources:**

- [Side-by-side PNG comparison gallery](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/PNG_GALLERY.md)
- [Complete visual evidence inventory](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/VISUAL_REVIEW.md)
- [Phase 06 scientific record](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/PHASE06.md)
- [Updated scientific data contract](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/DATA_CONTRACT.md)

## 6. Next priorities

The next extraction phase should balance new scientific data with completion of the visual evidence.

| Priority | Task |
|---:|---|
| 1 | Publish Fonte–Peskov Figure 3 charge-spectrum comparisons |
| 2 | Publish Blanco's original charge spectra and overlays |
| 3 | Complete Stocco and Fan transport-measurement PNG comparisons |
| 4 | Digitize the five Shiroya experimental charge spectra |
| 5 | Extract additional numerical benchmarks from Lippmann's doctoral thesis |
| 6 | Investigate Mangiarotti's analytical space-charge model comparisons |

The principal remaining technical limitation is the transfer of high-resolution binary images. The currently published previews are compact monochrome PNGs, which are sufficient for many coordinate checks but may require higher-resolution colour versions where series overlap.

**Visual comparison is now a formal scientific acceptance requirement, not merely an optional illustration accompanying the numerical datasets.**

| **keep going** |
| :--- |

## 1. Additional visual comparisons published

Two important missing comparisons have now been added to GitHub. I have preserved the original colour coding for Blanco's charge spectra because it identifies the individual operating voltages.

| Publication | Figure | Numerical content | Original | Comparison |
|---|---|---|---|---|
| Blanco et al. (2023) | 2(c) | 400 histogram bins, 357 graphical intervals | [PNG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/blanco_fonte_lopes_2023/figures/figure_2c_source_preview.png) | [Overlay PNG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/blanco_fonte_lopes_2023/validation/figure_2c_overlay.png) |
| Stocco et al. (2024) | 5 | 13 measured SST Townsend coefficients | [PNG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/stocco_et_al_2024/figures/figure_5_sst_source_preview.png) | [Overlay PNG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/stocco_et_al_2024/validation/figure_5_sst_overlay.png) |

No numerical values were modified. These additions close two existing visual-validation gaps.

## 2. Fonte & Peskov (2002): Complete charge-spectrum comparison

The original six-panel figure and its digitization overlay are now available in GitHub.

![Fonte and Peskov charge spectra overlay](https://raw.githubusercontent.com/csoneira/rpc-avalanche-physics/research/literature-benchmarks/experimental_data/fonte_peskov_2002/validation/figure_3_overlay.png)

All **1,634 graphical intervals across 18 experimental charge spectra** are represented in the overlay.

[Original PNG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/fonte_peskov_2002/figures/figure_3_source_preview.png) · [Overlay PNG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/fonte_peskov_2002/validation/figure_3_overlay.png)

The ambiguity concerning the logarithmic floor and the voltage-to-trace assignment remains documented. No unsupported histogram normalization has been introduced.

## 3. Shiroya et al. (2019): Complete published Polya fit parameters

I recovered all four printed fit parameters, including their reported uncertainties, for the five operating voltages.

![Original Shiroya Polya fit parameter boxes](https://raw.githubusercontent.com/csoneira/rpc-avalanche-physics/research/literature-benchmarks/experimental_data/shiroya_et_al_2019/figures/figure_2_polya_fit_boxes.png)

The authors use the function

\[
F(Q)=
c\frac{(b+1)^{b+1}}{b!}
\left(\frac{Q}{a}\right)^b
\exp\left[-(b+1)\frac{Q}{a}\right]+d.
\]

### Transcribed parameters

| Voltage (V) | \(a\) (pC) | \(b\) | \(c\) | \(d\) |
|---:|---:|---:|---:|---:|
| 8,200 | 166.3 | 139 | 513.5 | −1,912 |
| 8,400 | 168.8 | 139 | 805.1 | −3,157 |
| 8,600 | 170.7 | 139 | 573.9 | −2,089 |
| 8,800 | 164.6 | 139 | 670.3 | −2,182 |
| 9,000 | 186.0 | 139 | 189.2 | −323.7 |

The complete CSV preserves all 20 parameter values and their associated printed uncertainties.

[Complete parameter CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/shiroya_et_al_2019/digitized/figure_2_polya_parameters.csv) · [Original fit-box crops](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/shiroya_et_al_2019/figures/figure_2_polya_fit_boxes.png)

### Important mathematical limitation

All five fitted distributions contain a negative additive constant \(d\). Consequently,

\[
\lim_{Q\rightarrow\infty}F(Q)=d<0.
\]

The published fitted function therefore cannot be interpreted as a globally valid probability density.

Furthermore, the shape parameter \(b\) is printed as 139 for every voltage. Whether it was constrained during fitting has not been established.

These observations are important when comparing the published Polya fits with our stochastic avalanche models.

### Histogram extraction status

I extracted the five individual raster images from the PDF at their native resolution. However, a conservative numerical extraction test for the 8,200 V spectrum recovered only 10 of 69 sampled positions unambiguously.

The principal difficulties are overlapping fitted curves, nearly vertical graphical segments and ambiguity near the logarithmic floor. I have therefore not published an artificially incomplete histogram as a complete experimental distribution.

## 4. Updated cumulative progress

| Parameter | Previous phase | Current phase |
|---|---:|---:|
| Numerical representation rows | 3,013 | 3,013 |
| Original-source/overlay PNG pairs | 13 | **16** |
| Graphical records with online comparisons | 18 | **21** |
| Graphical records awaiting PNG publication | 18 | **15** |
| Shiroya fit parameters recorded | 5 | **20** |
| Online graphical validation coverage | 50.0% | **58.3%** |

The numerical row count remains unchanged because the additional Shiroya parameters enrich five existing measurement records rather than constitute independent observations.

## 5. Repository verification

| Parameter | Status |
|---|---|
| Branch | `research/literature-benchmarks` |
| Latest commit | [`292c20c`](https://github.com/csoneira/rpc-avalanche-physics/commit/292c20cc51152282f5d26f0d05cd9e998ab1472d) |
| Files added or updated | 21 |
| PNG pairs remotely verified by blob hashes | 16/16 |
| Visual gallery updated | Yes |
| Changes outside `experimental_data/` | None |
| Scientific acceptance | Pending |

**[Open the updated side-by-side PNG gallery](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/PNG_GALLERY.md)**

[Phase 07 scientific record](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/PHASE07.md) · [Visual evidence inventory](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/VISUAL_REVIEW.md)

## 6. Next priorities

| Priority | Task |
|---:|---|
| 1 | Complete Fan and Stocco transport PNG comparisons |
| 2 | Publish the remaining RCC and Lippmann original-figure comparisons |
| 3 | Extract additional numerical benchmarks from Lippmann's doctoral thesis |
| 4 | Investigate Mangiarotti's analytical space-charge models |
| 5 | Extend the experimental charge-distribution database |
| 6 | Complete the remaining source-table evidence |

The remaining limitation is binary image transfer. The newly uploaded PNGs are reduced-resolution source crops, with Blanco retaining the original series colours. Full-resolution visual evidence remains preferable for final scientific acceptance.

| **Please keep going. You are doing fantastically.** |
| :--- |

# Phase 08: Fixed-length single-avalanche multiplication spectra

The most scientifically significant addition in this phase is the experimental benchmark from **Mangiarotti et al. (2006), Figure 1**, which directly compares three space-charge saturation models using single avalanches of controlled length.

[Original publication, DOI: 10.1016/j.nuclphysbps.2006.07.024](https://doi.org/10.1016/j.nuclphysbps.2006.07.024)

## 1\. New numerical datasets

| Series | Evidence type | Extracted points |
|--------|--------|--------|
| Measured multiplication spectrum | Experimental | 32 |
| Exponential, average space charge | Analytical | 32 |
| Raether model | Analytical | 32 |
| Fonte model | Analytical | 32 |
| Aielli model | Analytical | 32 |
| **Total** |  | **160** |

The analytical curves have been sampled at the same multiplication values as the experimental measurements. This facilitates direct model comparisons without requiring interpolation of the experimental data.

### Original figure and numerical validation

**Original publication**

![Original Mangiarotti figure](https://raw.githubusercontent.com/csoneira/rpc-avalanche-physics/research/literature-benchmarks/experimental_data/mangiarotti_et_al_2006/figures/figure_1_source_preview.png)

**Experimental digitization**

![Experimental digitization overlay](https://raw.githubusercontent.com/csoneira/rpc-avalanche-physics/research/literature-benchmarks/experimental_data/mangiarotti_et_al_2006/validation/figure_1_overlay.png)

All 32 experimental markers were recovered directly from the PDF vector objects, including those partially overlapping the legend.

The analytical curves have their own separate validation image\:

![Analytical model digitization overlay](https://raw.githubusercontent.com/csoneira/rpc-avalanche-physics/research/literature-benchmarks/experimental_data/mangiarotti_et_al_2006/validation/figure_1_models_overlay.png)

The orange circles indicate extracted coordinates. The original model colours have been preserved.

[Original PNG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/mangiarotti_et_al_2006/figures/figure_1_source_preview.png) · [Experimental overlay](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/mangiarotti_et_al_2006/validation/figure_1_overlay.png) · [Analytical overlay](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/mangiarotti_et_al_2006/validation/figure_1_models_overlay.png)

## 2\. Scientific importance of this benchmark

| Experimental parameter | Value |
|--------|--------|
| Gas gap | 0.3 mm |
| Applied voltage | 2.6 kV |
| Nominal electric field | 86.67 kV/cm |
| Primary ionization | Single cathode photoelectron |
| Avalanche propagation length | Fixed |
| Gas | Standard timing RPC mixture |
| Observable | Total produced charge calibrated to electron multiplication |
| Normalization | Probability density |

This experiment minimizes the influence of fluctuations in primary ionization position and avalanche propagation length. It therefore provides a particularly direct constraint on the stochastic space-charge mechanism.

The authors explicitly distinguish between the average-space-charge model,

\[
\frac{\mathrm dM}{\mathrm dx}
=
\alpha_0 M
\frac{M_s}{\langle M\rangle+M_s},
\]

and the fully stochastic model,

\[
\frac{\mathrm dM}{\mathrm dx}
=
\alpha_0 M
\frac{M_s}{M+M_s}.
\]

The second formulation introduces an avalanche-specific negative-feedback mechanism. The authors conclude that this mechanism is necessary to reproduce the observed compression of the multiplication distribution.

However, they also conclude that the differences among the Raether, Fonte and Aielli saturation models are too small to discriminate experimentally with this dataset.

## 3\. Numerical calibration check

Recovered density integral

# 1.000612

Trapezoidal integration over displayed markers

Deviation from unity

# 0.0612%

No artificial renormalization applied

Experimental peak position

# 1.252 × 10⁷

Electrons

Reported saturation scale

# \(6–7) × 10⁶

Electrons, from the authors' separate voltage-dependence fit

The near-unity integral is a strong consistency check on the graphical axis calibration. It does not establish that the original histogram bins or statistical uncertainties have been recovered.

The experimental distribution also appears narrower and more strongly peaked than the published analytical curves. Without the original event counts and uncertainties, this discrepancy should not be converted into a statistical goodness-of-fit conclusion.

[Experimental CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/mangiarotti_et_al_2006/digitized/figure_1.csv) · [Analytical CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/mangiarotti_et_al_2006/digitized/figure_1_models.csv) · [Calibration record](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/mangiarotti_et_al_2006/scripts/figure_1_calibration.json)

## 4\. Additional PNG validation: Fan et al. (2022)

Both electron drift-velocity panels from Figure 8 now have a grouped original-source PNG and digitization overlay in GitHub.

**Original figure**

![Fan original drift velocity figure](https://raw.githubusercontent.com/csoneira/rpc-avalanche-physics/research/literature-benchmarks/experimental_data/fan_et_al_2022/figures/figure_8_source_preview.png)

**Digitization overlay**

![Fan drift velocity digitization](https://raw.githubusercontent.com/csoneira/rpc-avalanche-physics/research/literature-benchmarks/experimental_data/fan_et_al_2022/validation/figure_8_overlay.png)

All 14 previously extracted experimental marker positions are represented. The existing numerical values remain unchanged.

[Original PNG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/fan_et_al_2022/figures/figure_8_source_preview.png) · [Overlay PNG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/fan_et_al_2022/validation/figure_8_overlay.png)

## 5\. Cumulative database progress

Total numerical representation rows

# 3,173

\+160 in this phase

---

**Online visual validation coverage**

**65.8%**

25 of 38 graphical panel or observable records have online source comparisons.

| Parameter | Phase 07 | Phase 08 |
|--------|--------|--------|
| Numerical representation rows | 3,013 | **3,173** |
| Distinct original PNG crops | 16 | **18** |
| Native PNG overlays | 16 | **19** |
| Graphical records with comparisons | 21 | **25** |
| Remaining graphical validation gaps | 15 | **13** |

## 6\. Repository verification

| Parameter | Status |
|--------|--------|
| Branch | `research/literature-benchmarks` |
| Latest commit | [`d4779d2`](https://github.com/csoneira/rpc-avalanche-physics/commit/d4779d2912f6b4011fb8a54f98955ca5c7da1cf7) |
| Files added or updated | 28 |
| PNG comparison hashes verified | 19/19 |
| New numerical rows verified remotely | 160/160 |
| Coordinate conversions verified | Yes |
| Changes outside `experimental_data/` | None |
| Simulator modifications | None |
| Model fitting | Not started |

**[Open the updated PNG comparison gallery](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/PNG_GALLERY.md)**

[Phase 08 scientific record](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/PHASE08.md) · [Reproduction script](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/mangiarotti_et_al_2006/scripts/reproduce_figure_1.py) · [Benchmark catalogue](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/catalogue.csv)

The remaining limitations are the reduced resolution of the uploaded previews, the absence of original experimental uncertainties for the Mangiarotti spectrum and the 13 outstanding graphical comparisons. All datasets remain provisional pending scientific acceptance.

## 7\. Next scientific priorities

| Priority | Publication or task | Objective |
|--------|--------|--------|
| 1 | Fonte (2000) | Extract the original experimental benchmarks underlying the Fonte saturation model |
| 2 | Lippmann doctoral thesis (2003) | Additional microscopic avalanche trajectories |
| 3 | Lopes, Fonte &amp; Mangiarotti | Fixed-gap charge spectra and gas-mixture dependence |
| 4 | Stocco et al. (2024) | Complete transport PNG comparisons |
| 5 | RCC simulation (2026) | Complete cross-gap charge validation images |
| 6 | Remaining experimental publications | Close source-image and table-evidence gaps |

The Mangiarotti dataset is among the most directly relevant experimental benchmarks recovered so far. It permits us to investigate not only whether a saturation model predicts the mean avalanche charge, but whether its stochastic formulation correctly predicts the **entire avalanche multiplication distribution**\.

| **lets continue** |
| :--- |

# Phase 09: Avalanche charge saturation across different gas-gap widths

This phase adds **90 numerical benchmark values** from Christian Lippmann's 2003 doctoral dissertation, *Detector Physics of Resistive Plate Chambers*.

Both digitized figures have been committed to GitHub together with their original-source PNGs and numerical validation overlays.

## 1. New datasets

| Gas-gap thickness | Total charge, Fig. 6.15 | Induced charge, Fig. 6.16 |
|---:|---:|---:|
| 0.1 mm | 13 | 13 |
| 0.2 mm | 15 | 15 |
| 0.3 mm | 17 | 17 |
| **Total** | **45** | **45** |

These datasets are particularly valuable because they allow us to test the dependence of avalanche saturation on gap thickness, rather than only on the applied electric field.

All 90 markers were extracted directly from PDF vector objects. The straight lines drawn by the author to illustrate the low-field exponential regime have been excluded.

### Figure 6.15: Mean total signal charge

![Lippmann total charge digitization](https://raw.githubusercontent.com/csoneira/rpc-avalanche-physics/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/validation/figure_6_15_overlay.png)

[Original PNG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/figures/figure_6_15_source_preview.png) · [Overlay PNG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/validation/figure_6_15_overlay.png) · [Numerical CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/digitized/figure_6_15.csv)

### Figure 6.16: Mean induced charge

![Lippmann induced charge digitization](https://raw.githubusercontent.com/csoneira/rpc-avalanche-physics/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/validation/figure_6_16_overlay.png)

[Original PNG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/figures/figure_6_16_source_preview.png) · [Overlay PNG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/validation/figure_6_16_overlay.png) · [Numerical CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/digitized/figure_6_16.csv)

## 2. Simulation conditions

The dissertation specifies the following detector and gas parameters in Chapter 4 and Table 4.1.

| Parameter | Value |
|---|---|
| Simulation | 1.5-D, including space charge |
| Gas composition | R134a/isobutane/SF₆ |
| Gas fractions | 85/5/10% |
| Gas-gap thicknesses | 0.1, 0.2, 0.3 mm |
| Resistive plate thickness | 2 mm |
| Relative permittivity | 8 |
| Primary ionization mean free path | 0.11 mm |
| Mean electrons per primary cluster | 2.6 |
| Timing RPC ionizing particles | 7 GeV pions |

The parameters above describe the chapter's detector configurations. The individual figure captions do not specify the exact event selection, statistical uncertainties, temperature or pressure, so these have not been silently inferred.

## 3. Scientific implications

At an applied electric field of approximately \(100\ \mathrm{kV/cm}\), the digitized values are:

| Gap | \(\langle Q_{\mathrm{tot}}\rangle\) (pC) | \(\langle Q_{\mathrm{ind}}\rangle\) (pC) | Ratio \(Q_{\mathrm{ind}}/Q_{\mathrm{tot}}\) |
|---:|---:|---:|---:|
| 0.1 mm | 0.00853 | 0.000129 | 1.51% |
| 0.2 mm | 0.890 | 0.0328 | 3.69% |
| 0.3 mm | 5.60 | 0.171 | 3.05% |

The ratios are derived from the two digitized mean-charge curves, not independently measured observables.

These results demonstrate why the reduced-order model should distinguish avalanche multiplication from signal formation. A useful saturation law must reproduce both the total charge and the induced signal, while accounting for the changing weighting field and primary-ionization statistics.

The thesis benchmarks are numerical, rather than experimental, and are related to the author's earlier journal simulations. They should not automatically be treated as statistically independent validation datasets.

## 4. Additional visual validation: Stocco et al. (2024)

I have also published the missing original-source comparison for Figure 3, containing the 13 previously digitized measurements of bulk electron drift velocity.

![Stocco drift velocity digitization overlay](https://raw.githubusercontent.com/csoneira/rpc-avalanche-physics/research/literature-benchmarks/experimental_data/stocco_et_al_2024/validation/figure_3_overlay.png)

The principal colour distinctions between the Zürich, Fan and Chiodini measurements have been retained. Orange circles identify the Zürich measurements extracted into our database.

[Original PNG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/stocco_et_al_2024/figures/figure_3_source_preview.png) · [Overlay PNG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/stocco_et_al_2024/validation/figure_3_overlay.png)

No existing numerical values have been modified.

## 5. Cumulative database progress

| Phase | Principal contribution | Numerical rows | Cumulative |
|---|---|---:|---:|
| 01 | Charge and Townsend coefficients | 261 | 261 |
| 02 | Avalanche trajectories | 251 | 512 |
| 03 | Charge spectra and tables | 1,676 | 2,188 |
| 04 | Avalanche propagation and transport | 103 | 2,291 |
| 05 | Experimental charge distributions | 525 | 2,816 |
| 06 | Numerical avalanche development | 197 | 3,013 |
| 07 | Visual validation and Polya parameters | 0 | 3,013 |
| 08 | Stochastic multiplication spectra | 160 | 3,173 |
| **09** | **Cross-gap charge saturation** | **90** | **3,263** |

### Visual-validation coverage

**70% complete (28 of 40 graphical records).**

| Parameter | Phase 08 | Phase 09 |
|---|---:|---:|
| Distinct original-source PNGs | 18 | **21** |
| Native overlay PNGs | 19 | **22** |
| Graphical records with comparisons | 25 | **28** |
| Outstanding graphical comparisons | 13 | **12** |

**[Open the updated side-by-side PNG gallery](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/PNG_GALLERY.md)**

## 6. Repository verification

| Parameter | Status |
|---|---|
| Branch | `research/literature-benchmarks` |
| Latest commit | [`fb22419`](https://github.com/csoneira/rpc-avalanche-physics/commit/fb22419b124f3280935c9b462980b1a3ab4ebc8b) |
| Files added or updated | 30 |
| Numerical rows verified remotely | 90/90 |
| Coordinate conversions verified | Yes |
| PNG comparison hashes verified | 22/22 |
| Changes outside `experimental_data/` | None |
| Simulator modifications | None |
| Model fitting | Not started |

[Phase 09 scientific record](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/PHASE09.md) · [Reproduction script](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/scripts/reproduce_phase09.py) · [Benchmark catalogue](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/catalogue.csv)

### Remaining limitations

I inspected Fonte's 2000 publication, particularly Figure 3, but deferred its numerical extraction because its monochrome raster contains overlapping experimental and simulated spectra that cannot yet be reliably separated.

The three newly uploaded source previews are reduced-resolution images. Stocco's preview also uses an approximate colour palette. Full-resolution source comparisons remain preferable for final scientific acceptance. All datasets remain provisional.

## 7. Next scientific priorities

| Priority | Source | Objective |
|---:|---|---|
| 1 | Lippmann thesis, Fig. 6.3 | Time-dependent induced charge for ten stochastic avalanches |
| 2 | Lippmann thesis, Fig. 6.7 | Influence of conductive versus resistive anodes |
| 3 | Lippmann thesis, Fig. 6.22 | Avalanche population evolution at four voltages |
| 4 | Lippmann thesis, Figs. 6.8–6.10 | Simulated and experimental charge distributions |
| 5 | Lopes, Fonte & Mangiarotti (2012) | Gas-mixture dependence of charge distributions |
| 6 | Remaining PNG comparisons | Complete online visual evidence |

The dissertation contains a substantial collection of numerical benchmarks that complement our experimental database. In particular, Figure 6.7 should help distinguish intrinsic avalanche space-charge suppression from the additional influence of charge accumulation on resistive electrodes.

| **please go on, lets go** |
| :--- |

# Phase 10: Voltage-dependent avalanche evolution

This phase focuses on the connection between avalanche multiplication, space-charge field enhancement and the influence of the resistive electrodes.

## 1. Lippmann doctoral thesis: Figure 6.22

I have extracted **103 numerical values from eight curves**, representing four simulated avalanche histories at different applied voltages.

| Observable | Numerical values |
|---|---:|
| Electron population versus time | 52 |
| Maximum axial electric field versus time | 51 |
| **Total** | **103** |

The extraction includes the maximum of each curve and its adjacent vector vertices, preserving the peaks even when the regular sampling interval would otherwise miss them.

### Original figure and validation

![Original Lippmann Figure 6.22](https://raw.githubusercontent.com/csoneira/rpc-avalanche-physics/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/figures/figure_6_22_source_preview.png)

![Lippmann Figure 6.22 digitization overlay](https://raw.githubusercontent.com/csoneira/rpc-avalanche-physics/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/validation/figure_6_22_overlay.png)

Both PNGs are committed to GitHub. Orange circles identify the extracted coordinates.

[Original PNG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/figures/figure_6_22_source_preview.png) · [Overlay PNG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/validation/figure_6_22_overlay.png)

### Recovered avalanche maxima

| Applied voltage (kV) | Maximum electron population | Maximum local axial field (kV/mm) |
|---:|---:|---:|
| 2.8 | \(2.38\times10^7\) | 24.0 |
| 3.0 | \(3.98\times10^7\) | 31.4 |
| 3.2 | \(6.05\times10^7\) | 39.4 |
| 3.4 | \(8.98\times10^7\) | 48.3 |

The maximum local field occurs before the maximum electron population in all four displayed trajectories.

This distinction is important for our reduced-order model: the maximum local field, the applied field and the effective field governing avalanche multiplication are physically different quantities.

### Important limitations

The original time axis is expressed in arbitrary units. The author gives an approximate correspondence of 100 time steps to 0.5 ns. I have preserved the original units instead of imposing an exact conversion.

Furthermore, the author explicitly states that the simulation excludes photonic effects and does not quantitatively reproduce the avalanche-to-streamer transition. Consequently, these data are classified as **numerical avalanche benchmarks, not streamer-validation data**.

[Electron population CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/digitized/figure_6_22a.csv) · [Maximum field CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/digitized/figure_6_22b.csv)

## 2. Influence of resistive electrodes: Figure 6.7

I have also recovered eight numerical mean-charge values comparing conducting and resistive anodes under otherwise equivalent simulation conditions.

The values are printed directly in the original figure, eliminating graphical digitization uncertainty.

![Original Lippmann electrode comparison](https://raw.githubusercontent.com/csoneira/rpc-avalanche-physics/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/figures/figure_6_7_means_source.png)

### Simulation conditions

| Parameter | Value |
|---|---|
| Detector | Single-gap timing RPC |
| Gas gap | 0.3 mm |
| Temperature | 296.15 K |
| Pressure | 970 mbar |
| Observable | Mean induced signal charge |
| Event selection | Includes inefficient events |

### Extracted values

| Voltage (kV) | Resistive anode (pC) | Conducting anode (pC) | Charge reduction |
|---:|---:|---:|---:|
| 2.3 | 0.024 | 0.028 | 14.29% |
| 2.5 | 0.058 | 0.068 | 14.71% |
| 2.8 | 0.134 | 0.180 | 25.56% |
| 3.0 | 0.212 | 0.279 | 24.01% |

The relative reduction is calculated as

\[
R_Q=1-
\frac{\langle Q_{\mathrm{resistive}}\rangle}
{\langle Q_{\mathrm{conducting}}\rangle}.
\]

The resistive anode reduces the mean induced charge by approximately **14–26%** under these simulated conditions.

### Relevance to our model

This benchmark helps distinguish two contributions to charge suppression:

- Intrinsic space-charge effects generated by the avalanche itself.
- Additional electric-field modifications associated with charge accumulation on the resistive electrode.

This distinction is particularly relevant when comparing a phenomenological saturation law with a self-consistent electrostatic or electroquasistatic simulation.

The full histogram traces remain undigitized. The eight published mean charges have been retained without attempting to infer the underlying distributions.

[Original source PNG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/figures/figure_6_7_means_source.png) · [Numerical CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/digitized/figure_6_7_means.csv)

## 3. Cumulative database progress

| Phase | Numerical rows added | Cumulative rows |
|---|---:|---:|
| 01 | 261 | 261 |
| 02 | 251 | 512 |
| 03 | 1,676 | 2,188 |
| 04 | 103 | 2,291 |
| 05 | 525 | 2,816 |
| 06 | 197 | 3,013 |
| 07 | 0 | 3,013 |
| 08 | 160 | 3,173 |
| 09 | 90 | 3,263 |
| **10** | **111** | **3,374** |

These are numerical representation rows, not necessarily statistically independent observations.

### Online visual evidence

| Parameter | Current status |
|---|---:|
| Distinct graphical source PNGs | 22 |
| Digitization overlay PNGs | 23 |
| Graphical records with online comparisons | 30/42 |
| Visual-validation coverage | **71.4%** |
| Remaining graphical comparisons | 12 |

**[Open the updated PNG comparison gallery](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/PNG_GALLERY.md)**

## 4. Repository verification

| Parameter | Status |
|---|---|
| Branch | `research/literature-benchmarks` |
| Latest commit | [`08ce94e`](https://github.com/csoneira/rpc-avalanche-physics/commit/08ce94efa071415df801c49b5d71b5895f60562c) |
| Files added or updated | 27 |
| Numerical rows verified remotely | 111/111 |
| PNG comparison hashes verified | 23/23 |
| Changes outside `experimental_data/` | None |
| Simulator modifications | None |
| Model fitting | Not started |

[Phase 10 scientific record](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/PHASE10.md) · [Extraction manifest](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/phase10_manifest.json) · [Reproduction script](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/scripts/reproduce_figure_6_22.py)

The new graphical PNGs are reduced-resolution, colour-preserving previews. Higher-resolution comparisons remain preferable for final scientific acceptance. The time-axis calibration irregularity and the clipping of electron populations near the logarithmic floor have also been explicitly documented.

## 5. Next scientific priorities

| Priority | Source | Objective |
|---:|---|---|
| 1 | Lippmann thesis, Fig. 6.3 | Comparison of ten stochastic avalanche charge histories |
| 2 | Lippmann thesis, Fig. 6.4 | Experimental and simulated avalanche growth rates |
| 3 | Lippmann thesis, Figs. 6.8–6.10 | Experimental versus simulated charge distributions |
| 4 | Lopes et al. (2012) | Gas-mixture dependence |
| 5 | RCC simulation, Fig. 17 | Complete original-source comparisons |
| 6 | Remaining publications | Close the 12 outstanding graphical validation gaps |

Figure 6.3 is particularly promising. By aligning individual stochastic avalanches at a common charge threshold, we can investigate whether their subsequent evolution approaches a common deterministic trajectory despite fluctuations during the initial multiplication stage. This is directly relevant to the mathematical foundations of our reduced-order saturation models.

| **lets keep going, please** |
| :--- |

# Phase 11: Stochastic avalanche growth and effective growth rates

The two new benchmarks from Lippmann's 2003 doctoral dissertation address a central question for our reduced-order model: **whether stochastic avalanches converge towards a common charge-growth trajectory after their initial fluctuations.**

## 1. Figure 6.3: Ten stochastic avalanche histories

The original figure contains ten simulated avalanches, all initiated by one electron at the same propagation step. The left panel shows their original evolution; the right panel shows the same histories after alignment at an induced-charge threshold of 20 fC.

I recovered 162 numerical crossing coordinates by interpolating the original PDF vector paths at prescribed charge thresholds.

| Panel | Observable | Extracted values |
|---|---|---:|
| 6.3(a) | Original charge-growth histories | 98 |
| 6.3(b) | Time-aligned charge-growth histories | 64 |
| **Total** | | **162** |

![Full-resolution Figure 6.3 comparison](sandbox:/mnt/data/phase11_work/6_3_overlay_full.png)

The orange markers indicate the recovered crossing coordinates. No extrapolation beyond the published curves has been performed.

### Quantitative comparison

| Charge threshold | Original crossing-time standard deviation | After alignment |
|---:|---:|---:|
| 4 fC | 43.60 ps | 1.03 ps |
| 10 fC | 43.30 ps | 0.89 ps |
| 20 fC | 43.17 ps | 0.87 ps |

The residual spreads after alignment are comparable to the graphical digitization sensitivity. They should therefore not be interpreted as precise physical timing resolutions.

Nevertheless, the near-coincidence of the aligned curves supports the author's observation that the initial stochastic fluctuations predominantly introduce a temporal displacement, while the subsequent charge-growth histories have similar shapes.

This provides a valuable benchmark for a reduced-order evolution law based on avalanche-specific negative feedback. The aligned trajectories are transformations of the original ten avalanches, not ten additional independent simulations.

## 2. Figure 6.4: Experimental and numerical avalanche growth rates

I have also recovered all 12 markers from the comparison between experimental measurements and the 1.5-D numerical simulation.

![Lippmann growth-rate comparison](sandbox:/mnt/data/phase11_work/6_4_overlay_full.png)

The six experimental measurements and six numerical predictions are stored in separate CSV files.

### Extracted numerical values

| Applied field (kV/cm) | Experimental (GHz) | Simulation (GHz) |
|---:|---:|---:|
| 80.00 | 6.117 | 4.344 |
| 83.33 | 6.713 | 6.644 |
| 86.66 | 7.475 | 7.822 |
| 90.00 | 8.140 | 9.443 |
| 93.33 | 8.722 | 10.704 |
| 96.67 | 9.401 | 11.535 |

The effective growth rate is determined through two charge thresholds:

\[
f_{\mathrm{eff}}=
\frac{\ln(Q_2/Q_1)}{t_2-t_1}.
\]

The numerical simulation uses

\[
Q_1=40\ \mathrm{fC},
\qquad
Q_2=80\ \mathrm{fC}.
\]

In the absence of space-charge effects, and assuming exponential multiplication,

\[
f_0=(\alpha-\eta)v_D.
\]

However, under space-charge saturation, the effective growth rate measured between finite thresholds need not equal this unsuppressed growth rate.

**This is an important additional experimental constraint on the reduced-order model:** we should reproduce not only the final avalanche charge, but also the rate at which the induced charge evolves between experimentally accessible thresholds.

The measurements are attributed in the dissertation to a presentation by Paulo Fonte at GSI in 2002. The original measurement source has not yet been independently recovered.

## 3. Published GitHub datasets

| Figure | Original PNG | Overlay PNG | Numerical CSV |
|---|---|---|---|
| 6.3(a) | [Original](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/figures/figure_6_3_source_preview.png) | [Overlay](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/validation/figure_6_3_overlay.png) | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/digitized/figure_6_3a.csv) |
| 6.3(b) | Shared with 6.3(a) | Shared with 6.3(a) | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/digitized/figure_6_3b.csv) |
| 6.4 | [Original](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/figures/figure_6_4_source_preview.png) | [Overlay](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/validation/figure_6_4_overlay.png) | [Experimental](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/digitized/figure_6_4_measurement.csv), [simulation](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/digitized/figure_6_4_simulation.csv) |

Full-resolution comparisons are also available directly here:

[Figure 6.3 full-resolution PNG](sandbox:/mnt/data/phase11_work/6_3_overlay_full.png) · [Figure 6.4 full-resolution PNG](sandbox:/mnt/data/phase11_work/6_4_overlay_full.png)

## 4. Cumulative database progress

| Phase | Principal contribution | Added rows | Cumulative |
|---|---|---:|---:|
| 01 | Charge and Townsend coefficients | 261 | 261 |
| 02 | Avalanche trajectories | 251 | 512 |
| 03 | Charge spectra and tables | 1,676 | 2,188 |
| 04 | Avalanche propagation and transport | 103 | 2,291 |
| 05 | Experimental charge distributions | 525 | 2,816 |
| 06 | Numerical avalanche development | 197 | 3,013 |
| 07 | Visual validation and Polya parameters | 0 | 3,013 |
| 08 | Stochastic multiplication spectra | 160 | 3,173 |
| 09 | Cross-gap charge saturation | 90 | 3,263 |
| 10 | Avalanche evolution and electrode effects | 111 | 3,374 |
| **11** | **Stochastic growth and growth rates** | **174** | **3,548** |

### Online visual evidence

**73.9% complete**, corresponding to 34 of 46 graphical records.

| Parameter | Phase 10 | Phase 11 |
|---|---:|---:|
| Distinct graphical source PNGs | 22 | **24** |
| Native overlay PNGs | 23 | **25** |
| Graphical records with comparisons | 30 | **34** |
| Outstanding graphical comparisons | 12 | 12 |

**[Open the complete PNG comparison gallery](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/PNG_GALLERY.md)**

## 5. Repository verification

| Parameter | Status |
|---|---|
| Branch | `research/literature-benchmarks` |
| Latest commit | [`4917e2d`](https://github.com/csoneira/rpc-avalanche-physics/commit/4917e2d9484d550cd098b831b155f5be7abd4127) |
| Files added or updated | 32 |
| New numerical rows verified remotely | 174/174 |
| Coordinate conversions verified | Yes |
| PNG comparison hashes verified | 25/25 |
| Changes outside `experimental_data/` | None |
| Simulator modifications | None |
| Model fitting | Not started |

[Phase 11 scientific record](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/PHASE11.md) · [Extraction manifest](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/phase11_manifest.json) · [Reproduction script](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/scripts/reproduce_phase11.py)

The new online PNGs remain reduced-resolution previews, while the full-resolution comparisons are provided above. The datasets remain provisional, and the 12 outstanding graphical comparisons from earlier phases have not yet been resolved.

## 6. Next scientific priorities

| Priority | Source | Objective |
|---:|---|---|
| 1 | Lippmann thesis, Figs. 6.8–6.10 | Experimental and simulated charge distributions |
| 2 | Lippmann thesis, Figs. 6.1–6.2 | Signal growth with and without space charge |
| 3 | Lopes et al. (2012) | Gas-mixture dependence |
| 4 | RCC simulation, Fig. 17 | Complete cross-gap charge comparisons |
| 5 | Remaining publications | Close outstanding visual-evidence gaps |

The database now provides complementary constraints on avalanche populations, induced currents, integrated charges, stochastic multiplication spectra, electrode effects and effective growth rates. This breadth will be particularly useful when determining whether a single reduced-order saturation law can reproduce several physical observables consistently.

| **lets keep digitizing from the list** |
| :--- |

# Phase 12: Cross-gap experimental and simulated charge spectra

This phase completes the extraction of Figures 6.8, 6.9 and 6.10 from Lippmann's 2003 doctoral dissertation.

The principal addition is a collection of total signal-charge spectra spanning three gas-gap thicknesses, together with a verified correspondence between the dissertation's experimental spectra and their original publication by Fonte and Peskov.

## 1. New digitized datasets

| Figure | Gap (mm) | Evidence | Graphical intervals |
|---|---:|---|---:|
| 6.8(a) | 0.3 | Numerical | 321 |
| 6.8(b) | 0.3 | Experimental, reproduced | 370 |
| 6.9(a) | 0.1 | Numerical | 218 |
| 6.9(b) | 0.1 | Experimental, reproduced | 202 |
| 6.10 | 0.2 | Numerical | 239 |
| | | **Total** | **1,350** |

Additionally, nine mean-charge values were transcribed directly from the published figure legends.

All graphical intervals were extracted from the original PDF vector objects rather than estimated manually from raster images.

## 2. Original figures and digitization comparisons

### Figure 6.8: 0.3 mm gas gap

![Figure 6.8 digitization comparison](sandbox:/mnt/data/phase12_work/6_8_overlay_full.png)

[Original PNG in GitHub](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/figures/figure_6_8_source_preview.png) · [Overlay PNG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/validation/figure_6_8_overlay.png)

### Figure 6.9: 0.1 mm gas gap

![Figure 6.9 digitization comparison](sandbox:/mnt/data/phase12_work/6_9_overlay_full.png)

[Original PNG in GitHub](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/figures/figure_6_9_source_preview.png) · [Overlay PNG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/validation/figure_6_9_overlay.png)

### Figure 6.10: 0.2 mm gas gap

![Figure 6.10 digitization comparison](sandbox:/mnt/data/phase12_work/6_10_overlay_full.png)

[Original PNG in GitHub](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/figures/figure_6_10_source_preview.png) · [Overlay PNG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/validation/figure_6_10_overlay.png)

All three original-source crops and their corresponding overlays are now published in GitHub. The red annotations indicate the midpoints of the extracted horizontal intervals.

## 3. Numerical validation using the published mean charges

An important internal consistency check is available for these figures: Lippmann prints the mean charge associated with each simulated spectrum.

I calculated the approximate mean of each digitized graphical distribution independently, excluding the ambiguous logarithmic floor.

| Gap (mm) | Voltage (kV) | Published mean (pC) | Digitized diagnostic mean (pC) | Relative difference |
|---:|---:|---:|---:|---:|
| 0.1 | 1.2 | 0.064 | 0.06416 | +0.25% |
| 0.1 | 1.4 | 0.249 | 0.24563 | −1.35% |
| 0.1 | 1.6 | 0.559 | 0.55238 | −1.18% |
| 0.2 | 1.7 | 0.096 | 0.09820 | +2.29% |
| 0.2 | 1.9 | 0.464 | 0.46667 | +0.57% |
| 0.2 | 2.1 | 1.142 | 1.14446 | +0.22% |
| 0.3 | 2.3 | 0.220 | 0.22677 | +3.08% |
| 0.3 | 2.5 | 0.880 | 0.88363 | +0.41% |
| 0.3 | 2.8 | 2.920 | 2.92950 | +0.33% |

**All nine reconstructed diagnostic means agree with the published means within 3.1%.**

This also supports the assignment of the individual simulated vector paths to their corresponding operating voltages. These assignments are explicitly recorded as inferred from the printed means, rather than directly encoded by unique line colours.

[Complete mean-charge CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/digitized/phase12_printed_means.csv)

## 4. Important discovery: Experimental dataset duplication

I independently recovered the original source cited by Lippmann as reference [96]:

**P. Fonte and V. Peskov, *High-Resolution TOF with RPCs*, preprint LIP/00-04, 2000.**

This publication is already included in our benchmark database.

By comparing the original PDF vector paths with those reproduced in the dissertation, I established the following exact correspondence:

| Gap | Lippmann PDF path | Fonte–Peskov PDF path | Classification |
|---:|---:|---:|---|
| 0.3 mm | 17 | 291 | Experimental spectrum |
| 0.3 mm | 18 | 292 | Experimental spectrum |
| 0.3 mm | 19 | 293 | Experimental spectrum |
| 0.3 mm | 20 | 294 | ADC pedestal |
| 0.1 mm | 50 | 158 | Experimental spectrum |
| 0.1 mm | 51 | 159 | Experimental spectrum |
| 0.1 mm | 52 | 160 | Experimental spectrum |
| 0.1 mm | 53 | 161 | ADC pedestal |

All eight corresponding vector paths have identical segment counts. After affine coordinate transformation, their discrepancies are below **0.003 PDF points**.

This establishes that the dissertation reproduces the original experimental datasets.

Consequently, these measurements must not be counted twice during model calibration or validation. The two ADC pedestal curves must also be distinguished from the physical avalanche charge distributions.

[Verified primary-source correspondence CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/validation/phase12_primary_crosswalk.csv)

## 5. Scientific findings relevant to our saturation model

Lippmann explicitly reports the following discrepancies between simulation and experiment:

| Gas gap | Simulated mean relative to measured mean |
|---:|---:|
| 0.1 mm | Approximately 4 times larger |
| 0.3 mm | Approximately 2 times larger |

Furthermore, the dissertation states that a **10% reduction in the Townsend coefficient produces approximately a 30% reduction in the mean simulated charge**.

These are the author's reported findings, not new estimates obtained by fitting our models.

They illustrate an important parameter-identifiability problem. For a reduced-order evolution law,

\[
\frac{\mathrm dN}{\mathrm dx}
=
\alpha_0(E)
f\left(\frac{N}{N_s};b\right)N,
\]

uncertainties in the unsuppressed Townsend coefficient \(\alpha_0\) can potentially be compensated by changes in \(N_s\) or \(b\).

Independent gas-transport measurements are therefore important for constraining the saturation parameters without introducing degeneracy between the transport and space-charge models.

## 6. Cumulative database progress

| Phase | Added representation rows | Cumulative |
|---|---:|---:|
| 01 | 261 | 261 |
| 02 | 251 | 512 |
| 03 | 1,676 | 2,188 |
| 04 | 103 | 2,291 |
| 05 | 525 | 2,816 |
| 06 | 197 | 3,013 |
| 07 | 0 | 3,013 |
| 08 | 160 | 3,173 |
| 09 | 90 | 3,263 |
| 10 | 111 | 3,374 |
| 11 | 174 | 3,548 |
| **12** | **1,359** | **4,907** |

The latest addition consists of 778 numerical graphical intervals, 572 secondary experimental or pedestal intervals, and nine printed numerical means. These are representation rows, not independent observations.

### Online visual-validation coverage

**76.5% complete**, corresponding to 39 of 51 graphical records.

| Parameter | Phase 11 | Phase 12 |
|---|---:|---:|
| Distinct original-source PNGs | 24 | **27** |
| Native overlay PNGs | 25 | **28** |
| Graphical records with comparisons | 34 | **39** |
| Outstanding graphical comparisons | 12 | 12 |

**[Open the updated side-by-side PNG gallery](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/PNG_GALLERY.md)**

## 7. Repository verification

| Parameter | Status |
|---|---|
| Branch | `research/literature-benchmarks` |
| Latest commit | [`4fffaec`](https://github.com/csoneira/rpc-avalanche-physics/commit/4fffaec82954d3f8c38be577ea9415d5af7c20b7) |
| Files added or updated | 39 |
| New graphical rows verified remotely | 1,350/1,350 |
| Printed mean values | 9/9 |
| Coordinate conversions verified | Yes |
| PNG comparison hashes verified | 28/28 |
| Changes outside `experimental_data/` | None |
| Simulator modifications | None |
| Model fitting | Not started |

[Phase 12 scientific record](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/PHASE12.md) · [Extraction manifest](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/phase12_manifest.json) · [Reproduction and verification script](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/scripts/reproduce_phase12.py)

### Remaining limitations

The logarithmic-floor intervals cannot reliably distinguish zero from one count. These are flagged, and no numerical count is imposed. The original histogram binning and experimental uncertainties are not independently recovered. Experimental voltage-to-path assignments remain provisional. The GitHub PNGs are reduced-resolution previews, whereas the comparisons displayed above have higher resolution.

## 8. Next scientific priorities

| Priority | Source | Objective |
|---:|---|---|
| 1 | Lippmann thesis, Figs. 6.1–6.2 | Signal evolution with and without space charge |
| 2 | Lippmann thesis, Figs. 6.13–6.14 | Induced and total charge spectra for 2 mm trigger RPCs |
| 3 | Lippmann thesis, Fig. 6.11 | Multigap charge distributions |
| 4 | Lopes et al. (2012) | Gas-mixture dependence |
| 5 | RCC simulation, Fig. 17 | Complete cross-gap validation PNGs |
| 6 | Remaining publications | Close the 12 outstanding graphical validation gaps |

The 2 mm trigger RPC spectra are particularly valuable because they will extend the database beyond the thin-gap timing RPC regime, allowing us to test the transferability of the saturation models across substantially different detector geometries.

| **also please i dont want in the index of the figures in github to be divided in "phases". this is a working classificaction, but doesnt make sense to keep it final. Keep going with the digitatization** |
| :--- |

## 1. GitHub figure index reorganized

The figure index and gallery are now organized by **publication and original figure number**, rather than by digitization phase.

The new structure groups all figures belonging to each publication, with direct links to:

- Numerical CSV datasets.
- Original published figures.
- Digitization overlays.
- Reconstructed plots, where available.
- Scientific validation notes.

Printed tables and directly transcribed parameters are listed separately from graphical digitizations.

I have also added a machine-readable figure inventory and an index-generation script so that subsequent extractions can follow this structure consistently. The phase classification remains exclusively in the internal worklog and extraction history.

**[Open the reorganized figure index](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/VISUAL_REVIEW.md)**

**[Open the reorganized visual gallery](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/PNG_GALLERY.md)**

All 51 existing graphical records and their 39 available source comparisons have been retained. No numerical data were modified during the reorganization.

## 2. New digitization: Space charge in timing and trigger RPCs

I have completed Figures 6.1 and 6.2 of Lippmann's doctoral dissertation. These provide controlled numerical comparisons with space charge enabled and disabled.

| Figure | Observable | Numerical rows |
|---|---|---:|
| 6.1(a) | Timing RPC average induced signal | 230 |
| 6.1(b) | Timing RPC threshold-crossing distribution | 245 |
| 6.2(a) | Trigger RPC average induced signal | 250 |
| 6.2(b) | Trigger RPC threshold-crossing distribution | 212 |
| 6.1–6.2 | Directly printed timing statistics | 4 |
| | **Total** | **941** |

### Figure 6.1: Timing RPC at 3 kV

![Timing RPC digitization comparison](sandbox:/mnt/data/phase13_work/6_1_overlay_full.png)

[Original PNG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/figures/figure_6_1_source_preview.png) · [Overlay PNG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/validation/figure_6_1_overlay.png) · [Signal CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/digitized/figure_6_1a.csv) · [Timing distribution CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/digitized/figure_6_1b.csv)

### Figure 6.2: Trigger RPC at 10 kV

![Trigger RPC digitization comparison](sandbox:/mnt/data/phase13_work/6_2_overlay_full.png)

[Original PNG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/figures/figure_6_2_source_preview.png) · [Overlay PNG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/validation/figure_6_2_overlay.png) · [Signal CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/digitized/figure_6_2a.csv) · [Timing distribution CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/digitized/figure_6_2b.csv)

The blue annotations identify the extracted vector vertices and histogram interval midpoints. Both original-source and overlay PNGs are available in GitHub.

## 3. Quantitative influence of space charge

### Threshold crossing of the average induced signal

From the digitized curves, I calculated the time at which the average induced charge reaches the typical detection threshold specified by the author.

| Parameter | Timing RPC | Trigger RPC |
|---|---:|---:|
| Applied voltage | 3 kV | 10 kV |
| Charge threshold | 20 fC | 100 fC |
| Without space charge | 0.6042 ns | 8.7207 ns |
| With space charge | 0.7042 ns | 9.2768 ns |
| Absolute delay | 100.0 ps | 556.1 ps |
| Relative delay | 16.55% | 6.38% |

These results demonstrate that space-charge effects are already significant during the early evolution of the induced signal, before the final avalanche charge is reached.

### Directly transcribed intrinsic timing statistics

| Detector | Space charge | Entries | Mean (ns) | RMS (ps) |
|---|---|---:|---:|---:|
| Timing RPC | Disabled | 4,004 | 0.5456 | 49.1 |
| Timing RPC | Enabled | 4,000 | 0.5674 | 52.2 |
| Trigger RPC | Disabled | 2,001 | 7.278 | 441.0 |
| Trigger RPC | Enabled | 2,000 | 7.466 | 446.9 |

The corresponding changes are:

| Observable | Timing RPC | Trigger RPC |
|---|---:|---:|
| Mean event-crossing delay | +21.8 ps | +188 ps |
| Relative increase in RMS | +6.31% | +1.34% |

An important distinction is that the crossing time of the ensemble-averaged signal is generally not equal to the ensemble average of individual crossing times:

\[
t_{\mathrm{cross}}\!\left[\langle Q(t)\rangle\right]
\neq
\left\langle t_{\mathrm{cross}}[Q(t)]\right\rangle.
\]

Both observables are now separately available for model validation.

## 4. Relevance to the reduced-order saturation models

These benchmarks extend the validation beyond final avalanche populations and charge distributions.

For the evolution equation

\[
\frac{\mathrm dN}{\mathrm dx}
=
\alpha_0(E)
f\left(\frac{N}{N_s};b\right)N,
\]

we can investigate whether the saturation function correctly reproduces:

- The onset of space-charge suppression.
- The temporal evolution of induced charge.
- The displacement of threshold-crossing times.
- The comparatively modest modification of intrinsic timing resolution.
- The transferability of the model between timing and trigger RPC configurations.

A model that reproduces the final charge but introduces saturation too late in the avalanche evolution could fail these timing benchmarks.

## 5. Updated database status

| Parameter | Previous | Current |
|---|---:|---:|
| Numerical representation rows | 4,907 | **5,848** |
| Distinct original-source PNGs | 27 | **29** |
| Digitization overlay PNGs | 28 | **30** |
| Graphical records | 51 | **55** |
| Records with online comparisons | 39 | **43** |
| Outstanding graphical comparisons | 12 | 12 |

**Online visual-validation coverage: 78.2%.**

The numerical row count includes correlated graphical samples and directly transcribed statistics; it does not represent the number of statistically independent observations.

## 6. Repository verification

| Verification | Result |
|---|---|
| Research branch | `research/literature-benchmarks` |
| Latest commit | [`f821ecf`](https://github.com/csoneira/rpc-avalanche-physics/commit/f821ecfb1acbe5fb8d6701afce59b9b3fc983e2e) |
| Files added or updated | 38 |
| New graphical rows verified remotely | 937/937 |
| Printed statistics rows | 4/4 |
| PNG comparison hashes verified | 30/30 |
| Broken figure-index links | 0 |
| Phase headings in figure index and gallery | 0 |
| Changes outside `experimental_data/` | None |

[Figure inventory](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/figure_index.json) · [Index-generation script](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/scripts/build_figure_index.py) · [Extraction and reproduction script](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/scripts/reproduce_figure_6_1_6_2.py)

**Remaining limitations:** The original timing histogram binning has not been independently recovered. A candidate uniform-bin reconstruction did not reproduce all printed entry counts, so the graphical intervals and printed statistics remain separate. The online PNGs are reduced-resolution colour-preserving previews. All datasets remain provisional pending scientific acceptance.

## 7. Remaining digitization priorities

| Priority | Source | Objective |
|---:|---|---|
| 1 | Lippmann thesis, Figs. 6.13–6.14 | Induced and total charge spectra for trigger RPCs |
| 2 | Lippmann thesis, Fig. 6.11 | Multigap charge distributions |
| 3 | Lippmann thesis, Fig. 6.5 | Charge spectrum without space-charge suppression |
| 4 | Lopes et al. (2012) | Gas-mixture dependence |
| 5 | RCC simulation, Fig. 17 | Complete cross-gap validation PNGs |
| 6 | Remaining publications | Close the 12 outstanding graphical validation gaps |

All subsequent figures will be incorporated into the publication-oriented index, maintaining the extraction phases solely as internal project history.

| **lets keep going** |
| :--- |

## 1. New digitization: Charge spectra of 2 mm trigger RPCs

I have completed Figures 6.13 and 6.14 from Lippmann's 2003 doctoral dissertation, extending the database to substantially wider gas gaps than those of timing RPCs.

| Figure | Observable | Graphical intervals |
|---|---|---:|
| 6.13 | Induced charge spectra | 120 |
| 6.14 | Total signal charge spectra | 279 |
| Both | Directly printed mean charges | 6 |
| | **Total representation rows** | **405** |

### Figure 6.13: Induced charge

![Induced charge digitization](sandbox:/mnt/data/phase14_work/6_13_overlay_full.png)

[Original PNG in GitHub](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/figures/figure_6_13_source_preview.png) · [Overlay PNG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/validation/figure_6_13_overlay.png) · [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/digitized/figure_6_13.csv)

### Figure 6.14: Total signal charge

![Total signal charge digitization](sandbox:/mnt/data/phase14_work/6_14_overlay_full.png)

[Original PNG in GitHub](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/figures/figure_6_14_source_preview.png) · [Overlay PNG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/validation/figure_6_14_overlay.png) · [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/digitized/figure_6_14.csv)

Both figures and their corresponding numerical data have been committed to GitHub and incorporated into the publication-oriented index.

## 2. Simulation conditions

| Parameter | Value |
|---|---|
| Detector | Single-gap trigger RPC |
| Gas gap | 2 mm |
| Simulation | 1.5-D model |
| Spatial discretization | 500 steps |
| Gas composition | R134a/isobutane/SF₆ |
| Gas fractions | 96.7/3/0.3% |
| Applied voltages | 9.50, 9.75, 10.00 kV |
| Nominal electric fields | 47.50, 48.75, 50.00 kV/cm |
| Induced-charge mean selection | \(Q>100\ \mathrm{fC}\) |
| Total-charge mean selection | Includes inefficient events |

### Published mean charges

| Applied field (kV/cm) | Voltage (kV) | Mean induced charge (pC) | Mean total signal charge (pC) |
|---:|---:|---:|---:|
| 47.50 | 9.50 | 0.46 | 5.24 |
| 48.75 | 9.75 | 1.17 | 16.30 |
| 50.00 | 10.00 | 2.25 | 33.60 |

These mean charges are directly transcribed from the publication, independently of the graphical digitization.

Importantly, their averaging selections differ. Their ratio must not be interpreted directly as the mean induced-to-total charge ratio of the same event ensemble.

## 3. Numerical consistency checks

I compared the directly printed means with the width-weighted means calculated from the visible digitized distributions.

| Observable | Voltage (kV) | Published (pC) | Graphical diagnostic (pC) | Relative difference |
|---|---:|---:|---:|---:|
| Induced | 9.50 | 0.46 | 0.1719 | −62.63% |
| Induced | 9.75 | 1.17 | 1.1751 | +0.43% |
| Induced | 10.00 | 2.25 | 2.2507 | +0.03% |
| Total | 9.50 | 5.24 | 5.2459 | +0.11% |
| Total | 9.75 | 16.30 | 16.3068 | +0.04% |
| Total | 10.00 | 33.60 | 33.5703 | −0.09% |

Five of the six diagnostic means agree with the printed values within 0.5%.

However, three important limitations were identified:

- **Figure 6.13:** The narrowest induced-charge distribution does not reproduce the printed mean at 9.5 kV. Its voltage assignment remains tentative.
- **Figure 6.14:** The ordinate indicates counts per 50 fC, whereas the graphical step spacing is approximately 0.5 pC. The original histogram normalization therefore remains unresolved.
- **Simulation stability:** The author explicitly reports that some unstable, predominantly high-charge events were discarded at 10 kV and above. This could systematically underestimate the reported mean charges.

These limitations are documented in the repository. No artificial normalization or correction has been applied.

## 4. Scientific relevance

The published charge dependence over the investigated field interval is substantial:

\[
\frac{\langle Q_{\mathrm{tot}}(50\ \mathrm{kV/cm})\rangle}
{\langle Q_{\mathrm{tot}}(47.5\ \mathrm{kV/cm})\rangle}
=
\frac{33.6}{5.24}
\approx 6.41.
\]

A 5.26% increase in nominal electric field corresponds to an approximately 6.4-fold increase in the reported mean total charge.

This provides a useful constraint on the field dependence of the reduced-order saturation models, particularly when comparing the 2 mm trigger RPC regime with the previously digitized 0.1–0.3 mm timing RPC configurations.

The comparison must nevertheless account for their different gas mixtures, primary-ionization statistics and signal-formation conditions.

## 5. Cumulative database status

| Parameter | Previous | Current |
|---|---:|---:|
| Numerical representation rows | 5,848 | **6,253** |
| Distinct original-source PNGs | 29 | **31** |
| Digitization overlay PNGs | 30 | **32** |
| Graphical records | 55 | **57** |
| Records with online comparisons | 43 | **45** |
| Outstanding graphical comparisons | 12 | 12 |

**Online visual-validation coverage: 78.9%.**

[Publication-oriented figure index](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/VISUAL_REVIEW.md) · [Complete PNG comparison gallery](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/PNG_GALLERY.md)

## 6. Repository verification

| Verification | Result |
|---|---|
| Latest commit | [`f6f9f46`](https://github.com/csoneira/rpc-avalanche-physics/commit/f6f9f46ddb0ec0723f12e50ddb60956a5c6b0a0d) |
| Files added or updated | 27 |
| New graphical rows verified remotely | 399/399 |
| Printed mean-charge rows | 6/6 |
| PNG comparison hashes verified | 32/32 |
| Broken figure-index links | 0 |
| Phase headings in public figure index | 0 |
| Changes outside `experimental_data/` | None |
| Other repository branches modified | None |

[Extraction manifest](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/phase14_manifest.json) · [Reproduction script](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/scripts/reproduce_figure_6_13_6_14.py)

## 7. Remaining digitization priorities

| Priority | Source | Objective |
|---:|---|---|
| 1 | Lippmann thesis, Fig. 6.11 | Quad-gap charge distributions |
| 2 | Lippmann thesis, Fig. 6.5 | Charge spectrum without space-charge suppression |
| 3 | Lippmann thesis, Fig. 6.12 | Spatial distributions of electrons, ions and electric field |
| 4 | Lopes et al. (2012) | Gas-mixture dependence |
| 5 | RCC simulation, Fig. 17 | Cross-gap validation PNGs |
| 6 | Remaining publications | Outstanding graphical comparisons |

Figure 6.12 is particularly promising because it contains time-resolved spatial distributions of the three charge-carrier populations and the electric field in a 2 mm gap. These would provide complementary benchmarks for both the phenomenological avalanche models and the self-consistent field solver.

All datasets remain provisional pending independent scientific review.

| **fore** |
| :--- |

## 1. Multigap charge spectra and unsuppressed avalanche multiplication

I have extracted two further figures from Lippmann's doctoral dissertation.

| Figure | Physical observable | Extracted graphical intervals |
|---|---|---:|
| 6.5 | Induced charge without space-charge suppression | 187 |
| 6.11 | Quad-gap induced charge distributions | 177 |
| | **Total** | **364** |

### Figure 6.11: Quad-gap timing RPCs

![Quad-gap charge digitization](sandbox:/mnt/data/phase15_work/6_11_overlay_full.png)

The three distributions correspond to applied voltages of 5.6, 6.0 and 6.4 kV. The voltage assignments are verified directly from the line styles in the original legend.

| Applied voltage (kV) | Graphical intervals | Approximate graphical mean (pC) |
|---:|---:|---:|
| 5.6 | 44 | 0.538 |
| 6.0 | 59 | 0.777 |
| 6.4 | 74 | 1.049 |

**Important scientific distinction:** the dissertation states that these distributions were constructed by fourfold self-convolution of the single-gap spectra from Figure 6.7. They are therefore derived numerical benchmarks, rather than independent multigap simulations or experimental observations.

This makes them useful for validating charge aggregation and weighting-field scaling, but they must not be counted as independent evidence when fitting the saturation parameters.

### Figure 6.5: Avalanche charge without space charge

![Unsuppressed avalanche spectrum digitization](sandbox:/mnt/data/phase15_work/6_5_overlay_full.png)

| Parameter | Value |
|---|---:|
| Applied voltage | 3 kV |
| Temperature | 296.15 K |
| Pressure | 970 mbar |
| Space charge | Disabled |
| Published mean induced charge | \(5.0\times10^7\) pC |
| Displayed charge range | \(0–10^9\) pC |
| Extracted graphical intervals | 187 |

The dissertation provides the following comparison between unsuppressed numerical predictions and typical experimental charges:

| Detector | Observable | Without space charge (pC) | Typical experimental value (pC) |
|---|---|---:|---:|
| Timing RPC | Induced charge | \(5\times10^7\) | 0.3 |
| Timing RPC | Total charge | \(5\times10^9\) | 5 |
| Trigger RPC | Induced charge | \(7.9\times10^3\) | 2 |
| Trigger RPC | Total charge | \(2.6\times10^5\) | 40 |

These are author-reported comparisons. They illustrate the enormous suppression of avalanche multiplication required to reproduce experimentally observed charges.

The graphical mean reconstructed from the visible distribution is \(3.22\times10^7\) pC, approximately 35.6% below the printed mean. The finite displayed charge range could contribute to this discrepancy, but the explanation has not been established. Both values are preserved separately.

## 2. Published GitHub datasets

| Figure | Original PNG | Validation overlay | Numerical data |
|---|---|---|---|
| 6.5 | [Original](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/figures/figure_6_5_source_preview.png) | [Overlay](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/validation/figure_6_5_overlay.png) | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/digitized/figure_6_5.csv) |
| 6.11 | [Original](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/figures/figure_6_11_source_preview.png) | [Overlay](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/validation/figure_6_11_overlay.png) | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/digitized/figure_6_11.csv) |

Both comparisons have been incorporated into the publication-oriented gallery.

## 3. Cumulative database status

| Parameter | Previous | Current |
|---|---:|---:|
| Numerical representation rows | 6,253 | **6,618** |
| Distinct original-source PNGs | 31 | **33** |
| Digitization overlay PNGs | 32 | **34** |
| Graphical records | 57 | **59** |
| Records with online comparisons | 45 | **47** |
| Outstanding graphical comparisons | 12 | 12 |

**Online visual-validation coverage: 79.7%.**

[Complete figure index](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/VISUAL_REVIEW.md) · [Side-by-side PNG gallery](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/PNG_GALLERY.md)

## 4. Repository verification

| Verification | Result |
|---|---|
| Latest commit | [`5c53005`](https://github.com/csoneira/rpc-avalanche-physics/commit/5c53005baf75fb8f37597553634d1259cf58906c) |
| Files added or updated | 26 |
| New graphical rows verified remotely | 364/364 |
| Printed mean values added | 1 |
| PNG comparison hashes verified | 34/34 |
| Broken figure-index links | 0 |
| Phase headings in public index | 0 |
| Changes outside `experimental_data/` | None |
| Other branches modified | None |

[Extraction manifest](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/phase15_manifest.json) · [Reproduction script](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/scripts/reproduce_figure_6_5_6_11.py)

The GitHub images are reduced-resolution previews. The full-resolution overlays are displayed above. Original histogram binning and statistical uncertainties have not been independently recovered, and all datasets remain provisional.

## 5. Remaining digitization priorities

| Priority | Source | Objective |
|---:|---|---|
| 1 | Lippmann thesis, Fig. 6.12 | Spatial distributions of electrons, ions and electric field at seven time snapshots |
| 2 | Lopes et al. (2012) | Gas-mixture dependence |
| 3 | Lippmann thesis, remaining microscopic results | Spatial development and saturation mechanisms |
| 4 | RCC simulation, Fig. 17 | Complete cross-gap validation PNGs |
| 5 | Remaining publications | Resolve the 12 outstanding graphical comparisons |

Figure 6.12 is the next major benchmark. It should be particularly valuable for connecting our avalanche-physics models with the electroquasistatic simulation, since it provides spatially resolved charge-carrier populations and the corresponding electric-field evolution.

| **go for it** |
| :--- |

## Spatially resolved avalanche evolution: Lippmann, Figure 6.12

I have recovered **5,398 PDF vector vertices from 29 plotted curves**, covering the seven spatial snapshots and the induced-current signal.

This is a particularly valuable benchmark because it connects the avalanche multiplication model with the self-consistent electric-field evolution.

### Original figure and numerical extraction

![Figure 6.12 full-resolution digitization overlay](sandbox:/mnt/data/phase16_work/figure_6_12_overlay.png)

The purple annotations identify selected vector vertices used for the compact graphical representation. The complete numerical extraction retains all available vector vertices.

| Simulation parameter | Value |
|---|---|
| Gas-gap thickness | 2 mm |
| Applied voltage | 10 kV |
| Nominal electric field | 50 kV/cm |
| Spatial discretization | 500 steps |
| Incident particle | 120 GeV muon |
| Initial primary clusters | 20 |
| Simulation model | 1.5-D |

The extracted quantities are the number of electrons, positive ions and negative ions per simulation step, the axial electric-field component and the induced current.

### Extracted electric-field evolution

| Time (ns) | Minimum field (kV/mm) | Maximum field (kV/mm) | Maximum electrons per step |
|---:|---:|---:|---:|
| 0.00 | 5.000 | 5.000 | 3 |
| 1.42 | 5.000 | 5.000 | 43 |
| 5.60 | 4.933 | 5.042 | \(1.11\times10^4\) |
| 7.34 | 4.387 | 5.559 | \(1.55\times10^5\) |
| 9.09 | 2.745 | 7.390 | \(2.07\times10^6\) |
| 10.48 | 2.516 | 7.577 | \(1.50\times10^6\) |
| 15.48 | 1.966 | 8.299 | 0 |

These are extrema of the displayed graphical profiles, not total avalanche populations or independently measured values.

The field remains strongly nonuniform even after all electrons have disappeared from the gas gap. This illustrates why an instantaneous population-dependent Townsend suppression function cannot, by itself, describe the complete post-avalanche electric-field evolution.

[Complete 5,398-vertex numerical CSV](sandbox:/mnt/data/phase16_work/figure_6_12_full.csv) · [Original figure](sandbox:/mnt/data/phase16_work/figure_6_12_source.png) · [Full-resolution validation overlay](sandbox:/mnt/data/phase16_work/figure_6_12_overlay.png)

## 2. Complete numerical archive published on GitHub

All **5,398 extracted vertices are now stored in GitHub**, not only the compact subset used for the validation overlay.

| Panel | Time (ns) | Complete vertices | Numerical CSV |
|---|---:|---:|---|
| 6.12(a) | 0.00 | 138 | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/digitized/figure_6_12a_full.csv) |
| 6.12(b) | 1.42 | 463 | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/digitized/figure_6_12b_full.csv) |
| 6.12(c) | 5.60 | 813 | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/digitized/figure_6_12c_full.csv) |
| 6.12(d) | 7.34 | 900 | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/digitized/figure_6_12d_full.csv) |
| 6.12(e) | 9.09 | 969 | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/digitized/figure_6_12e_full.csv) |
| 6.12(f) | 10.48 | 994 | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/digitized/figure_6_12f_full.csv) |
| 6.12(g) | 15.48 | 848 | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/digitized/figure_6_12g_full.csv) |
| 6.12(h) | Current signal | 273 | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/digitized/figure_6_12h_full.csv) |
| | **Total** | **5,398** | |

The publication-oriented index distinguishes the complete numerical archive from the 1,022-vertex overlay subset. The latter is not counted twice in the database statistics.

[Original PNG in GitHub](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/figures/figure_6_12_source_preview.png) · [Validation overlay PNG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/validation/figure_6_12_overlay.png) · [Reproduction script](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/scripts/reproduce_figure_6_12.py)

## 3. Scientific implications for our avalanche models

This dataset permits investigation of several physical mechanisms that cannot be distinguished using final charge spectra alone.

| Mechanism | Available benchmark |
|---|---|
| Initial stochastic multiplication | Discrete primary electron clusters |
| Avalanche propagation | Spatial electron distributions |
| Ion accumulation | Positive-ion distributions |
| Electron attachment | Negative-ion distributions |
| Space-charge suppression | Local electric-field minima |
| Field enhancement | Local electric-field maxima |
| Electrode and residual-charge effects | Late-time electric-field distribution |
| Signal formation | Induced-current evolution |

The residual field distortion is particularly relevant to the mathematical structure of our reduced-order models.

Consider the instantaneous saturation law

\[
\frac{\mathrm dN}{\mathrm dx}
=
\alpha_0(E)
f\left(\frac{N}{N_s};b\right)N.
\]

Such a formulation may successfully describe electron multiplication under selected conditions. However, the recovered spatial profiles indicate that a more comprehensive description of field evolution requires information beyond the instantaneous electron population.

A possible extension, to be investigated rather than assumed valid, would be

\[
\alpha_{\mathrm{eff}}
=
\alpha_0(E_0)
f\left(
\frac{N_e}{N_s},
\frac{N_+}{N_s},
\frac{N_-}{N_s},
\frac{Q_{\mathrm{electrode}}}{Q_s};
b
\right).
\]

This would introduce additional state variables describing the evolution of positive ions, negative ions and deposited electrode charge. Whether these additional variables are necessary for the intended reduced-order model remains a question for subsequent validation.

## 4. Updated database status

| Parameter | Previous | Current |
|---|---:|---:|
| Numerical representation rows | 6,618 | **12,016** |
| Distinct original-source PNGs | 33 | **34** |
| Digitization overlay PNGs | 34 | **35** |
| Graphical records | 59 | **67** |
| Records with online comparisons | 47 | **55** |
| Outstanding graphical comparisons | 12 | 12 |

**Online visual-validation coverage: 82.1%.**

[Complete figure index](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/VISUAL_REVIEW.md) · [Side-by-side PNG gallery](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/PNG_GALLERY.md)

## 5. Repository verification

| Verification | Result |
|---|---|
| Latest commit | [`11d443b`](https://github.com/csoneira/rpc-avalanche-physics/commit/11d443b489c2510d170d18506c2c1922152af062) |
| Files added or updated | 50 |
| Complete numerical vertices archived | 5,398/5,398 |
| Full CSV hashes verified | 8/8 |
| PNG comparison hashes verified | 35/35 |
| Broken figure-index links | 0 |
| Phase headings in public index | 0 |
| Changes outside `experimental_data/` | None |

### Remaining limitations

- The extracted vector vertices represent published graphical profiles, not the original 500-step simulation output.
- Panel 6.12(h) labels its horizontal axis `t [mm]`. This appears to be a typographical error, but the original unit has been preserved pending confirmation.
- The seven snapshots belong to a single simulated event and are statistically correlated.
- The GitHub PNGs are reduced-resolution previews. The full-resolution comparison is available in this conversation.
- All datasets remain provisional pending independent scientific review.

## 6. Next digitization priorities

| Priority | Source | Objective |
|---:|---|---|
| 1 | Lopes et al. (2012) | Gas-mixture dependence |
| 2 | Lippmann thesis, remaining microscopic results | Avalanche saturation mechanisms |
| 3 | RCC simulation, Fig. 17 | Cross-gap charge comparisons |
| 4 | Remaining publications | Complete the 12 outstanding graphical comparisons |

The database now exceeds **12,000 numerical representation rows**, with the complete spatial-profile archive providing a particularly useful connection between our avalanche-physics and electroquasistatic simulation projects.
