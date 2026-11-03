# Assemble RPC Simulator

<table style="border-collapse:collapse;border:0;width:auto;max-width:100%;margin:0 0 16px"><tbody><tr><td style="border:0;border-radius:8px;padding:10px 16px 2px;text-align:left;background:rgba(59,130,246,.15)"><p style="margin:0 0 8px"><strong>I want to assemble an RPC avalanche space charge simulator.</strong></p></td></tr></tbody></table>

Yes. Given the simulator you already have, I would build the avalanche-space-charge code as a **separate microscopic/event-level layer**, then couple its output back to the existing macroscopic MRPC model.

Your present solver describes the detector on the long time scale through

\[
\mathbf C\dot{\mathbf V}+\mathbf G\mathbf V
=
\mathbf I_{\rm av}(\mathbf V),
\]

where the avalanche contribution is an internal current source.  [file] It parameterizes that source using \(j_0=\Phi\langle q_{\rm av}\rangle\) and an empirical field-response function.  [file] What it does **not** presently simulate is the electron/ion cloud inside an individual avalanche.

That is exactly the new layer we should build.

## Recommended model

I recommend starting with a **1.5-D Lippmann-type avalanche simulator**, not immediately with a full 3-D microscopic Garfield++ calculation.

This is well motivated by the established RPC literature. Lippmann and Riegler developed 1-D, 1.5-D, and 2-D models specifically for RPC avalanche space charge, showing that dynamically recomputing the avalanche electric field reproduces avalanche saturation and realistic charge spectra. ([sciencedirect.com](https://www.sciencedirect.com/science/article/abs/pii/S0168900203026421), [web-docs.gsi.de](https://web-docs.gsi.de/~lippmann/files/paper/TNS-00029-2002.pdf)) Modern Garfield++ implementations can calculate RPC space charge in considerably greater detail, including axisymmetric grids and 3-D approaches, but the computational cost becomes substantial. ([sciencedirect.com](https://www.sciencedirect.com/science/article/pii/S0010465523002898), [garfieldpp.web.cern.ch](https://garfieldpp.web.cern.ch/doxygen/Garfield_Manual.pdf))

I would therefore construct this hierarchy:

\[
\boxed{
\text{single-electron 1-D}
\rightarrow
\text{1.5-D + diffusion + space charge}
\rightarrow
\text{primary clusters}
\rightarrow
\text{signals}
\rightarrow
\text{coupling to MRPC solver}
}
\]

Only after this is validated would I consider full 2-D or 3-D transport.

### 1. Background field

For one avalanche, the existing detector solver supplies a local gap voltage

\[
V_{\rm gap},
\]

giving the background field

\[
E_0=\frac{V_{\rm gap}}{d}.
\]

During the few-nanosecond avalanche, I would initially treat \(V_{\rm gap}\) as constant. The slow electrode charging model and the fast avalanche evolution are therefore separated in time.

This is an important conceptual distinction:

\[
\text{slow model}
\quad\longrightarrow\quad
E_0
\quad\longrightarrow\quad
\text{avalanche simulator}.
\]

The avalanche simulator then predicts \(q_{\rm av}(E_0)\), rather than assuming it.

---

## 2. Gas transport data

The avalanche model should not invent gas parameters. We need field-dependent tables for

\[
v_e(E),\qquad
\alpha(E),\qquad
\eta(E),\qquad
D_L(E),\qquad
D_T(E).
\]

Here:

- \(v_e\): electron drift velocity
- \(\alpha\): Townsend ionisation coefficient
- \(\eta\): attachment coefficient
- \(D_L,D_T\): longitudinal and transverse diffusion

Garfield++/Magboltz is the appropriate source. Garfield++ directly exposes electron velocity, Townsend coefficient, attachment coefficient, and diffusion as functions of electric field. ([garfieldpp.web.cern.ch](https://garfieldpp.web.cern.ch/doxygen/UserGuide.pdf))

This is especially important for RPC mixtures containing SF\(_6\), because attachment cannot reasonably be neglected.

I would store these as tabulated functions and interpolate them during the simulation.

---

## 3. Avalanche evolution

Consider initially one electron at

\[
z=z_0.
\]

Without space charge,

\[
\frac{dN_e}{dz}
=
(\alpha-\eta)N_e,
\]

giving

\[
N_e(z)
=
N_0
\exp\left[
\int_{z_0}^{z}
(\alpha-\eta)\,dz'
\right].
\]

This must be the **first validation test**.

But the real simulation will be stochastic.

For a sufficiently small displacement \(\Delta s\),

\[
P_{\rm ion}\simeq \alpha\Delta s,
\]

and

\[
P_{\rm att}\simeq \eta\Delta s.
\]

Ionisation produces

\[
e^- \rightarrow 2e^- + i^+,
\]

while attachment gives approximately

\[
e^- \rightarrow i^-.
\]

So we explicitly keep track of

\[
N_e,\qquad N_+,\qquad N_-.
\]

Initially I would use macro-electrons or weighted charge packets rather than individually tracking \(10^7\) electrons.

---

## 4. Space charge

This is the critical part.

The avalanche charge density is

\[
\boxed{
\rho(\mathbf r,t)
=
e\left[
n_+(\mathbf r,t)
-
n_e(\mathbf r,t)
-
n_-(\mathbf r,t)
\right].
}
\]

It generates a space-charge potential satisfying

\[
\nabla\cdot
\left(
\epsilon\nabla\phi_{\rm sc}
\right)
=
-\rho,
\]

and

\[
\mathbf E_{\rm sc}
=
-\nabla\phi_{\rm sc}.
\]

The electrons actually experience

\[
\boxed{
\mathbf E_{\rm tot}
=
\mathbf E_0+\mathbf E_{\rm sc}.
}
\]

Therefore the loop is

\[
E
\rightarrow
\alpha,\eta,v,D
\rightarrow
\text{avalanche growth}
\rightarrow
\rho
\rightarrow
E_{\rm sc}
\rightarrow
E.
\]

That nonlinear feedback is the physical origin of avalanche saturation.

The classic RPC simulations show precisely this effect: the space-charge field becomes comparable with the externally applied field and suppresses further multiplication, explaining why measured avalanche charges remain small. ([repository.cern](https://repository.cern/records/7e0p4-dy664), [web-docs.gsi.de](https://web-docs.gsi.de/~lippmann/files/paper/TNS-00029-2002.pdf))

---

# Why I suggest 1.5-D

A pure 1-D calculation has a serious problem: it implicitly represents the avalanche charge as infinite transverse sheets.

That gives the wrong space-charge field.

Instead, we represent each longitudinal charge slice as a finite transverse distribution.

For example,

\[
\rho(r,z)
\propto
\exp\left(-\frac{r^2}{2\sigma_T^2}\right),
\]

with

\[
\sigma_T^2(t+\Delta t)
=
\sigma_T^2(t)+2D_T\Delta t.
\]

The longitudinal distribution can similarly include \(D_L\).

An even simpler implementation, closely related to existing RPC models, is to represent each avalanche slice as a **charged disk** whose radius evolves according to transverse diffusion. Recent simplified RPC simulations still use this disk-based approach because it gives a large computational speed advantage while retaining the dominant space-charge physics. ([link.springer.com](https://link.springer.com/article/10.1140/epjc/s10052-026-15576-5))

So each slice could contain something like

\[
\left(
z_i,\,
N_{e,i},\,
N_{+,i},\,
N_{-,i},\,
\sigma_{T,i}
\right).
\]

This is what makes the model “1.5-D”: propagation is essentially longitudinal, but the transverse size matters when calculating the field.

---

## 5. Time stepping

I would make the fundamental integration variable **time**, even though some avalanche calculations use spatial steps.

At every step:

\[
z_e(t+\Delta t)
=
z_e(t)+v_e(E)\Delta t
\]

with the appropriate sign convention.

Then:

1. calculate \(\mathbf E_{\rm sc}\);
2. form \(\mathbf E_{\rm tot}\);
3. interpolate \(\alpha,\eta,v_e,D_L,D_T\);
4. drift electrons;
5. diffuse the charge cloud;
6. perform ionisation/attachment;
7. create positive and negative ions;
8. update charge distributions;
9. calculate induced signal;
10. repeat.

The time step must resolve both drift and multiplication. A useful numerical criterion will be something like

\[
v_e\Delta t \ll
\min
\left(
\Delta z,\,
1/\alpha,\,
1/\eta
\right).
\]

I would implement adaptive stepping eventually, but not in version 1.

---

# 6. Ion motion

During the electron avalanche itself, positive ions are approximately stationary compared with electrons.

So version 1 can use

\[
\mathbf v_i\approx0
\]

during the few-nanosecond multiplication process.

This is physically useful because the slowly moving ion trail is actually responsible for much of the space-charge structure behind the electron swarm.

Later we can add

\[
\mathbf v_+
=
\mu_+\mathbf E,
\qquad
\mathbf v_-
=
-\mu_-\mathbf E.
\]

That matters for the longer tail of the signal and post-avalanche evolution.

---

# 7. Primary ionisation

Do **not** start with cosmic/muon primary ionisation.

Start with one electron.

Once that works, introduce primary clusters:

\[
\{z_k,N_k\}.
\]

Eventually these should come from HEED or an equivalent primary-ionisation calculation. This is also how traditional detailed RPC simulation chains are organized: primary clusters are generated first and individual avalanches develop from them. ([sciencedirect.com](https://www.sciencedirect.com/science/article/abs/pii/S0168900203012701), [sciencedirect.com](https://www.sciencedirect.com/science/article/abs/pii/S0168900203003371))

Then one charged-particle event becomes a superposition of multiple avalanches that share the same space-charge field.

This distinction matters because once avalanches overlap,

\[
\mathbf E_{\rm sc}
\neq
\sum\text{independent saturated-avalanche responses}
\]

in any simple statistical sense. They interact through the field.

---

# 8. Signal calculation

Once electron transport is correct, we calculate the induced signal using Shockley-Ramo:

\[
i(t)
=
\sum_k
q_k\,
\mathbf v_k\cdot
\mathbf E_w.
\]

Here \(\mathbf E_w\) is the weighting field of the readout electrode.

This gives us:

\[
i(t),
\]

then

\[
Q_{\rm ind}(t)
=
\int_0^t i(t')\,dt'.
\]

For an MRPC this is extremely useful because we can then extract:

- induced charge;
- threshold-crossing time;
- signal rise time;
- time resolution;
- charge/time correlation;
- avalanche charge spectrum.

Those are precisely among the observables studied in the established RPC simulations. ([sciencedirect.com](https://www.sciencedirect.com/science/article/abs/pii/S0168900203026421), [sciencedirect.com](https://www.sciencedirect.com/science/article/abs/pii/S0168900203003371))

---

# 9. How it connects to your existing simulator

This is perhaps the most interesting part.

At present your long-time-scale model uses

\[
j_0
=
\Phi\langle q_{\rm av}\rangle
\]

and then applies its field-response law.  [file]

Instead, the new simulator can calculate

\[
P(q_{\rm av}\mid E)
\]

and therefore

\[
\langle q_{\rm av}\rangle(E).
\]

Then your macroscopic model becomes

\[
\boxed{
j(E)
=
\Phi\,
\langle q_{\rm av}(E)\rangle.
}
\]

That is much more physically satisfying.

The complete multiscale loop would eventually be

\[
\boxed{
V_{\rm gap}
\rightarrow
E_{\rm gap}
\rightarrow
\text{avalanche simulation}
\rightarrow
\langle q(E)\rangle
\rightarrow
j
\rightarrow
\text{glass charging}
\rightarrow
V_{\rm gap}.
}
\]

We should **not** run the microscopic avalanche simulation every time the macroscopic solver evaluates \(j(E)\). That would be prohibitively expensive.

Instead we calculate a response table:

\[
E
\longrightarrow
\begin{cases}
\langle q\rangle\\
\sigma_q\\
P(q)\\
\epsilon\\
t_{\rm threshold}\\
\ldots
\end{cases}
\]

over the relevant field range, interpolate it, and feed that surrogate into your existing 2-D detector solver.

That gives a clean separation between microscopic and macroscopic physics.

---

# Proposed code structure

I would assemble the first implementation approximately as:

```text
rpc_avalanche/
├── config.py
├── geometry.py
├── gas.py
├── transport.py
├── avalanche.py
├── spacecharge.py
├── diffusion.py
├── primary.py
├── signal.py
├── simulation.py
├── diagnostics.py
│
├── data/
│   └── magboltz/
│
├── validation/
│   ├── exponential_gain.py
│   ├── diffusion.py
│   ├── single_charge_field.py
│   ├── spacecharge_saturation.py
│   └── garfield_comparison.py
│
└── tests/
```

With a central state approximately

```python
AvalancheState(
    time,
    electrons,
    positive_ions,
    negative_ions,
    electric_field,
    induced_current,
)
```

and the principal call eventually looking roughly like

```python
result = simulate_avalanche(
    gap=0.25e-3,
    voltage=3000.0,
    gas=gas,
    initial_electrons=[...],
)
```

producing

```python
result.total_charge
result.induced_charge
result.current
result.time
result.electron_distribution
result.ion_distribution
result.space_charge_field
```

---

# Validation sequence

I would impose a strict sequence before trusting any RPC result.

**A. Transport without multiplication**

Verify

\[
z(t)=z_0+v_dt.
\]

**B. Diffusion**

Verify

\[
\sigma^2(t)=\sigma_0^2+2Dt.
\]

**C. Townsend multiplication, no space charge**

Verify

\[
\langle N(z)\rangle
=
N_0e^{(\alpha-\eta)z}.
\]

**D. Charge conservation**

At every ionisation,

\[
\Delta Q_{\rm total}=0.
\]

**E. Space-charge field**

Compare the numerical field of one charged disk/Gaussian with an analytic result.

**F. Saturation**

Show explicitly that

\[
N_e^{\rm SC}
<
N_e^{\rm no\,SC}
\]

once the avalanche becomes large.

**G. RPC literature benchmark**

Reproduce one of the standard Lippmann/Riegler configurations before using your own detector.

**H. Garfield++ cross-check**

Garfield++ now contains dedicated grid-space-charge functionality, including diffusion, Monte Carlo multiplication and several space-charge field calculation modes. ([garfieldpp.web.cern.ch](https://garfieldpp.web.cern.ch/doxygen/Garfield_Manual.pdf)) That makes it an excellent independent reference implementation.

---

## The first simulator I would actually build

I would keep version 0 deliberately constrained:

\[
\boxed{\text{one gas gap + one seed electron + axisymmetric/1.5-D space charge}}
\]

with:

- constant background field;
- Magboltz transport tables;
- field-dependent \(\alpha,\eta,v_d,D_T,D_L\);
- stochastic ionisation and attachment;
- stationary ions during avalanche growth;
- Gaussian or disk transverse charge representation;
- self-consistent space-charge field;
- planar Shockley-Ramo signal;
- no spacer;
- no resistive-electrode relaxation during the avalanche;
- no primary-particle simulation initially;
- no streamer physics initially.

That version is small enough that every piece of its physics can be audited.

Once it reproduces avalanche saturation properly, we can add the MRPC complications one at a time.

Most importantly, I would **not modify the existing macroscopic solver to do this directly**. Its present internal-source formulation is appropriate for the rate/charging problem.  [file] The avalanche code should become a second solver operating on a very different spatial and temporal scale, with a controlled interface between the two.

That architecture gives us a realistic route from the current model to a genuinely predictive RPC space-charge simulation.

<table style="border-collapse:collapse;border:0;width:auto;max-width:100%;margin:0 0 16px"><tbody><tr><td style="border:0;border-radius:8px;padding:10px 16px 2px;text-align:left;background:rgba(59,130,246,.15)"><p style="margin:0 0 8px"><strong>What I want is another approach. I want to keep track of the electron position and momentum, and I want to consider the gas a continous media. And there is a probability of ionising according to the energy of each electron individually per each step. So don&#39;t use alphaE, but depending on the energy of the electron, does this maje sense?</strong></p></td></tr></tbody></table>

Yes. This makes physical sense, and the model you are describing has a standard interpretation: a **microscopic Monte Carlo collision model**, coupled to a self-consistent electrostatic field. If space charge is included on a mesh, the overall method is essentially **PIC-MCC**, Particle-In-Cell plus Monte Carlo Collisions.

The important conceptual change is exactly what you propose:

\[
\boxed{\alpha(E)\ \text{is not an input}}
\]

Instead, each electron has its own instantaneous

\[
\mathbf x_j,\qquad \mathbf p_j,\qquad \varepsilon_j,
\]

and its ionisation probability is determined from the **electron-neutral ionisation cross section**

\[
\sigma_{\rm ion}(\varepsilon_j).
\]

Garfield++'s microscopic tracking uses essentially this philosophy: electrons are followed from collision to collision, with collision rates tabulated as functions of the individual electron energy; between collisions they follow a classical trajectory in the local electric field. ([garfieldpp.web.cern.ch](https://garfieldpp.web.cern.ch/doxygen/UserGuide.pdf))

### 1. What “continuous gas” should mean

I would not explicitly generate molecular positions. Instead, the neutral gas is represented by a continuous number density

\[
N=\frac{P}{k_B T},
\]

and composition fractions \(f_s\) for each gas species \(s\).

Thus the electron moves continuously through the gas, while interactions with molecules occur probabilistically according to cross sections.

For an electron of kinetic energy \(\varepsilon\),

\[
v(\varepsilon)=\sqrt{\frac{2\varepsilon}{m_e}},
\]

and for a particular process \(i\) on species \(s\),

\[
\boxed{
\nu_{s,i}(\varepsilon)
=
N f_s\,\sigma_{s,i}(\varepsilon)\,v(\varepsilon)
}
\]

is the collision rate.

This is the key equation for the model you have in mind.

LXCat explicitly provides the kinds of microscopic datasets required for this: elastic, excitation, ionisation, and attachment cross sections as functions of electron energy. ([master.lxcat.net](https://master.lxcat.net/data/set_type.php), [us.lxcat.net](https://us.lxcat.net/home/))

### 2. Electron dynamics between collisions

Each electron follows Newton's equation

\[
\frac{d\mathbf x}{dt}=\mathbf v,
\]

\[
\frac{d\mathbf p}{dt}
=
q_e
\left(
\mathbf E+\mathbf v\times\mathbf B
\right).
\]

For an RPC we can initially take \(B=0\):

\[
\frac{d\mathbf p}{dt}
=
-e\mathbf E.
\]

At RPC avalanche energies the non-relativistic relation is normally appropriate:

with

\[
\varepsilon=\frac{p^2}{2m_e}.
\]

So an electron accelerates in the local electric field until a collision changes its momentum and energy.

This naturally produces a distribution of electron energies rather than assigning every electron a drift velocity or an average energy.

### 3. Probability of a collision

Suppose all possible collision channels have rates

\[
\nu_1(\varepsilon),\nu_2(\varepsilon),\ldots
\]

Then

\[
\nu_{\rm tot}(\varepsilon)=\sum_i\nu_i(\varepsilon).
\]

If the energy is approximately constant during a sufficiently short timestep \(\Delta t\),

\[
\boxed{
P_{\rm coll}
=
1-\exp[-\nu_{\rm tot}(\varepsilon)\Delta t].
}
\]

If a collision occurs, its type is sampled according to

\[
\boxed{
P(i\mid{\rm collision})
=
\frac{\nu_i(\varepsilon)}
{\nu_{\rm tot}(\varepsilon)}.
}
\]

So ionisation is simply one possible collision channel.

For ionisation specifically,

\[
\nu_{\rm ion}
=
N\sigma_{\rm ion}(\varepsilon)v,
\]

and therefore

\[
P_{\rm ion}
\simeq
N\sigma_{\rm ion}(\varepsilon)v\Delta t
\]

for very small \(\Delta t\).

Equivalently, over a path length \(\Delta s=v\Delta t\),

\[
P_{\rm ion}
\simeq
N\sigma_{\rm ion}(\varepsilon)\Delta s.
\]

So yes, your intuition is correct: **the probability depends on the actual energy of that particular electron.**

### 4. But ionisation alone is not enough

This is the most important correction I would make to the proposed model.

We cannot just accelerate electrons and ask whether they ionise. The energy distribution itself is largely determined by all the collisions that **do not ionise**.

At minimum we need:

\[
\boxed{
\begin{array}{ll}
\text{elastic scattering} &
e^-+M\rightarrow e^-+M,\\[2mm]
\text{excitation} &
e^-+M\rightarrow e^-+M^*,\\[2mm]
\text{ionisation} &
e^-+M\rightarrow 2e^-+M^+,\\[2mm]
\text{attachment} &
e^-+M\rightarrow M^-.
\end{array}
}
\]

For RPC mixtures, attachment is particularly important when electronegative components such as SF\(_6\) are present.

LXCat describes a complete electron-neutral cross-section set as including elastic momentum-transfer, excitation, ionisation, and attachment processes, precisely because all are needed to predict the electron energy distribution. ([master.lxcat.net](https://master.lxcat.net/data/set_type.php))

### 5. Ionisation event

Suppose an electron has

\[
\varepsilon=35\ {\rm eV}
\]

and collides with a molecule whose ionisation threshold is, schematically,

\[
I=12\ {\rm eV}.
\]

After ionisation,

\[
\varepsilon_{\rm available}
=
35-12
=
23\ {\rm eV}.
\]

We now have **two electrons**.

The 23 eV must be distributed between the outgoing primary and the secondary:

\[
\varepsilon_1+\varepsilon_2
=
\varepsilon_{\rm available}
\]

apart from molecular recoil and additional internal excitations.

This is not something I would distribute 50/50 arbitrarily. Ideally we use a **differential ionisation cross section** or an experimentally/physically motivated secondary-energy distribution.

The directions also have to be sampled.

So an ionisation event transforms

\[
(\mathbf x,\mathbf p)
\]

into

\[
(\mathbf x,\mathbf p_1)
+
(\mathbf x,\mathbf p_2)
+
M^+.
\]

Then both electrons continue independently.

That is how the avalanche grows.

### 6. Elastic collisions are very important

For an elastic collision with a much heavier molecule, the electron loses comparatively little kinetic energy, but its direction can change substantially.

So we need an angular distribution

\[
\frac{d\sigma}{d\Omega}(\varepsilon,\theta)
\]

where available.

A simpler first implementation could assume isotropic scattering, but that should be considered an approximation, not the final physical model.

The same principle applies to excitation:

\[
\varepsilon'
=
\varepsilon-E_{\rm exc}
\]

with a new direction sampled after the collision.

This is what determines whether electrons repeatedly gain enough energy from the field to reach the ionisation threshold.

### 7. Therefore \(\alpha\) should emerge from your simulation

This is one of the strongest reasons for doing the model this way.

Run many electrons in a uniform field \(E\). Suppose the population grows approximately as

\[
N_e(z)
\sim
N_0e^{\alpha_{\rm eff}z}.
\]

Then you can measure

\[
\boxed{
\alpha_{\rm eff}
=
\frac{d\ln N_e}{dz}.
}
\]

So instead of

\[
E\rightarrow\alpha(E)\rightarrow\text{avalanche},
\]

your calculation is

\[
\boxed{
E
\rightarrow
\text{electron acceleration}
\rightarrow
f(\varepsilon)
\rightarrow
\sigma_i(\varepsilon)
\rightarrow
\text{collisions}
\rightarrow
\text{avalanche}
}
\]

and only afterwards

\[
\text{avalanche statistics}
\rightarrow
\alpha(E).
\]

This is much closer to first-principles electron transport.

It is also an excellent validation test: once our microscopic simulator works, its emergent \(\alpha(E)\), drift velocity and diffusion should be compared against Magboltz or measured swarm data.

### 8. There is an even better algorithm than fixed tiny timesteps

Your proposed "per each step" implementation is valid if \(\Delta t\) is sufficiently small.

But it can become extremely expensive because the collision mean free time may be much shorter than the avalanche timescale.

A better implementation is **event-driven collision sampling**.

For constant collision frequency,

\[
P(t_{\rm free}>t)=e^{-\nu t},
\]

so

\[
t_{\rm free}
=
-\frac{\ln U}{\nu},
\]

where

\[
U\sim\mathcal U(0,1).
\]

The electron is then propagated directly to its next collision.

There is one complication: while it accelerates,

\[
\varepsilon(t)
\]

changes, and therefore

\[
\nu(\varepsilon(t))
\]

also changes.

Garfield++ solves this using the **null-collision method**, which is specifically designed for microscopic tracking when the collision rate changes as the electron accelerates. ([garfieldpp.web.cern.ch](https://garfieldpp.web.cern.ch/doxygen/UserGuide.pdf))

That is probably the algorithm we should eventually adopt.

For a first implementation, however, sufficiently small adaptive timesteps are easier to debug.

---

# Then add space charge

Now the approach becomes particularly interesting for your project.

Every electron has a position

\[
\mathbf x_e.
\]

Every ionisation also creates a positive ion at approximately

\[
\mathbf x_i=\mathbf x_{\rm collision}.
\]

Therefore we know the microscopic particle distribution.

We deposit those charges onto a spatial grid:

\[
\rho(\mathbf x)
=
\rho_e+\rho_++\rho_-.
\]

Then solve

\[
\boxed{
\nabla\cdot
\left(
\epsilon\nabla\phi_{\rm sc}
\right)
=
-\rho.
}
\]

This gives

\[
\mathbf E_{\rm sc}
=
-\nabla\phi_{\rm sc}.
\]

Each electron then moves under

\[
\boxed{
\mathbf E_{\rm local}(\mathbf x_e)
=
\mathbf E_{\rm external}(\mathbf x_e)
+
\mathbf E_{\rm sc}(\mathbf x_e).
}
\]

Now we have the complete feedback:

\[
\mathbf x,\mathbf p
\]

\[
\downarrow
\]

\[
\varepsilon
\]

\[
\downarrow
\]

\[
\sigma_{\rm elastic},
\sigma_{\rm excitation},
\sigma_{\rm ion},
\sigma_{\rm attachment}
\]

\[
\downarrow
\]

new particles

\[
\downarrow
\]

\[
\rho(\mathbf x)
\]

\[
\downarrow
\]

\[
\mathbf E_{\rm sc}
\]

\[
\downarrow
\]

new trajectories and collision probabilities.

That is the simulator I think you actually have in mind.

---

## And there is a name for essentially this architecture

It is approximately

\[
\boxed{\textbf{PIC-MCC}}
\]

where:

**PIC, Particle-In-Cell**

handles

\[
\{\mathbf x_j,q_j\}
\rightarrow
\rho(\mathbf x)
\rightarrow
\phi
\rightarrow
\mathbf E
\rightarrow
\text{particle forces},
\]

while

**MCC, Monte Carlo Collisions**

handles

\[
\varepsilon_j
\rightarrow
\sigma_i(\varepsilon_j)
\rightarrow
\text{random collision}
\rightarrow
(\mathbf p_j,\varepsilon_j,\text{new particles}).
\]

The gas remains a continuous neutral background.

There are already Monte Carlo electron-transport codes following this general philosophy. For example, METHES tracks electron positions, velocities and populations using energy-dependent scattering cross sections and is designed to work with LXCat datasets. ([nl.lxcat.net](https://nl.lxcat.net/download/METHES/))

---

## For our RPC simulator, I would therefore change the architecture substantially

I would make the primitive simulated entity an electron:

```python
Electron:
    x: float
    y: float
    z: float

    px: float
    py: float
    pz: float

    t: float
```

Its energy is derived, not separately authoritative:

```python
energy = (
    px**2 + py**2 + pz**2
) / (2 * electron_mass)
```

Then the gas defines microscopic processes:

```text
Gas
 ├── elastic_cross_section(E)
 ├── excitation_channels(E)
 ├── ionization_cross_section(E)
 ├── attachment_cross_section(E)
 └── differential_scattering(...)
```

and one iteration conceptually becomes:

```text
for electron in electrons:

    1. interpolate E(x)

    2. propagate x,p under Lorentz force

    3. calculate kinetic energy

    4. calculate all collision rates
       ν_i = N σ_i(ε) v

    5. determine whether a collision occurs

    6. choose collision type

    7. modify momentum/energy

    8. if ionisation:
           create second electron
           create positive ion

       if attachment:
           delete electron
           create negative ion
```

Then periodically:

```text
particles
   ↓
deposit charge
   ↓
Poisson solve
   ↓
space-charge E field
   ↓
particles
```

I think this is a substantially more interesting model than using \(\alpha(E)\) for what you want to study.

The first target should therefore **not** be an RPC avalanche. It should be a single electron in a uniform gas and field. We should demonstrate from the microscopic collision model that it produces the correct electron energy distribution, drift velocity, diffusion, attachment rate and Townsend coefficient. Once those emerge correctly, adding avalanche branching and finally self-consistent space charge is technically well founded.

<table style="border-collapse:collapse;border:0;width:auto;max-width:100%;margin:0 0 16px"><tbody><tr><td style="border:0;border-radius:8px;padding:10px 16px 2px;text-align:left;background:rgba(59,130,246,.15)"><p style="margin:0 0 8px"><strong>Yes, exactly. Have RPCs been simulated with this method?</strong></p></td></tr></tbody></table>

Yes, but with an important qualification: **the exact approach you described has been used for RPC electron transport, but fully microscopic tracking of every avalanche electron together with self-consistent space charge is still computationally difficult. Modern RPC simulations therefore often become hybrid once the avalanche gets large.**

The microscopic part is already essentially implemented in Garfield++ as `AvalancheMicroscopic`. Garfield++ follows each electron **from collision to collision**, using collision rates for every process as functions of that electron's instantaneous energy. Between collisions, the electron follows its classical trajectory in the local electric field, and the next collision is sampled with the null-collision technique. This is almost precisely the formulation we discussed. ([garfieldpp.web.cern.ch](https://garfieldpp.web.cern.ch/doxygen/UserGuide.pdf))

### What has actually been done for RPCs

| Approach | Individual electron energy/collisions? | Dynamic space charge? | RPC application? |
|---|---:|---:|---:|
| Classical Lippmann-type models | No, uses \(\alpha,\eta,v_d,D\) | Yes | Yes |
| Garfield++ `AvalancheMicroscopic` | **Yes** | Normally no | **Yes** |
| `pAvalancheMC` RPC model | No, not fully microscopic | **Yes** | **Yes** |
| Microscopic → grid hybrid | Initially yes | **Yes after transition** | **Yes** |
| Fully microscopic + self-consistent SC | **Yes** | **Yes** | Emerging / computationally expensive |

The distinction between the second and third rows is particularly important.

### 1. Microscopic RPC simulations definitely exist

RPC and MRPC simulations using Garfield++ microscopic electron tracking have been performed. A 2024 CERN RPC conference contribution explicitly describes MRPC simulation in which microscopic tracking follows electrons **collision by collision** and notes that the large number of carriers necessitates a mixed method. ([indico.cern.ch](https://indico.cern.ch/event/1354736/contributions/contributions.pdf), [indico.global](https://indico.global/event/6191/timetable/?print=1&view=standard))

That microscopic algorithm is:

\[
\varepsilon_i
\rightarrow
\left\{
\nu_{\rm elastic}(\varepsilon_i),
\nu_{\rm excitation}(\varepsilon_i),
\nu_{\rm ion}(\varepsilon_i),
\nu_{\rm attach}(\varepsilon_i)
\right\}
\]

followed by sampling the next interaction.

So this part corresponds extremely closely to what you proposed.

Garfield++ obtains those microscopic collision data through `MediumMagboltz`; it does **not** have to explicitly place gas molecules in space. ([garfieldpp.web.cern.ch](https://garfieldpp.web.cern.ch/doxygen/UserGuide.pdf))

Thus your idea of

\[
\text{continuous neutral gas}
+
\text{discrete electrons}
+
\sigma_i(\varepsilon)
\]

is established gaseous-detector methodology.

### 2. The problem is space charge

The difficulty appears when the avalanche reaches

\[
10^5-10^7
\]

electrons.

If you retain every electron individually, then for every collision you have to perform microscopic transport while simultaneously updating a field generated by perhaps millions of electrons and ions.

This is why recent literature explicitly states that a completely microscopic treatment becomes impractical for RPC avalanches containing more than roughly \(10^6\) electrons. ([link.springer.com](https://link.springer.com/article/10.1140/epjc/s10052-026-15576-5))

This computational problem is precisely why most established RPC space-charge models are not fully microscopic.

### 3. The 2024 `pAvalancheMC` RPC work is close, but it is **not exactly our proposal**

There is a particularly relevant paper:

**T. Dey et al., “Parallelization of Garfield++ and neBEM to simulate space-charge effects in RPCs,” Computer Physics Communications 294 (2024) 108944.**

They simulate RPC avalanche growth with a dynamically updated space-charge field and compare induced-charge distributions with experiment. ([sciencedirect.com](https://www.sciencedirect.com/science/article/pii/S0010465523002898))

However, this point matters for us: their new `pAvalancheMC` class is explicitly described as being based on Garfield++ **Monte Carlo tracking**, not `AvalancheMicroscopic`. ([indico.cern.ch](https://indico.cern.ch/event/1273825/contributions/5444157/attachments/2669322/4626654/RD51_PGarfield_TD_SM.pdf))

So although the particles are represented individually and the dynamic space-charge field is calculated, it is not exactly

\[
\sigma_i(\varepsilon_{\rm individual})
\]

at every microscopic molecular collision in the sense we are proposing.

I would therefore **not** cite that paper as evidence that our exact algorithm has already been routinely implemented.

It is nevertheless highly relevant for the space-charge-field part of our simulator.

### 4. The direction the field is currently taking is almost exactly our idea

A recent Garfield++ development is particularly interesting. Work reported in 2025 introduced a space-charge implementation explicitly designed to be compatible with `AvalancheMicroscopic`, using axisymmetric charged rings and either grid-free or grid-based field calculations. ([repository.cern](https://repository.cern/records/fpfgq-hc985))

That is conceptually extremely close to:

\[
\boxed{
\texttt{AvalancheMicroscopic}
+
\text{self-consistent Poisson/space-charge solver}
}
\]

which is what we are proposing.

There is therefore active development precisely in this direction.

### 5. But the practical solution being adopted for RPCs is currently hybrid

An especially relevant 2026 MRPC simulation presented at the XVIII RPC conference used:

\[
\boxed{
\text{microscopic transport initially}
\rightarrow
\text{grid transport when avalanche becomes large}
}
\]

The authors simulate a four-stack, six-gap-per-stack MRPC. They use CRY and HEED for primary ionisation, then treat **early avalanches with microscopic electron transport**, after which the electrons are transferred to a grid-based calculation including diffusion and space charge. ([indico.global](https://indico.global/event/15349/contributions/162208/))

That is very revealing.

They did not abandon microscopic transport because it is physically inappropriate. They abandon it because after sufficient multiplication it becomes too expensive.

Garfield++ developers similarly recommend running `AvalancheMicroscopic` only during early multiplication and then importing the resulting electrons into `AvalancheGridSpaceCharge`. In the grid representation, the individual electron energies are no longer available because electrons are evolved as bundles or superparticles. ([ROOT Forum](https://root-forum.cern.ch/t/how-to-get-information-of-avalanche-electron-with-avalanchegridspacecharge-class/63051))

So current practice is approximately:

\[
1
\rightarrow
10
\rightarrow
10^2
\rightarrow
10^3
\quad
\underbrace{\text{microscopic}}_{\sigma(\varepsilon)}
\]

then

\[
10^3
\rightarrow
10^4
\rightarrow
10^5
\rightarrow
10^6
\quad
\underbrace{\text{grid / swarm model}}_{\alpha(E),\,D(E),\,v(E)}
\]

with space charge dominating the latter stage.

---

## What this means for our simulator

I think there is a genuinely interesting niche here.

We could deliberately attempt to go **further microscopically** than the normal RPC implementations:

\[
\boxed{
\mathbf x_i,\mathbf p_i,\varepsilon_i
\quad\text{for every electron}
}
\]

with

\[
\nu_k(\varepsilon_i)
=
N\sigma_k(\varepsilon_i)v_i
\]

and explicitly generate

\[
e^-+M
\rightarrow
e^-+e^-+M^+
\]

while maintaining the positive-ion population.

Then periodically:

\[
\{\mathbf x_e,\mathbf x_i\}
\rightarrow
\rho(\mathbf r)
\rightarrow
\nabla^2\phi_{\rm sc}
=
-\rho/\epsilon
\rightarrow
\mathbf E_{\rm sc}
\]

and every electron subsequently experiences

\[
\mathbf E_{\rm total}
=
\mathbf E_{\rm applied}
+
\mathbf E_{\rm sc}.
\]

That would be much closer to a true **PIC-MCC RPC avalanche simulation** than the traditional RPC models.

The decisive numerical question is how far we can carry explicit electrons. If an avalanche reaches

\[
N_e\sim10^7,
\]

a literal one-object-per-electron Python implementation would be hopelessly inefficient. But with a compiled/vectorized kernel, GPU execution, adaptive field updates and eventually particle weighting, it becomes a much more interesting computational problem. Recent work has even accelerated Garfield++'s `AvalancheMicroscopic` with CUDA, reflecting precisely how severe this computational bottleneck is. ([DOI](https://doi.org/10.1088/1748-0221/20/12/p12019))

So the answer is **yes, the constituent ideas have absolutely been applied to RPCs; however, a fully microscopic, individual-energy, collision-level avalanche with self-consistent space charge maintained all the way through a saturated RPC avalanche is not the conventional method. It remains sufficiently difficult that current RPC work usually switches to a grid/swarm representation.**

That means our proposed simulator would not merely reproduce the old Lippmann model. It could occupy a genuinely different level of microscopic description.

<table style="border-collapse:collapse;border:0;width:auto;max-width:100%;margin:0 0 16px"><tbody><tr><td style="border:0;border-radius:8px;padding:10px 16px 2px;text-align:left;background:rgba(59,130,246,.15)"><p style="margin:0 0 8px"><strong>But has this been calculated once, at least, so that we are sure that the continous approximations used are at least correct?</strong></p></td></tr></tbody></table>

Yes, but only **partially in the exact sense you mean**. There is a direct RPC comparison showing that the macroscopic \(\alpha,\eta,v_d\) description reproduces microscopic collision-by-collision avalanche growth reasonably well in its domain of validity. What I have **not** found is a definitive published benchmark in which a complete saturated RPC avalanche is followed collision-by-collision with self-consistent space charge all the way to \(10^6\!-\!10^7\) electrons and then compared directly with the continuous model.

The clearest RPC-specific test I found is Frederic Van Assche's 2016 RPC simulation work. For a **200 μm RPC gap**, he compared three approaches over approximately \(15\) to \(60~\mathrm{kV/cm}\): Garfield++ microscopic transport using electron-molecule cross sections, Garfield++ `AvalancheMC` using macroscopic \(v_d,\alpha,\eta\), and a custom statistical/hybrid model based on \(\alpha dz\) and \(\eta dz\). The microscopic method is explicitly described as using collision cross sections, whereas the other methods use the statistical transport parameters. ([libstore.ugent.be](https://libstore.ugent.be/fulltxt/RUG01/002/272/581/RUG01-002272581_2016_0001_AC.pdf))

The result is particularly relevant to us: the hybrid \(\alpha,\eta\) model was reported to remain **compatible with the microscopic transport calculation in avalanche size**. ([libstore.ugent.be](https://libstore.ugent.be/fulltxt/RUG01/002/272/581/RUG01-002272581_2016_0001_AC.pdf))

So there is a direct test of essentially

\[
\boxed{
\sigma_i(\varepsilon)\ \text{electron-by-electron}
}
\]

against

\[
\boxed{
\alpha(E),\eta(E)\ \text{continuous/swarm description}
}
\]

in an RPC geometry.

However, the comparison was **not perfect**. At about \(55~\mathrm{kV/cm}\), their standard Garfield++ `AvalancheMC` calculation produced avalanches almost an order of magnitude larger than the microscopic calculation, and the author attributed this to a more accurate treatment of attachment in the microscopic simulation. ([libstore.ugent.be](https://libstore.ugent.be/fulltxt/RUG01/002/272/581/RUG01-002272581_2016_0001_AC.pdf)) That is actually useful for our purposes: it demonstrates that the continuum approximation is not something we should regard as automatically exact.

There is also a deeper reason why the macroscopic coefficients usually work. Magboltz does not obtain \(\alpha(E)\), \(\eta(E)\), \(v_d(E)\), etc. from an arbitrary parameterization. It calculates them by transporting electrons microscopically through the gas using the electron-molecule scattering cross sections. The RPC study explicitly describes Magboltz doing exactly this. ([libstore.ugent.be](https://libstore.ugent.be/fulltxt/RUG01/002/272/581/RUG01-002272581_2016_0001_AC.pdf)) Schematically,

\[
\sigma_i(\varepsilon)
\quad\longrightarrow\quad
f(\varepsilon;E/N)
\quad\longrightarrow\quad
\alpha(E),\eta(E),v_d(E),D(E).
\]

Thus the continuous model is really a **coarse-graining of microscopic transport**.

The crucial approximation is not primarily the cross sections. It is the assumption that the electron population at a point can be represented by the equilibrium swarm corresponding to the **local field**:

\[
f(\varepsilon,\mathbf x,t)
\approx
f_{\mathrm{swarm}}
\left(\varepsilon;E(\mathbf x,t)/N\right).
\]

Then one writes

\[
v_d=v_d(E),\qquad
\alpha=\alpha(E),\qquad
\eta=\eta(E),\qquad
D=D(E).
\]

This is essentially a **local-field/local-equilibrium approximation**.

That approximation should work when the field changes slowly compared with the characteristic electron energy-relaxation length and time. The 2016 RPC comparison explicitly notes that the macroscopic methods are most appropriate when detector dimensions are much larger than the electron mean free path and detailed excitation/ionisation information is not required. ([libstore.ugent.be](https://libstore.ugent.be/fulltxt/RUG01/002/272/581/RUG01-002272581_2016_0001_AC.pdf))

### Where the evidence becomes weaker: strong space charge

The classic Lippmann-Riegler calculation does include strong space charge, but it uses the continuous/swarm quantities. It dynamically recalculates the field and then evaluates \(v_d(E),\alpha(E),\eta(E)\). This model reproduces RPC charge spectra and mean avalanche charges rather successfully. ([repository.cern](https://repository.cern/records/7e0p4-dy664))

So experimentally we know that

\[
\text{continuous transport}
+
\text{self-consistent space charge}
\]

can reproduce RPC behaviour quite well.

There are also modern particle-based RPC calculations with dynamic space charge. Dey et al. found avalanche saturation and space-charge effects of similar magnitude to the earlier Lippmann-type calculations, and compared induced-charge distributions with experiment. ([sciencedirect.com](https://www.sciencedirect.com/science/article/pii/S0010465523002898))

But this is the key qualification: their `pAvalancheMC` is based on Garfield++'s **macroscopic Monte Carlo transport**, not the fully microscopic `AvalancheMicroscopic` collision-by-collision calculation. So it does not provide the exact microscopic benchmark you are asking about.

And recent CERN documentation still describes the established RPC space-charge implementation as grid-based, while extension of the space-charge machinery to the microscopic transport engine is a more recent development. ([cds.cern.ch](https://cds.cern.ch/record/2962322/files/DT_Annual_Report_2025_version_final.pdf))

### Therefore, I would summarize the state of evidence as follows

There are really three separate validations:

\[
\boxed{\text{Microscopic collisions}
\rightarrow
\alpha,\eta,v_d,D}
\]

This is very well established through Magboltz, swarm measurements, microscopic Garfield++ calculations, etc.

Then:

\[
\boxed{
\text{microscopic avalanche}
\leftrightarrow
\text{\(\alpha,\eta\)-based avalanche}
}
\]

This **has been tested directly in RPC-like gaps**, including the 200 μm comparison above. Agreement is generally good, but discrepancies appear in some regimes. ([libstore.ugent.be](https://libstore.ugent.be/fulltxt/RUG01/002/272/581/RUG01-002272581_2016_0001_AC.pdf))

Finally:

\[
\boxed{
\text{fully microscopic avalanche + self-consistent SC}
\leftrightarrow
\text{continuous avalanche + self-consistent SC}
}
\]

For a **large saturated RPC avalanche**, this is the comparison for which I cannot find a convincing published gold-standard calculation.

And that last comparison is scientifically interesting.

Because once the avalanche space-charge field becomes comparable to the applied field,

\[
E_{\rm sc}\sim E_0,
\]

the field can change significantly over very short distances and times. The assumption

\[
f(\varepsilon,\mathbf x,t)
\rightarrow
f_{\rm equilibrium}(\varepsilon;E(\mathbf x,t))
\]

may cease to be perfect. An electron remembers the field it experienced over its preceding collisions. If the local field suddenly drops because of the ion cloud, its energy distribution does **not instantaneously become the equilibrium distribution corresponding to the new field**.

Your model would retain that memory naturally because every electron has

\[
\mathbf x_i(t),\qquad\mathbf p_i(t),\qquad\varepsilon_i(t).
\]

That gives us a particularly good research question:

\[
\boxed{
\text{How accurate is the local-field approximation during RPC avalanche saturation?}
}
\]

I think this should actually become one of the primary objectives of the simulator. We could first reproduce the known microscopic-vs-\(\alpha,\eta\) comparison **without space charge**, where we already have a benchmark. Then switch on self-consistent space charge in both descriptions and determine exactly when they diverge.

That would tell us quantitatively whether the standard RPC space-charge approximation is merely convenient or whether it remains genuinely accurate during the strongly nonlinear saturation phase.

<table style="border-collapse:collapse;border:0;width:auto;max-width:100%;margin:0 0 16px"><tbody><tr><td style="border:0;border-radius:8px;padding:10px 16px 2px;text-align:left;background:rgba(59,130,246,.15)"><p style="margin:0 0 8px"><strong>&quot;may cease to be perfect. An electron remembers the field it experienced over its preceding collisions. If the local field suddenly drops because of the ion cloud, its energy distribution does not instantaneously become the equilibrium distribution corresponding to the new field.&quot;</strong></p>&#10;<p style="margin:0 0 8px"><strong>This I want to save it very clearly. Let&#39;s dig into this a bit, which might be the most fundamental test that the simulations are overall incomplete</strong></p></td></tr></tbody></table>

Yes. This is potentially one of the most fundamental questions to test, but I would formulate it carefully. It is not yet justified to say that existing RPC simulations are globally “wrong”; rather, there is a **specific kinetic closure assumption whose validity during the strongest part of RPC avalanche evolution has not been demonstrated convincingly**.

A concise statement worth preserving is:

> **Kinetic-memory hypothesis for RPC avalanche simulations**
>
> Standard hydrodynamic RPC avalanche simulations assume that the electron swarm is always in the stationary state corresponding to the local, instantaneous electric field. In practice, when space charge changes the field, the simulation immediately replaces the transport and reaction coefficients by \(v_d(E)\), \(D(E)\), \(\alpha(E)\), and \(\eta(E)\) evaluated at the new field.
>
> A real electron does not behave this way. Its probability of ionisation, attachment, or excitation depends on its instantaneous kinetic energy, and that energy results from its complete recent history of acceleration and collisions. Therefore, after a rapid spatial or temporal change of electric field, the electron-energy distribution requires a finite relaxation time and relaxation distance before becoming the stationary distribution associated with the new field.
>
> If the electric field generated by an RPC avalanche varies on spatial or temporal scales comparable to these electron-energy relaxation scales, then the usual local-field closure
> \[
> \alpha=\alpha(E),\qquad \eta=\eta(E),\qquad v_d=v_d(E),\qquad D=D(E)
> \]
> is not strictly valid. The same instantaneous local electric field can then correspond to different electron-energy distributions and different ionisation or attachment rates depending on the electrons' previous histories.
>
> A fundamental test of present RPC avalanche simulations is therefore to determine whether electron kinetic relaxation is fast enough compared with the spatial and temporal evolution of the avalanche space-charge field. If it is not, a microscopic collision-by-collision treatment may predict avalanche growth and saturation differently from conventional local-field space-charge simulations.

That is the hypothesis I would keep as the central motivation.

## 1. What the conventional RPC calculation actually assumes

Consider the classic Lippmann-Riegler space-charge model.

They calculate the space-charge field dynamically. Then at every position and every time step they calculate the current local field and use it to obtain

\[
\alpha(E),\qquad
\eta(E),\qquad
v_d(E)
\]

from Magboltz/IMONTE tables. This is stated explicitly in their simulation description. ([web-docs.gsi.de](https://web-docs.gsi.de/~lippmann/files/paper/TNS-00029-2002.pdf))

In abstract form, the calculation does this:

\[
E(\mathbf r,t)
\]

\[
\Downarrow
\]

\[
f_{\rm ss}(\varepsilon;E/N)
\]

\[
\Downarrow
\]

\[
\alpha(E),\eta(E),v_d(E),D(E).
\]

The middle line is implicit.

The coefficients tabulated by Magboltz correspond to an electron swarm that has evolved under the given conditions sufficiently to acquire the appropriate swarm distribution.

The hydrodynamic RPC simulation effectively assumes

\[
\boxed{
f(\mathbf r,\mathbf v,t)
\approx
f_{\rm ss}
\left(\mathbf v;\frac{E(\mathbf r,t)}{N}\right)
}
\]

at every point and every instant.

That is the **local-field approximation**, or more precisely a local, quasi-stationary swarm closure.

And that equation contains the questionable assumption.

---

# 2. What a real electron actually knows

An individual electron does not know what \(\alpha(E)\) is.

At time \(t\), it has

\[
\mathbf x_i(t),\qquad
\mathbf p_i(t),
\]

and therefore an energy

\[
\varepsilon_i(t)=\frac{p_i^2}{2m_e}.
\]

Its ionisation probability is determined by

\[
\nu_{\rm ion}
=
N\sigma_{\rm ion}(\varepsilon_i)v_i.
\]

But \(\varepsilon_i(t)\) depends on what happened beforehand:

\[
\varepsilon_i(t)
=
\mathcal F
\left[
E(t'<t),
\text{collisions at }t'<t
\right].
\]

Therefore the real microscopic relation is closer to

\[
\boxed{
\nu_{\rm ion}(t)
=
\nu_{\rm ion}
\left[
E(t),E(t-\Delta t),\ldots,
\text{collision history}
\right].
}
\]

It is not fundamentally

\[
\nu_{\rm ion}=\nu_{\rm ion}[E(t)].
\]

The latter only emerges after sufficient relaxation.

This is what I mean by **kinetic memory**.

---

# 3. Remarkably, Riegler, Lippmann and Veenhof explicitly identified part of this problem in 2003

This is important.

In *Detector physics and simulation of resistive plate chambers*, they explicitly wrote that at high fields:

> “The assumption that the ionisation probability is independent of the history of previous collisions will not hold…”

They give a very RPC-relevant example at

\[
E=100\ {\rm kV/cm}.
\]

For

\[
\alpha=123/{\rm mm},
\]

the average distance between ionising collisions is

\[
\frac{1}{\alpha}=8.13~\mu{\rm m}.
\]

If roughly \(25\) eV is required for ionisation, an electron starting with insufficient energy must travel approximately

\[
x_0=\frac{25\ {\rm eV}}{100\ {\rm kV/cm}}
=2.5~\mu{\rm m}
\]

to acquire 25 eV from the field.

So after an ionising collision, there is effectively a region during which the electron has not yet reacquired enough energy to ionise again.

And

\[
2.5~\mu{\rm m}
\]

is not negligible compared with

\[
8.13~\mu{\rm m}.
\]

Therefore ionisation events are **not memoryless**. ([ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S0168900203003371), [le.infn.it](https://www.le.infn.it/~chiodini/allow_listing/la_fisica_degli_rpc.pdf))

This is almost exactly the physical intuition that motivated your proposal.

They even built a simplified model in which the ionisation probability depended explicitly on the distance \(\xi\) since the previous ionising collision rather than using a constant \(\alpha\). ([project-cms-rpc-endcap.web.cern.ch](https://project-cms-rpc-endcap.web.cern.ch/rpc/Physics/GasPhysics/RPC/Seminal%20paper/Detector%20physics%20and%20simulation%20of%20resistive%20plate%20chambers%20-%20ScienceDirect.pdf))

So the issue is not speculative. It was already recognized as a limitation of the standard avalanche-statistics picture.

---

# 4. But there is an even deeper memory effect

The argument above exists **even in a uniform constant field**.

What interests us even more is what happens when space charge creates a rapidly changing field.

Lippmann and Riegler found that during an RPC avalanche, the space-charge field can become comparable to the applied field. ([repository.cern](https://repository.cern/records/7e0p4-dy664))

Their simulations show regions where the field experienced by the main electron population is strongly reduced, while it is enhanced at the front and rear of the avalanche. ([web-docs.gsi.de](https://web-docs.gsi.de/~lippmann/files/paper/TNS-00029-2002.pdf))

For example, their calculation describes a stage where the field in part of the electron cloud falls to roughly half the applied field while the field at the avalanche tip can exceed twice the applied value. ([web-docs.gsi.de](https://web-docs.gsi.de/~lippmann/files/paper/TNS-00029-2002.pdf))

This produces precisely the scenario where locality needs examination.

Imagine an electron moving from

\[
E_1=100~{\rm kV/cm}
\]

into a region where space charge has suddenly produced

\[
E_2=40~{\rm kV/cm}.
\]

The conventional simulation immediately says:

\[
E=40~{\rm kV/cm}
\]

therefore

\[
\alpha=\alpha(40),
\qquad
\eta=\eta(40),
\qquad
v=v(40).
\]

But the electron might have entered that region carrying, for example,

\[
20~{\rm eV}
\]

of kinetic energy acquired in the preceding high-field region.

It does not immediately become a typical 40 kV/cm electron.

It has to lose that energy through collisions.

So for some finite interval,

\[
f(\varepsilon)
\neq
f_{\rm ss}(\varepsilon;40~{\rm kV/cm}).
\]

The converse is equally important.

An electron going from a low-field region into a high-field region does not instantly acquire the energetic tail characteristic of the higher field.

It needs to **heat up**.

Thus:

\[
\boxed{
\text{high}\ E\rightarrow\text{low}\ E:
\quad\text{electrons may remain temporarily too hot}
}
\]

while

\[
\boxed{
\text{low}\ E\rightarrow\text{high}\ E:
\quad\text{electrons may remain temporarily too cold}.
}
\]

That asymmetry can be extremely important for ionisation because \(\sigma_{\rm ion}(\varepsilon)\) has a threshold and strong energy dependence.

---

# 5. Therefore the same \(E\) need not imply the same ionisation rate

This gives us a beautiful diagnostic.

Take two populations of electrons at

\[
E=E_*.
\]

Population A has arrived from

\[
E>E_*.
\]

Population B has arrived from

\[
E<E_*.
\]

The local-field model necessarily predicts

\[
\alpha_A=\alpha_B=\alpha(E_*).
\]

A microscopic calculation does **not** require that.

It could give

\[
f_A(\varepsilon)\neq f_B(\varepsilon),
\]

and consequently

\[
\boxed{
R_{{\rm ion},A}
\neq
R_{{\rm ion},B}
}
\]

despite

\[
E_A=E_B.
\]

That would be an extremely clean demonstration of nonlocal kinetic behaviour.

In other words, we could literally demonstrate that

\[
\boxed{\alpha\neq\alpha(E)}
\]

as an instantaneous microscopic state variable under those conditions.

More correctly,

\[
\alpha_{\rm instantaneous}
=
\alpha
\left(
E,
f(\varepsilon)
\right),
\]

and

\[
f(\varepsilon)
\]

contains history.

---

# 6. There are two relaxation scales we need to measure

The relevant quantities are an **energy relaxation time**

\[
\tau_\varepsilon
\]

and an **energy relaxation length**

\[
\lambda_\varepsilon.
\]

The local-field approximation requires approximately

\[
\tau_\varepsilon
\ll
\tau_E,
\]

where

\[
\tau_E
=
\left|
\frac{1}{E}\frac{dE}{dt}
\right|^{-1}
\]

is the characteristic temporal variation scale of the field.

Likewise spatially we need

\[
\lambda_\varepsilon
\ll
L_E,
\]

where a convenient local field-gradient scale is

\[
L_E
=
\frac{|E|}
{|\nabla E|}.
\]

Equivalently, define

\[
\boxed{
K_t
=
\tau_\varepsilon
\left|
\frac{1}{E}\frac{dE}{dt}
\right|
}
\]

and

\[
\boxed{
K_x
=
\lambda_\varepsilon
\frac{|\nabla E|}{|E|}.
}
\]

Then:

\[
K_t\ll1,\quad K_x\ll1
\]

means the local approximation should be safe.

But if

\[
K_t\sim1
\]

or

\[
K_x\sim1,
\]

we should expect non-equilibrium effects.

This criterion is standard in non-equilibrium discharge physics. A recent Monte Carlo study of nanosecond discharges formulates the temporal LFA criterion essentially as requiring the electron energy relaxation frequency to greatly exceed the characteristic frequency at which \(E/N\) changes. ([DOI](https://doi.org/10.1088/1361-6463/adc277), [research.tue.nl](https://research.tue.nl/en/publications/are-local-field-and-local-energy-approximations-appropriate-for-m/)) Spatially, the electron energy relaxation length must likewise be small relative to the characteristic gradient length. ([PubMed Central (PMC)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5668321/))

---

# 7. This is known to fail in other rapidly evolving discharges

This is not just a mathematical concern.

The modern streamer literature explicitly warns that the local-field approximation can become inaccurate when fields vary rapidly, particularly near streamer heads, and that it cannot reproduce kinetic and nonlocal effects. ([DOI](https://doi.org/10.1088/1361-6595%2Fabaa05))

A 2025 study directly compared local-field and local-energy fluid approximations against a time-dependent Monte Carlo calculation. It found that finite electron relaxation can substantially alter reaction rates when the field changes too rapidly; the local-energy approximation was generally superior because it retains at least some temporal memory through an electron-energy equation. ([DOI](https://doi.org/10.1088/1361-6463/adc277), [research.tue.nl](https://research.tue.nl/en/publications/are-local-field-and-local-energy-approximations-appropriate-for-m/))

The physics is therefore firmly established.

The open question is:

\[
\boxed{\text{How large is it under RPC avalanche conditions?}}
\]

---

# 8. And the RPC community itself has essentially posed this question

This is perhaps the most striking source I found.

In the 2013 review *Challenges for resistive gaseous detectors towards RPC2014*, Gonzalez-Diaz and Sharma discuss precisely the limitations of the hydrodynamic RPC approach.

They state that the hydrodynamic framework requires an assumption of statistical equilibrium of the electron swarm between consecutive ionising collisions and explicitly say that this assumption **does not hold at high fields**. ([ResearchGate](https://www.researchgate.net/publication/258309878_Challenges_for_resistive_gaseous_detectors_towards_RPC2014))

They then describe the microscopic alternative as tracking electrons in 3-D, calculating interactions from the energy gained while drifting in the local field, and evaluating all cross sections at the actual electron energy. They further state that this must be connected to a field solver because of the strong RPC avalanche space charge. ([ResearchGate](https://www.researchgate.net/publication/258309878_Challenges_for_resistive_gaseous_detectors_towards_RPC2014))

That is extraordinarily close to the simulator you proposed.

So I would not present our project as inventing the concern.

Rather:

\[
\boxed{
\text{RPC literature identified the kinetic limitation;}
\quad
\text{we want to quantify it directly.}
}
\]

---

# 9. The most revealing part of the old space-charge calculation

There is a passage in the Lippmann-Riegler simulation that now deserves re-reading in this context.

As their avalanche develops, they find a stage where the electrons enter a strongly reduced field. They then immediately obtain strong attachment and reduced drift velocity from the corresponding field-dependent gas parameters. ([web-docs.gsi.de](https://web-docs.gsi.de/~lippmann/files/paper/TNS-00029-2002.pdf))

Schematically their calculation performs

\[
E:100\rightarrow40~{\rm kV/cm}
\]

followed immediately by

\[
\eta:
\eta(100)\rightarrow\eta(40).
\]

But a microscopic simulation would perform

\[
E:100\rightarrow40
\]

while retaining

\[
\varepsilon_i(t^-)
=
\varepsilon_i(t^+)
\]

at the instant of field change.

Only subsequent collisions alter the electron energy.

Therefore

\[
\eta_{\rm effective}(t^+)
\]

cannot necessarily equal the steady-state

\[
\eta(40~{\rm kV/cm})
\]

immediately.

This could affect exactly the mechanism that **terminates the avalanche**.

And that is why the question becomes particularly important.

---

# 10. It potentially affects the very mechanism of RPC avalanche saturation

The standard picture is approximately

\[
N_e\uparrow
\]

\[
\Downarrow
\]

\[
\rho_{\rm SC}\uparrow
\]

\[
\Downarrow
\]

\[
E_{\rm centre}\downarrow
\]

\[
\Downarrow
\]

\[
\alpha(E)\downarrow,\qquad
\eta(E)\uparrow
\]

\[
\Downarrow
\]

\[
\text{avalanche stops}.
\]

But suppose the electron population retains significant kinetic energy after

\[
E_{\rm centre}\downarrow.
\]

Then we might instead get

\[
E_{\rm centre}\downarrow
\]

but temporarily

\[
\langle\varepsilon\rangle
>
\langle\varepsilon\rangle_{\rm ss}(E_{\rm centre}),
\]

and therefore possibly

\[
R_{\rm ion}
>
R_{\rm ion}^{\rm LFA}.
\]

Avalanche growth would continue for some additional time.

Conversely, at the high-field avalanche front the LFA might overestimate multiplication because newly arriving electrons have not yet heated to the stationary high-field distribution.

These two errors could even partially cancel in total charge while still changing:

\[
\text{avalanche morphology},
\]

\[
\text{timing},
\]

\[
\text{electron energy spectrum},
\]

\[
\text{streamer probability},
\]

and

\[
\text{local ionisation distribution}.
\]

That last point is important: agreement of a hydrodynamic simulation with the **total measured charge** does not prove that the microscopic dynamics are correct.

Integrated observables can hide compensating errors.

---

# 11. I would make one experiment the first fundamental test

We do not initially need an RPC.

Take the actual RPC mixture and an ensemble of equilibrium electrons at

\[
E_1.
\]

At

\[
t=0
\]

instantaneously change the field to

\[
E_2.
\]

Track the electrons collision-by-collision.

Measure

\[
f(\varepsilon,t),
\]

\[
\langle\varepsilon\rangle(t),
\]

\[
R_{\rm ion}(t),
\]

\[
R_{\rm attach}(t),
\]

and

\[
v_d(t).
\]

The local-field prediction is extremely simple:

\[
t>0:
\qquad
R_{\rm ion}^{\rm LFA}
=
R_{\rm ion}^{\rm ss}(E_2).
\]

The microscopic simulation will instead give a transient:

\[
R_{\rm ion}(t)
\rightarrow
R_{\rm ion}^{\rm ss}(E_2).
\]

From that we measure

\[
\boxed{\tau_\varepsilon(E_1\rightarrow E_2)}.
\]

Do both directions:

\[
100\rightarrow40~{\rm kV/cm}
\]

and

\[
40\rightarrow100~{\rm kV/cm}.
\]

The relaxation need not even be symmetric.

---

# 12. Then perform the spatial equivalent

Construct

\[
E(z)=
\begin{cases}
E_1,&z<0,\\
E_2,&z>0.
\end{cases}
\]

Electrons equilibrated in \(E_1\) cross into \(E_2\).

Measure

\[
f(\varepsilon,z)
\]

and

\[
R_{\rm ion}(z).
\]

We determine how far they travel before

\[
f(\varepsilon,z)
\approx
f_{\rm ss}(\varepsilon;E_2).
\]

That gives

\[
\boxed{\lambda_\varepsilon}.
\]

Then we compare that number to the dimensions of the space-charge structures in the RPC.

If, for example,

\[
\lambda_\varepsilon=0.2~\mu{\rm m}
\]

while the field varies over

\[
30~\mu{\rm m},
\]

the conventional approach is probably excellent.

If instead

\[
\lambda_\varepsilon=10~\mu{\rm m}
\]

and the space-charge field varies over

\[
10-30~\mu{\rm m},
\]

we have a serious kinetic correction.

I do **not** want to guess which result we will obtain. That needs to be calculated for the actual RPC mixture.

---

# 13. Then comes the decisive RPC experiment

Before doing fully self-consistent PIC-MCC, we can make a very clever intermediate test.

Run the established Lippmann-style simulation and save

\[
E(z,t).
\]

Then take exactly that field history and feed it into the microscopic simulator.

So we compare:

### Standard calculation

\[
E(z,t)
\rightarrow
\alpha[E(z,t)],\eta[E(z,t)].
\]

### Microscopic replay

\[
E(z,t)
\rightarrow
\{\mathbf x_i,\mathbf p_i\}
\rightarrow
\sigma_j(\varepsilon_i)
\rightarrow
R_{\rm ion}(z,t).
\]

Importantly, **both simulations see exactly the same field**.

Therefore any difference cannot be blamed on different space-charge calculations.

It isolates precisely:

\[
\boxed{\text{the local-field approximation}.}
\]

That is a very strong numerical experiment.

---

# 14. And there is an extremely clean falsification observable

At some instant \(t\), collect electrons located where

\[
E=E_* \pm \delta E.
\]

Divide them according to their history.

For example:

\[
\mathcal A:
\qquad
E(t-\Delta t)>E_*,
\]

and

\[
\mathcal B:
\qquad
E(t-\Delta t)<E_*.
\]

Then compare

\[
f_A(\varepsilon)
\quad\text{vs}\quad
f_B(\varepsilon),
\]

and especially

\[
R_{{\rm ion},A}
\quad\text{vs}\quad
R_{{\rm ion},B}.
\]

The local-field approximation predicts:

\[
\boxed{
R_{{\rm ion},A}
=
R_{{\rm ion},B}
}
\]

because both populations see the same \(E_*\).

Microscopic kinetics permits

\[
\boxed{
R_{{\rm ion},A}
\neq
R_{{\rm ion},B}.
}
\]

If that difference is large compared with statistical uncertainties, we have directly demonstrated **kinetic memory in an RPC avalanche**.

I think that should be one of the central plots of the project.

---

## What we can claim now, and what we cannot

There is already strong evidence that the issue is physically legitimate. Riegler, Lippmann and Veenhof explicitly showed that high-field RPC avalanche statistics violate the assumption of collision-history independence. ([ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S0168900203003371), [cds.cern.ch](https://cds.cern.ch/record/570462/files/ep-2002-046.pdf)) Gonzalez-Diaz and Sharma later explicitly identified statistical-equilibrium assumptions of hydrodynamic RPC models as problematic at high fields and pointed toward microscopic tracking plus a field solver as the natural next level of description. ([ResearchGate](https://www.researchgate.net/publication/258309878_Challenges_for_resistive_gaseous_detectors_towards_RPC2014)) Modern non-equilibrium plasma work independently demonstrates that instantaneous local-field closures can fail when fields evolve faster than electron energy relaxation. ([DOI](https://doi.org/10.1088/1361-6595%2Fabaa05), [DOI](https://doi.org/10.1088/1361-6463/adc277))

What we **cannot yet claim** is that this produces a significant error in normal RPC observables. At atmospheric pressure, electron collision and energy-relaxation times can be very short. It is entirely possible that we will find

\[
\tau_\varepsilon\ll\tau_E,\qquad
\lambda_\varepsilon\ll L_E
\]

through almost the entire RPC avalanche, in which case we would provide a strong microscopic justification for the conventional models.

But the opposite result would be much more consequential.

The scientifically clean question is therefore not initially **“are existing RPC simulations incomplete?”** It is:

\[
\boxed{
\textbf{Does the electron energy distribution remain in local quasi-equilibrium during the rapid space-charge-driven evolution of an RPC avalanche?}
}
\]

If the answer is no, then a large class of existing RPC space-charge simulations contains a demonstrably incomplete kinetic closure. That is a precise, falsifiable, and potentially significant question.

<table style="border-collapse:collapse;border:0;width:auto;max-width:100%;margin:0 0 16px"><tbody><tr><td style="border:0;border-radius:8px;padding:10px 16px 2px;text-align:left;background:rgba(59,130,246,.15)"><p style="margin:0 0 8px"><strong>What is the slow part of the computation for the microscopic case?</strong></p></td></tr></tbody></table>

There are **two different computational bottlenecks**, and which one dominates depends on whether space charge is switched on.

For the microscopic model **without space charge**, the expensive part is the enormous number of electron-neutral collisions that must be sampled. Garfield++ describes `AvalancheMicroscopic` exactly this way: each electron is propagated collision-to-collision, with null-collision sampling, energy-dependent collision-rate lookup, process selection, and momentum/energy updates at every collision. ([garfieldpp.web.cern.ch](https://garfieldpp.web.cern.ch/doxygen/UserGuide.pdf)) The 2025 CUDA work calls `AvalancheMicroscopic` one of Garfield++'s most demanding algorithms and finds the benefit of GPU acceleration grows strongly for high-gain avalanches. ([DOI](https://doi.org/10.1088/1748-0221/20/12/p12019))

A rough scale explains why. At atmospheric pressure,

\[
N_{\rm gas}\sim 2.5\times10^{25}\ {\rm m^{-3}}.
\]

For representative values

\[
\sigma\sim10^{-20}\ {\rm m^2},\qquad v\sim10^6\ {\rm m/s},
\]

the collision frequency is approximately

\[
\nu=N\sigma v
\sim2.5\times10^{11}\ {\rm s^{-1}},
\]

corresponding to a mean free time of only

\[
\tau\sim4\ {\rm ps}.
\]

The exact value varies strongly with energy, gas and collision channel, but the scale illustrates the issue: an electron may undergo many tens or hundreds of collisions while crossing an RPC gap.

And every ionisation creates another electron.

So the cost grows approximately with the **total number of electron collision events**, not simply with the final number of avalanche electrons.

If an avalanche reaches

\[
10^6
\]

electrons, it is easy to reach something like

\[
10^7-10^9
\]

microscopic collision operations, depending on the avalanche history.

Each one requires, at minimum,

\[
\varepsilon
\rightarrow
\{\nu_i(\varepsilon)\}
\rightarrow
\text{random collision time}
\rightarrow
\text{collision type}
\rightarrow
\text{new energy/direction}.
\]

These operations are individually cheap, but there are extraordinarily many of them.

## With space charge, however, there is a second potentially worse bottleneck

Every electron and ion contributes to

\[
\rho(\mathbf r,t),
\]

which modifies

\[
\nabla\cdot(\epsilon\nabla\phi)
=
-\rho
\]

and therefore

\[
\mathbf E=-\nabla\phi.
\]

The naïve solution would be to calculate the Coulomb field at every electron due to every other charge:

\[
\mathbf E_i
=
\sum_{j\ne i}\mathbf E_{ij}.
\]

That scales as

\[
\boxed{O(N^2)}.
\]

At

\[
N=10^6,
\]

that means of order

\[
10^{12}
\]

pair interactions **per field update**.

That is essentially unusable.

This is why we would use a PIC approach.

Instead:

\[
\{\mathbf x_i,q_i\}
\rightarrow
\rho_{\rm grid}
\rightarrow
\phi_{\rm grid}
\rightarrow
\mathbf E_{\rm grid}
\rightarrow
\mathbf E(\mathbf x_i).
\]

The costs become roughly

\[
O(N)
\]

for depositing particles onto the grid,

plus the Poisson solution, which can approach

\[
O(M)
\]

with good multigrid methods or

\[
O(M\log M)
\]

for suitable FFT-based geometries, where \(M\) is the number of mesh cells/nodes.

Then another

\[
O(N)
\]

operation interpolates \(\mathbf E\) back to the electrons.

This is dramatically better than \(O(N^2)\).

### The mesh can nevertheless become expensive

The avalanche-space-charge field has structure on micrometre and sub-micrometre scales.

A recent Garfield++ microscopic-space-charge implementation investigated precisely this issue and reported good field convergence at approximately **20,000 nodes/cm in each direction**, corresponding to a spacing of about

\[
0.5~\mu{\rm m}.
\]

 ([repository.cern](https://repository.cern/records/fpfgq-hc985))

For an RPC gap of

\[
250~\mu{\rm m},
\]

that alone means roughly

\[
500
\]

nodes across the gap.

In an axisymmetric \(r-z\) model, that is quite manageable.

In a full 3-D domain, however, something like

\[
500\times400\times400
\]

would already be

\[
8\times10^7
\]

grid cells.

So **3-D Poisson resolution rapidly becomes a major memory and computation problem**.

---

## Therefore there are approximately four costs

For the simulator we are discussing, I would rank them as follows.

| Operation | Scaling | Importance |
|---|---:|---|
| Microscopic collision tracking | \(\sim O(N_{\rm collisions})\) | Very large |
| Charge deposition + field interpolation | \(O(N)\) per SC update | Large |
| Poisson/space-charge solve | \(O(M)\) to \(O(M\log M)\) ideally | Potentially very large |
| Direct particle-particle Coulomb field | \(O(N^2)\) | Prohibitive |

The last one should simply be avoided.

RPC-specific work already emphasizes that detailed particle simulations become especially expensive once dynamic space charge is included, and this is one of the reasons parallel implementations have been developed. ([indico.cern.ch](https://indico.cern.ch/event/1123140/contributions/4994314/), [indico.cern.ch](https://indico.cern.ch/event/1123140/book-of-abstracts.pdf))

## There is another important distinction: the field does not need updating after every collision

This could save us enormously.

Microscopic collisions happen on perhaps

\[
\mathrm{ps}
\]

or sub-ps scales, while the total avalanche charge distribution changes on a slower collective scale.

We do **not** necessarily need:

\[
\text{collision}
\rightarrow
\text{Poisson solve}
\rightarrow
\text{collision}
\rightarrow
\text{Poisson solve}.
\]

Instead we can have two clocks.

Microscopic transport:

\[
\Delta t_{\rm collision}
\sim \mathrm{ps}
\]

while the space-charge field is updated every

\[
\Delta t_{\rm SC}
\]

such that many electron collisions can occur between field solves:

\[
\Delta t_{\rm SC}
\gg
\Delta t_{\rm collision}.
\]

The correct \(\Delta t_{\rm SC}\) would have to be established by convergence tests.

That separation could be critical.

---

# What I expect to be the slowest part in our particular project

Initially, **collision-by-collision electron tracking**.

For

\[
1,\ 10,\ 10^2,\ 10^3
\]

electrons, the field calculation is trivial compared with repeatedly processing microscopic collisions.

As the avalanche approaches

\[
10^5-10^7
\]

charges, a properly designed PIC Poisson solver and the microscopic transport both become substantial.

If we restrict ourselves initially to an **axisymmetric \(r,z\) space-charge grid**, I strongly suspect the electron collision engine will remain the principal computational load. The Poisson problem in two dimensions is comparatively cheap.

That is attractive because microscopic electron trajectories are exceptionally parallel:

```text
electron 1 ── collision ── collision ── collision
electron 2 ─ collision ─ collision ── collision
electron 3 ─── collision ─ collision ─ collision
...
```

Between global space-charge updates, electrons can essentially be evolved independently.

This maps extremely naturally onto a GPU. The recent CUDA Garfield++ work demonstrates substantial acceleration of `AvalancheMicroscopic`, especially as avalanche size increases. ([DOI](https://doi.org/10.1088/1748-0221/20/12/p12019))

The global synchronization would then be:

\[
\boxed{
\begin{array}{c}
\text{GPU microscopic transport}\\
\downarrow\\
\text{deposit charges onto grid}\\
\downarrow\\
\text{Poisson solve}\\
\downarrow\\
\text{update }E(r,z)\\
\downarrow\\
\text{GPU microscopic transport}\\
\vdots
\end{array}}
\]

That is computationally much more plausible than it might initially sound.

And importantly for the scientific question we were discussing, **we do not need \(10^7\) explicit electrons initially**. To test the kinetic-memory/local-field approximation, we can first prescribe an RPC-like \(E(z,t)\) and microscopically transport perhaps \(10^4\!-\!10^5\) independent electrons through it. That completely removes the expensive self-consistent Poisson loop while directly testing whether

\[
f(\varepsilon,t)
\stackrel{?}{=}
f_{\rm ss}(\varepsilon;E(t)).
\]

That experiment is computationally far easier than the eventual fully self-consistent microscopic avalanche, and it tests the central physics first.

<table style="border-collapse:collapse;border:0;width:auto;max-width:100%;margin:0 0 16px"><tbody><tr><td style="border:0;border-radius:8px;padding:10px 16px 2px;text-align:left;background:rgba(59,130,246,.15)"><p style="margin:0 0 8px"><strong>Maybe a machine learning solver can be made which receives the positions of all the electrons and returns the field. I dont know if this is well defined and makes sense</strong></p></td></tr></tbody></table>

Yes. It is well defined, and remarkably, a paper published as an arXiv preprint only a few days ago proposes almost exactly what you just described.

For a fixed RPC geometry, define the instantaneous charged-particle state as

\[
\mathcal P=
\{(\mathbf x_i,q_i)\}_{i=1}^{N}.
\]

More properly, this must contain **electrons, positive ions, and any negative ions**, not electrons alone. The corresponding microscopic charge distribution is

\[
\rho(\mathbf r)
=
\sum_i q_i\delta(\mathbf r-\mathbf x_i),
\]

or, numerically, a suitably regularized particle shape rather than an ideal delta function. The field is then determined by

\[
\nabla\cdot[\epsilon(\mathbf r)\nabla\phi(\mathbf r)]
=
-\rho(\mathbf r),
\qquad
\mathbf E=-\nabla\phi ,
\]

together with the RPC boundary conditions.

Therefore there is a perfectly well-defined operator

\[
\boxed{
\mathcal F:
\{(\mathbf x_i,q_i)\}_{i=1}^N
\longrightarrow
\mathbf E(\mathbf r)
}
\]

or, even more economically,

\[
\boxed{
\mathcal F:
\{(\mathbf x_i,q_i)\}
\longrightarrow
\{\mathbf E(\mathbf x_i)\}
}
\]

because for microscopic tracking we primarily need the field **at the particle positions**.

## Someone has just proposed essentially this

A preprint submitted on **October 29, 2026**, called **NEOPIC: A Neural Operator Framework for Particle-based Kinetic Plasma Simulations**, introduces a neural operator that takes the empirical distribution of particles **directly**, without first depositing them onto a grid, and returns the electric field at the particle positions. It is intended specifically to replace the electrostatic field solver inside kinetic particle simulations. ([arXiv](https://arxiv.org/abs/2610.40528))

Their structure is essentially

\[
\{\mathbf x_i,q_i\}
\xrightarrow{\text{neural operator}}
\{\mathbf E_i\}.
\]

They report an \(O(N_p)\) complexity with respect to particle number and test it on several 2-D and 3-D electrostatic plasma problems. Importantly, it handles a variable number of particles through the **empirical particle measure**, rather than concatenating particle coordinates into a fixed-size neural-network input. ([arXiv](https://arxiv.org/abs/2610.40528))

So your idea is not only mathematically sensible; it is essentially an active research direction **right now**.

However, this is a very new preprint, not an established RPC technique, and the reported benchmarks are plasma test problems, not RPC avalanches.

## There is an important simplification specific to our RPC

We should separate

\[
\mathbf E_{\rm total}
=
\mathbf E_{\rm HV}
+
\mathbf E_{\rm SC}.
\]

The externally applied RPC field

\[
\mathbf E_{\rm HV}
\]

does not need machine learning at all. For a fixed detector geometry and applied voltage, calculate it once with a conventional high-accuracy electrostatic solver.

Then the ML model only needs to predict

\[
\boxed{\mathbf E_{\rm SC}}.
\]

That makes the learning problem substantially cleaner.

The input is

\[
\mu(\mathbf r)=
-e\sum_{j\in e}\delta(\mathbf r-\mathbf x_j)
+
e\sum_{k\in +}\delta(\mathbf r-\mathbf x_k)
-
e\sum_{\ell\in -}\delta(\mathbf r-\mathbf x_\ell),
\]

and we learn

\[
\mu\longrightarrow\mathbf E_{\rm SC}.
\]

The collision model then sees

\[
\boxed{
\mathbf E_i
=
\mathbf E_{\rm HV}(\mathbf x_i)
+
\mathbf E_{\rm SC}(\mathbf x_i).
}
\]

That is precisely what our microscopic tracker needs.

---

## There is an interesting catch: Poisson's equation is linear

For fixed geometry and fixed permittivities,

\[
\nabla\cdot(\epsilon\nabla\phi)=-\rho
\]

is linear in \(\rho\).

Consequently,

\[
\mathcal F(a\rho_1+b\rho_2)
=
a\mathcal F(\rho_1)
+
b\mathcal F(\rho_2).
\]

This makes me slightly cautious about immediately using a generic neural network.

We would be training a nonlinear approximator to reproduce a **known linear operator**.

In principle the exact answer can be expressed with a Green function:

\[
\phi(\mathbf r)
=
\int
G(\mathbf r,\mathbf r')
\rho(\mathbf r')\,d^3r',
\]

so for particles,

\[
\phi(\mathbf r)
=
\sum_i
q_iG(\mathbf r,\mathbf x_i).
\]

And therefore

\[
\boxed{
\mathbf E(\mathbf r)
=
-\sum_iq_i\nabla_{\mathbf r}
G(\mathbf r,\mathbf x_i).
}
\]

For our fixed RPC geometry, that is extremely attractive.

Instead of teaching a neural network all of electrostatics, we might calculate or learn only

\[
\boxed{G(\mathbf r,\mathbf r')}
\]

for the RPC geometry.

Then arbitrary avalanche configurations follow automatically by superposition.

### This gives us several possible algorithms

A brute-force evaluation would be

\[
E_i
=
\sum_{j\ne i}
K(\mathbf x_i,\mathbf x_j)q_j
\]

and cost

\[
O(N^2).
\]

But there are established ways to accelerate exactly this sort of summation:

\[
\text{Fast Multipole Method}
\sim O(N),
\]

or approximately \(O(N\log N)\) depending on implementation;

particle-mesh/FFT methods:

\[
\sim O(N+M\log M);
\]

tree methods:

\[
\sim O(N\log N);
\]

and now neural operators such as NEOPIC:

\[
\sim O(N)
\]

according to its complexity analysis. ([arXiv](https://arxiv.org/abs/2610.40528))

So ML has to beat **very strong classical competitors**, not the naïve \(N^2\) calculation.

---

# Why raw particle positions are slightly tricky

We cannot make a conventional network with

```text
x1,y1,z1,x2,y2,z2,... → field
```

because during an avalanche

\[
N=1\rightarrow2\rightarrow10^3\rightarrow10^6
\]

and therefore the input dimension changes constantly.

Also,

\[
\{x_1,x_2,x_3\}
\]

and

\[
\{x_3,x_1,x_2\}
\]

must give exactly the same result.

The architecture therefore has to be **permutation invariant/equivariant**.

Suitable families include:

- neural operators acting on particle measures;
- graph neural networks;
- set-based networks;
- learned Green-function/kernel methods;
- nonuniform Fourier neural operators.

NEOPIC uses the neural-operator route specifically to handle this issue. ([arXiv](https://arxiv.org/abs/2610.40528))

---

# The self-field also has to be treated carefully

For ideal point charges,

\[
|\mathbf E_i|\rightarrow\infty
\]

at the location of particle \(i\) itself.

But an electron must not exert a Coulomb force on itself.

Thus when evaluating

\[
\mathbf E(\mathbf x_i),
\]

we require

\[
\boxed{
\mathbf E_i
=
\sum_{j\ne i}
\mathbf E_{j\rightarrow i}.
}
\]

PIC methods instead give particles a finite shape and consistently handle the corresponding self-force.

A neural solver must reproduce the same convention. Otherwise it can learn a numerically pathological field near individual particles.

This is not a minor detail for our case.

---

## The RPC boundary conditions are actually helpful

Our geometry is much more constrained than a generic plasma simulation.

We have approximately planar layers:

```text
electrode
────────────────────────

glass
────────────────────────

gas
       e−   e−
     e−  +   e−
       +   +

────────────────────────
glass

────────────────────────
electrode
```

The geometry does not change.

The dielectric constants do not change.

The boundary positions do not change.

Only

\[
\{\mathbf x_e,\mathbf x_+,\mathbf x_-\}
\]

change.

Therefore the neural operator would not have to learn “electrostatics everywhere.” It would learn a **single fixed RPC electrostatic operator**.

That is a much easier problem.

---

# But I would not initially make ML responsible for correctness

Because the scientific purpose of our project is to test whether conventional RPC approximations fail, we should avoid introducing another uncontrolled approximation at the very beginning.

For example, suppose our microscopic model predicts 10% more multiplication than the hydrodynamic calculation.

We need to know whether that is due to

\[
\text{kinetic memory}
\]

or simply because

\[
\mathbf E_{\rm ML}
\]

has a 2% systematic error near the avalanche head.

And because ionisation rates can depend very strongly on field, a small field error can produce a disproportionately large avalanche error.

There are already PIC studies using learned Poisson solvers, but recent work also reports degradation from noisy particle charge distributions and therefore uses hybrid neural/classical methods rather than relying blindly on the neural field solution. ([Hfcas](https://pst.hfcas.ac.cn/article/doi/10.1088/2058-6272/ae055d))

So for the **reference simulator**, I would insist on an ordinary high-accuracy solver.

Then ML can be an acceleration layer.

---

# A very strong architecture would therefore be

### Reference mode

\[
\{\mathbf x_i,q_i\}
\]

\[
\downarrow
\]

exact/reference charge-field algorithm

\[
\downarrow
\]

\[
\mathbf E_{\rm SC}^{\rm ref}.
\]

Use this for validation and generating training data.

### Fast mode

\[
\{\mathbf x_i,q_i\}
\]

\[
\downarrow
\]

neural operator

\[
\downarrow
\]

\[
\mathbf E_{\rm SC}^{\rm ML}.
\]

Then continuously check

\[
\frac{
\|\mathbf E_{\rm ML}-\mathbf E_{\rm ref}\|
}{
\|\mathbf E_{\rm ref}\|
}.
\]

Most importantly, compare errors specifically where the electrons are located, rather than over empty space.

---

## I would go one step further

Instead of training the model to predict the **whole field everywhere**, train it to answer exactly the question required by the collision engine:

\[
\boxed{
\{(\mathbf x_j,q_j)\}_{j=1}^N,\quad\mathbf x_i
\rightarrow
\mathbf E_{\rm SC}(\mathbf x_i).
}
\]

For all particles simultaneously:

\[
\boxed{
\{(\mathbf x_j,q_j)\}_{j=1}^N
\rightarrow
\{\mathbf E_{\rm SC}(\mathbf x_i)\}_{i=1}^N.
}
\]

No gigantic 3-D field array needs to exist.

This is precisely the particularly interesting aspect of the very recent NEOPIC approach: it maps the empirical particle measure directly to fields at particle locations rather than requiring a mesh representation. ([arXiv](https://arxiv.org/abs/2610.40528))

### So your idea is more than plausible

The architecture could ultimately be

\[
\boxed{
\begin{array}{c}
\text{electron positions + momenta}\\
\text{ion positions}\\
\downarrow\\
\textbf{neural field operator}\\
\downarrow\\
\mathbf E_{\rm SC}(\mathbf x_i)\\
\downarrow\\
\mathbf E_{\rm HV}+\mathbf E_{\rm SC}\\
\downarrow\\
\text{microscopic collision engine}\\
\sigma_j(\varepsilon_i)\\
\downarrow\\
\text{new positions/momenta/particles}\\
\downarrow\\
\textbf{neural field operator}\\
\vdots
\end{array}}
\]

There is therefore a potentially very modern computational project here: **microscopic RPC transport with kinetic memory, accelerated by a particle-to-field neural operator**.

My main reservation is that, because the RPC electrostatic operator is fixed and linear, I would benchmark a neural operator against a **precomputed Green-function/Fast-Multipole/FFT solution first**. It is entirely possible that the classical structure of the RPC problem lets us calculate the field just as fast, with controlled numerical error and no training at all. If ML wins that benchmark, then it becomes genuinely compelling rather than merely fashionable.

<table style="border-collapse:collapse;border:0;width:auto;max-width:100%;margin:0 0 16px"><tbody><tr><td style="border:0;border-radius:8px;padding:10px 16px 2px;text-align:left;background:rgba(59,130,246,.15)"><p style="margin:0 0 8px"><strong>Please search extensively in RPC conferences , DRD1 workshops and schools about this</strong></p></td></tr></tbody></table>

Yes. I searched the RPC-conference, RD51/DRD1 workshop, school, and associated simulation material specifically for microscopic transport, PIC/MCC, local-field approximations, self-consistent space charge, and machine-learning field solvers.

The most important result is that I found something **stronger than what I had told you earlier**:

> **At RPC2024, Bošnjaković, Simonović and Dujko presented an RPC simulation that is essentially the microscopic model we have been discussing: a 2.5-D PIC/MCC calculation in which individual electron trajectories and electron-neutral collisions are treated microscopically, charges are deposited onto a 2-D axisymmetric mesh, Poisson's equation is solved self-consistently, and the result is compared directly with a fluid RPC model using the local-field approximation.** ([indico.cern.ch](https://indico.cern.ch/event/1354736/contributions/contributions.pdf), [indico.global](https://indico.global/event/6191/sessions/9267/))

That substantially changes the scientific landscape.

## What I found chronologically

| Date / venue | Work | What was actually simulated | Relevance to us |
|---|---|---|---|
| RPC Workshop 2014 | Bošnjaković et al., microscopic MC RPC | Individual electrons and gas collisions; 0.3-mm timing RPC | Establishes genuine microscopic RPC transport long ago, but no self-consistent large-avalanche SC in that model. ([ipbIndico (Indico)](https://indico.ipb.ac.rs/event/462/attachments/392/770/Danko_Bosnjakovic_-_Kopije_radova.pdf), [mail.ipb.ac.rs](https://mail.ipb.ac.rs/~sasha/pub.html)) |
| 2014 transport studies | Bošnjaković, Petrović, White, Dujko | Boltzmann and microscopic MC electron swarm transport for RPC gases | Detailed foundation for flux/bulk coefficients and non-conservative collisions. ([researchonline.jcu.edu.au](https://researchonline.jcu.edu.au/35892/)) |
| RD51 Mini-Week 2016 | Dujko + Bošnjaković | Dedicated talks on “kinetic and fluid description” and “microscopic and fluid modeling of RPCs” | The kinetic-vs-fluid problem was already explicitly being studied in RD51. ([indico.cern.ch](https://indico.cern.ch/event/532518/sessions/195213/), [indico.cern.ch](https://indico.cern.ch/event/532518/?print=1&view=standard_inline_minutes)) |
| J. Phys. D / RD51-era work, 2016 | Bošnjaković et al. | Fluid RPC simulation with transport coefficients derived microscopically | Explicitly states that LFA assumes electrons are in equilibrium with the local field. Also points toward higher-order models for non-local effects. ([mail.ipb.ac.rs](https://mail.ipb.ac.rs/~sasha/papers/Bosnjakovic_Dujko_16_jpd_RPC_Fluid_Models.pdf)) |
| RPC2022 | Dey et al. / Garfield++ + neBEM | Dynamic RPC space charge with `pAvalancheMC`, parallelized | Self-consistent particle/space-charge direction, but not full collision-by-collision microscopic transport. |
| RD51 2023 | Garfield++/neBEM RPC SC development | Continued parallel space-charge calculations | Direct predecessor of present DRD1 development. |
| DRD1 2024 topical work | Garfield++ large avalanches/space charge | Riegler-Lippmann/grid approaches; neBEM developments | Community focus remains efficient large-avalanche SC computation. |
| **RPC2024** | **Bošnjaković, Simonović, Dujko** | **2.5-D PIC/MCC versus 2-D LFA fluid model, both with Poisson SC** | **Directly addresses our principal question.** ([indico.global](https://indico.global/event/6191/contributions/), [indico.global](https://indico.global/event/6191/timetable/?view=standard_numbered)) |
| DRD1 School 2024 / 2025 Garfield updates | Garfield++ RPC avalanche grid methods | Microscopic early avalanche → grid representation for large avalanche | Practical production approach uses a hybrid because fully microscopic evolution is expensive. |
| DRD1 2025 | Garfield++ / RCC / space-charge work | Classical numerical field solvers and grid SC | No neural particle-to-field solver found. ([indico.cern.ch](https://indico.cern.ch/event/1489983/timetable/?print=1&view=standard)) |
| DRD1 Simulation School 2026 | Monte Carlo, FEM, Magboltz/LXCat, Garfield++ | Full detector simulation training | Current educational baseline remains classical MC + FEM/field solvers. ([indico.cern.ch](https://indico.cern.ch/event/1606443/program)) |
| DRD1 July 2026 | Dutta | **Self-consistent space-charge modelling using neBEM within Garfield++** | Very current work still attacks the field bottleneck with a classical BEM solver rather than ML. ([indico.cern.ch](https://indico.cern.ch/event/1662850/timetable/?view=nicecompact), [indico.cern.ch](https://indico.cern.ch/event/1662850/contributions/)) |
| DRD1 School 2026 ML | Giannandrea | Dense NN predicts RPC efficiency vs gas composition | ML appears in RPC work, but **not as the microscopic field solver we proposed**. ([indico.cern.ch](https://indico.cern.ch/event/1606443/contributions/7084826/)) |

## The RPC2024 calculation is the critical one

The talk is titled **“Microscopic and fluid modelling of RPCs under LHC-like conditions”**, by Danko Bošnjaković, Ilija Simonović and Saša Dujko.

Their microscopic model is explicitly described as:

\[
\boxed{\text{PIC/MCC}}
\]

with electrons tracked in three dimensions.

The collision probabilities are calculated from electron scattering cross sections. They use a null-collision Monte Carlo procedure, so the interaction channel is chosen according to energy-dependent cross sections. In other words, this side of their calculation is very close to what you proposed:

\[
\mathbf x_i,\mathbf v_i,\varepsilon_i
\rightarrow
\sigma_j(\varepsilon_i)
\rightarrow
\text{collision}.
\]

The particle charges, including electrons and positive/negative ions, are mapped onto a 2-D axisymmetric numerical grid. Then they solve Poisson's equation to obtain the instantaneous field, interpolate the field back to the particles, and continue microscopic tracking. The implementation uses AMReX and its multigrid Poisson solver. ([indico.cern.ch](https://indico.cern.ch/event/1354736/contributions/contributions.pdf), [spig2024.ipb.ac.rs](https://www.spig2024.ipb.ac.rs/Spig2024-Book-Onine.pdf))

So this is essentially

\[
\boxed{
\text{microscopic MCC}
+
\text{PIC charge deposition}
+
\text{self-consistent Poisson}
}
\]

for an RPC.

That is exactly the class of calculation we were contemplating.

There is one important computational qualification: they use **particle rescaling / superparticles** to control the explosion in particle number. Therefore, at very large avalanche size, they are not necessarily maintaining one computational object for every physical electron. But the dynamics of the computational particles remain microscopic collision-based rather than replacing them completely with \(\alpha(E)\).

---

# And they compare it directly with the approximation we want to test

Their second code is a fluid model:

\[
\frac{\partial n_e}{\partial t}
+
\nabla\cdot
\left(
n_e\mathbf W-D\nabla n_e
\right)
=
n_e(\alpha-\eta)|\mathbf W|,
\]

with corresponding ion equations and Poisson's equation.

And the slides explicitly state:

> **local field approximation is assumed**

meaning

\[
\mathbf W=\mathbf W(E),\qquad
D=D(E),\qquad
\alpha=\alpha(E),\qquad
\eta=\eta(E).
\]

 ([indico.global](https://indico.global/event/6191/contributions/51195/attachments/25783/44497/D%20Bosnjakovic%20RPC%202024.pdf))

This is therefore a remarkably clean comparison:

\[
\boxed{
\begin{array}{ccc}
\text{PIC/MCC} && \text{Fluid/LFA}\\[2mm]
\varepsilon_i(t) && \alpha(E),\eta(E),W(E),D(E)\\
\sigma_j(\varepsilon_i) && \text{swarm coefficients}\\
\text{collision history retained} && \text{local equilibrium assumed}\\
\text{Poisson SC} && \text{Poisson SC}
\end{array}}
\]

This is much closer to the experiment we wanted than I initially realized.

---

# What does their comparison show?

This is where the result becomes particularly interesting.

Their RPC2024 plots show PIC/MCC, fluid with flux coefficients, and fluid with bulk coefficients evolving under the same kind of RPC conditions. The induced-current curves and avalanche development are **of the same overall magnitude and shape** rather than diverging catastrophically. Around the maximum of the pulse, the plotted fluid and PIC/MCC currents differ at roughly the tens-of-percent level rather than by orders of magnitude. One shown comparison has peak currents around approximately \(3.5\) mA for PIC/MCC, \(4.1\) mA for one fluid formulation and \(3.4\) mA for the other. ([indico.global](https://indico.global/event/6191/contributions/51195/attachments/25783/44497/D%20Bosnjakovic%20RPC%202024.pdf))

This is scientifically important for our hypothesis.

It suggests that, at least for the specific RPC conditions investigated,

\[
\boxed{\text{LFA is not catastrophically wrong.}}
\]

In fact, it appears to reproduce a surprisingly large amount of the fully kinetic avalanche behaviour.

But it does **not** demonstrate that kinetic memory is negligible.

There are visible differences, and the answer depends materially on which macroscopic transport coefficients are used.

That connects directly to work this group had already done a decade earlier.

---

# A subtle point I had underestimated: flux versus bulk transport

Their 2016 work is very relevant.

They explicitly warn that there are two different sets of swarm transport quantities:

\[
\text{flux coefficients}
\]

and

\[
\text{bulk coefficients}.
\]

In gases with ionisation and attachment, these need not coincide because creation/destruction of particles alters the motion of the swarm centre of mass.

At typical RPC fields of roughly \(200{-}400\) Td, they reported differences of about \(5{-}15\%\) in some transport quantities. ([mail.ipb.ac.rs](https://mail.ipb.ac.rs/~sasha/papers/Bosnjakovic_Dujko_16_jpd_RPC_Fluid_Models.pdf))

This matters because some apparent disagreement between microscopic and fluid simulations need not be caused by the kinetic-memory effect we identified. It may come from using the wrong macroscopic closure coefficients.

Their paper says explicitly:

\[
\text{LFA assumes electrons are in equilibrium with the local electric field}
\]

and hence the transport coefficients are functions only of the local field. ([mail.ipb.ac.rs](https://mail.ipb.ac.rs/~sasha/papers/Bosnjakovic_Dujko_16_jpd_RPC_Fluid_Models.pdf))

Even more interestingly, immediately afterward they discuss higher-order fluid models, including a local-mean-energy approach and models developed for **non-local effects in streamer dynamics**, and state that application of higher-order fluid models to RPCs was an intended direction. ([mail.ipb.ac.rs](https://mail.ipb.ac.rs/~sasha/papers/Bosnjakovic_Dujko_16_jpd_RPC_Fluid_Models.pdf))

So the exact conceptual weakness we identified was already understood by the Belgrade transport group.

---

# The historical path is clearer now

There is a continuous research line here.

In 2014 they published a genuinely microscopic RPC Monte Carlo model in which **individual electrons and their collisions with gas molecules are followed**. It was applied to a 0.3-mm timing RPC and used to calculate timing resolution, efficiency, and avalanche fluctuations. ([ipbIndico (Indico)](https://indico.ipb.ac.rs/event/462/attachments/392/770/Danko_Bosnjakovic_-_Kopije_radova.pdf))

Also in 2014 they performed detailed Boltzmann/Monte Carlo studies of RPC electron transport, explicitly investigating non-conservative ionisation/attachment effects and spatially resolved swarm properties. ([researchonline.jcu.edu.au](https://researchonline.jcu.edu.au/35892/))

At the June 2016 RD51 Mini-Week, the programme put two talks consecutively:

**Saša Dujko:** *Kinetic and fluid description of charged particle swarms and its application in modeling of gaseous detectors*

followed by

**Danko Bošnjaković:** *Microscopic and fluid modeling of resistive plate chambers*. ([indico.cern.ch](https://indico.cern.ch/event/532518/sessions/195213/))

Then, by RPC2024, they had added self-consistent PIC space charge to the microscopic model and put it head-to-head with the fluid model.

This is almost exactly the trajectory of the research project we were independently constructing in this discussion.

---

# What has *not* been done, as far as I can find

This is where I think there is still a valuable research question.

I have not found in the RPC/RD51/DRD1 material a dedicated experiment that asks:

\[
\boxed{
E(t)=E_*
\quad\text{but}\quad
f_e(\varepsilon,t)
\stackrel{?}{=}
f_{\rm ss}(\varepsilon;E_*)
}
\]

during an actual space-charge-saturated avalanche.

In particular, I did not find an RPC study plotting something like

\[
f_e(\varepsilon\mid E=E_*,\text{previously high field})
\]

against

\[
f_e(\varepsilon\mid E=E_*,\text{previously low field}),
\]

or measuring

\[
R_{\rm ion}^{\rm microscopic}(t)
-
R_{\rm ion}^{\rm LFA}[E(t)]
\]

as the space-charge field changes.

That is a **much more surgical test** than simply comparing total avalanche sizes or induced currents.

The RPC2024 comparison tells us:

\[
\text{PIC/MCC output}
\approx
\text{fluid output}
\]

to a certain level.

It does not tell us **why**, nor whether local kinetic errors cancel when integrated over the avalanche.

That distinction remains important.

For example, the fluid model could overestimate ionisation at the high-field avalanche head while underestimating it after electrons enter a field-depleted region. Total charge could remain similar while the local physics differs.

So our proposed test remains meaningful.

---

# The RPC2024 calculation also answers our computational question

Their architecture is essentially what I suggested before:

\[
\text{microscopic particles}
\rightarrow
\text{charge deposition}
\rightarrow
\text{Poisson}
\rightarrow
\text{field interpolation}
\rightarrow
\text{microscopic particles}.
\]

They implement it with **AMReX**, a high-performance C++ framework supporting parallelism and adaptive-mesh infrastructure. The associated PIC/MCC work uses a multigrid Poisson solver. ([indico.cern.ch](https://indico.cern.ch/event/1354736/contributions/contributions.pdf), [spig2024.ipb.ac.rs](https://www.spig2024.ipb.ac.rs/Spig2024-Book-Onine.pdf))

This means we should study their implementation very carefully before writing a solver from scratch.

There is also now broader work involving Saša Dujko on massively GPU-parallel 3-D PIC/MCC streamer simulations. A 2026 implementation reports scaling PIC/MCC to hundreds of GPUs and explicitly targets the enormous particle-count problem. It is not an RPC-specific paper, but the numerical methodology is extremely relevant. ([ScienceDirect](https://www.sciencedirect.com/science/article/pii/S001046552600384X))

---

# What DRD1 is doing about the field solver

Here I found an interesting contrast with your machine-learning idea.

At the **8th DRD1 Collaboration Meeting, July 1, 2026**, WG4 had a dedicated presentation:

**“Self-Consistent Space-Charge Modeling for Avalanche Simulation Using neBEM within Garfield++”**, Shubhabrata Dutta. ([indico.cern.ch](https://indico.cern.ch/event/1662850/timetable/?view=nicecompact), [indico.cern.ch](https://indico.cern.ch/event/1662850/contributions/))

At the 2025 DRD1 meetings, there were already presentations on making neBEM computationally efficient and incorporating dynamic space-charge fields into Garfield++. ([indico.cern.ch](https://indico.cern.ch/event/1543925/timetable/?print=1&view=standard_numbered_inline_minutes))

So the DRD1 community is very actively attacking exactly

\[
\rho(\mathbf r,t)
\longrightarrow
\mathbf E(\mathbf r,t),
\]

but the approach I found in RPC/DRD1 material is currently classical:

\[
\text{multigrid},
\quad
\text{FEM},
\quad
\text{BEM/neBEM},
\quad
\text{semi-analytical methods},
\quad
\text{GPU parallelization}.
\]

I did **not** find an RPC/DRD1 presentation using a neural operator to map particle positions directly to the self-consistent electric field.

That makes your ML idea less redundant than I initially expected.

---

# There is ML in DRD1, but for other problems

For example, at the **2026 DRD1 Gaseous Detector Simulation School**, Giulia Giannandrea presented a dense neural network to predict RPC efficiency curves as functions of eco-gas composition. ([indico.cern.ch](https://indico.cern.ch/event/1606443/contributions/7084826/))

At DRD1 2025 there was also CNN work for TPC denoising and track recognition. ([indico.cern.ch](https://indico.cern.ch/event/1489983/timetable/?print=1&view=standard))

But I found nothing in these RPC/DRD1 venues equivalent to

\[
\{(\mathbf x_i,q_i)\}
\overset{\rm NN}{\longrightarrow}
\{\mathbf E(\mathbf x_i)\}.
\]

So a learned electrostatic operator appears, on the basis of this search, to be outside the current mainstream RPC simulation programme.

That does **not** automatically make ML preferable. The electrostatic mapping is linear and has very strong exact classical structure, so multigrid/FMM/BEM may remain the better solution.

---

# The schools are also revealing

The **DRD1 Gaseous Detector Simulation School 2026** explicitly organizes the simulation chain around:

\[
\text{Monte Carlo physics}
\]

\[
\text{FEM electric-field calculation}
\]

\[
\text{Magboltz/LXCat electron transport}
\]

\[
\text{signal induction}
\]

\[
\text{Garfield++ full detector simulation}.
\]

 ([indico.cern.ch](https://indico.cern.ch/event/1606443/program))

That is useful evidence for what the community regards as the current standard methodology.

There is no neural Poisson component in that curriculum.

---

# My revised assessment of our proposed research

The search changes my view in an important way.

I would **not** frame the project as:

> Nobody has ever simulated an RPC avalanche microscopically with self-consistent space charge.

That would be false. RPC2024 demonstrates that it has been done. ([indico.cern.ch](https://indico.cern.ch/event/1354736/contributions/contributions.pdf))

Nor should we initially frame it as:

> Existing fluid RPC models are probably invalid because of kinetic memory.

The RPC2024 comparison provides evidence against such a strong statement. Under at least one set of relevant conditions, PIC/MCC and LFA fluid evolution are fairly close.

Instead, I think the genuinely unresolved question is more precise:

\[
\boxed{
\begin{gathered}
\textbf{During the strongly space-charge-distorted phase of an RPC avalanche,}\\
\textbf{how far does the instantaneous electron energy distribution depart}\\
\textbf{from the stationary swarm distribution associated with the local field,}\\
\textbf{and what observable errors does that produce in the LFA closure?}
\end{gathered}}
\]

That means examining directly

\[
f(\varepsilon,\mathbf r,t)
\]

rather than just

\[
N_e(t)
\]

or

\[
I(t).
\]

Specifically, the cleanest new diagnostic remains the one we discussed:

\[
E_A(t)=E_B(t)
\]

but

\[
E_A(t-\Delta t)\neq E_B(t-\Delta t),
\]

followed by testing whether

\[
f_A(\varepsilon)\neq f_B(\varepsilon)
\]

and consequently

\[
R_{{\rm ion},A}\neq R_{{\rm ion},B}.
\]

**I have not found that test in the RPC, RD51 or DRD1 material I searched.**

That is where I currently see the strongest original physics question.

And computationally, before considering a neural field solver, I would now inspect the **Bošnjaković/Simonović/Dujko AMReX PIC/MCC implementation in detail**. It is extremely close to the simulator you described, and reproducing one of their RPC2024 PIC/MCC-vs-fluid cases would give us an exceptionally strong starting benchmark.
