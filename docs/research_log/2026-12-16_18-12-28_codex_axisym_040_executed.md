# AXISYM-040 five-interval continuation and charge analysis — execution record

Created: 2026-12-16T18:12:28+02:00 (Europe/Bucharest).

## Request and synchronization

The user asked Codex to continue AXISYM-040. Fetched Sequence 80 READY, owner CODEX, based on `cbea8bb184b1e286d2aca254cca934e32af77a67`. The principal checkout was clean and fast-forwarded to `8c68cf52239b21f3caaaeede77c3e26689414484`; test stayed `a61ef06934a28258513746d2131ecce25281f83f`, main stayed `821087811e8ba9247712fbac53985287dea85b49`.

No source changed. SHA-256 identities: guard `daa50632be720fe52ebf035071958b6c27c9c975cabd98700f0f091deecd0ceb`; phase helper `4b253fc0cf555a7ecb40130630507dfac4260d9c3db1caf8a373af5c5888a4da`; solver driver `35840ee97e54c77bf0f2781773fadee892ff8b4bf4104937c9985398313b57a1`; charge-budget analyzer `4d79d6b307462c091fe5d739c0bc3ef690f1181f28a91092f117c0fae699c998`; source identities remain `axisymmetric.py` `31eabe568856e7b6faf195ce4fced3d025804651068f14fbec281e3bc1966a83`, `modern_transport.py` `6be36ab83f0ef1435d9c06b5f86cf92a6b1b193b4bc8f400b6085192c3d6ade2`, transport CSV `2831167f3d125369629be32e916399b54d38e8cd81a97957fd8f6825c9ecba31`, transport JSON `5b666f8e026d221bf75bee21e0152489b590f4780bb8f4d7afc9a50e9a32e153`.

All external logs/reports are under `$HOME/.local/state/rpc-avalanche-physics/axisym-evidence/AXISYM-040-20261216T180739/`; raw NPZ payloads remain outside Git. Existing receipt/plan/frame0/frame1 and their payloads matched pinned hashes before execution. The accepted 35.5 ns report hash remained `811702deb5b9253e9c6efe2f2db29da98e66e491bebd8da75108051517f4c697`.

## Five-interval batch to 38 ns

Preflight at `2026-12-16T18:07:39+02:00`: MemAvailable 2,098,852 KiB; SwapFree 1,612 KiB (advisory); PSI avg10 some/full 0.06%/0.02%; disk free 5,522 MiB; boot ID `577dddc7-b5ba-41b8-b271-cc941766d436`; no current-boot OOM entries; existing store lock available and no active worker. All admission gates passed without a wait/recheck.

Scope `rpc-axisym040-advance-20261216T180801-25050.scope` verified memory.max 536,870,912 and memory.swap.max 0; before/after in-scope gates passed. The one authorized `advance ... 5` invocation exited 0 in 13.58 s. Peak RSS was 87,240 KiB; cgroup peak 112,734,208 bytes; all memory.events counters remained zero. Post snapshot at 18:08:15+02:00: MemAvailable 2,299,248 KiB, PSI avg10 some/full 0.00%/0.00%, disk 5,514 MiB.

The report hash is `fa955d41ee8327b8ea49d30308cfc7c5943f88e5f1761e1c10fc9a07e435829c`. It returned `status=paused`, `index=6`, cumulative steps 4,496 at 38 ns. Seven contiguous records cover indices 0–6 at 35, 35.5, 36, 36.5, 37, 37.5, and 38 ns; cumulative steps are 4,115, 4,177, 4,240, 4,303, 4,367, 4,431, 4,496. No terminal record. Every frame record/payload digest verified. The unchanged plan is `faddef0826bb23248ea4e934900c32c51ff3b2d58a8a8f7b09908f7df4dac6af`; all 16 preexisting receipt/plan/frame/payload artifacts remained byte-for-byte unchanged.

The only warning was the previously accepted SciPy warning, identical category/message/location: SciPy 1.14.1 `_cubic.py:313`, `RuntimeWarning: overflow encountered in divide` (`whmean = (w1/mk[:-1] + w2/mk[1:]) / (w1 + w2)`). Full stderr is preserved. No other warning was present.

## Conditional charge-only analysis

Fresh pre-analysis snapshot at `2026-12-16T18:09:10+02:00`: MemAvailable 2,561,684 KiB; SwapFree 3,748 KiB (advisory); PSI avg10 some/full 0.00%/0.00%; disk free 5,511 MiB; writer lock available. Scope `rpc-axisym040-charge38-20261216T180927-25429.scope` verified the same 512 MiB/zero-swap limits; both gates passed. Analysis exited 0 in 1.31 s, peak RSS 78,384 KiB, cgroup peak 91,226,112 bytes, all memory events zero, no new warning. Post snapshot at 18:09:28+02:00: MemAvailable 2,454,912 KiB, PSI 0.00/0.00%, disk free 5,511 MiB.

Charge report SHA-256: `9bfb727f347e0b0388ead7740896c0cad1135596327ba3de2d3ad568364b0097`. JSON/streaming verification passed: 77 unique half-ns rows from 0 to 38 ns; original 35 ns seam once; endpoint 38 ns; `horizon_complete=false`; `reference_collection_verified=false`; suffix plan and all seven records match. Counts, seven charge terms, losses, charge identities and all suffix residuals are finite/valid; cumulative loss components are monotone. All 16 checkpoint artifacts match their pre-analysis hashes. Analysis source hash: `4d79d6b307462c091fe5d739c0bc3ef690f1181f28a91092f117c0fae699c998`.

Scalar history (`pC` charge order: Qe accumulated / Qe remaining / Qe projected / Qpositive / Qnegative / Qi / Qtotal; losses are the three cumulative electron-loss components):

- 35 ns, 4115 steps: N/N+/N−=93564539.5/145960120/20098383.5; Qe_acc/Qe_rem/Qe_proj/Q+/Q−/Qi/Qtotal pC=1.34042479/1.12258884/2.46301363/20.4306948/0.491680966/20.9223758/23.3853894; cumulative losses=1.13731492e-11/32297197.1/1.15277192e-20; charge/moment/eventual residuals=5.1e-17/4.47e-17/2.04e-16.
- 35.5 ns, 4177 steps: N/N+/N−=91408282.7/151643184/21985084.2; Qe_acc/Qe_rem/Qe_proj/Q+/Q−/Qi/Qtotal pC=1.46351392/1.07173493/2.53524885/21.244309/0.516358841/21.7606678/24.2959167; cumulative losses=1.13731492e-11/38249817.5/2.24258414e-20; charge/moment/eventual residuals=9.83e-17/7.37e-17/0.
- 36 ns, 4240 steps: N/N+/N−=88374738.3/155627444/23707218.4; Qe_acc/Qe_rem/Qe_proj/Q+/Q−/Qi/Qtotal pC=1.57556132/1.01216717/2.58772849/21.8075886/0.538948334/22.346537/24.9342654; cumulative losses=1.13731492e-11/43545487.4/4.29092595e-20; charge/moment/eventual residuals=4.79e-17/5.98e-17/0.
- 36.5 ns, 4303 steps: N/N+/N−=84797707/158319595/25256493.4; Qe_acc/Qe_rem/Qe_proj/Q+/Q−/Qi/Qtotal pC=1.67619441/0.94630695/2.62250136/22.1838735/0.559220663/22.7430942/25.3655955; cumulative losses=1.13731492e-11/48265394.4/8.08731438e-20; charge/moment/eventual residuals=4.71e-17/5.88e-17/0.
- 37 ns, 4367 steps: N/N+/N−=80977666.9/160070577/26631139.9; Qe_acc/Qe_rem/Qe_proj/Q+/Q−/Qi/Qtotal pC=1.76541625/0.877673704/2.64308996/22.4259655/0.577078271/23.0030438/25.6461338; cumulative losses=1.13731492e-11/52461769.7/1.50352416e-19; charge/moment/eventual residuals=0/8.15e-17/0.
- 37.5 ns, 4431 steps: N/N+/N−=77169579.1/161175618/27835297.3; Qe_acc/Qe_rem/Qe_proj/Q+/Q−/Qi/Qtotal pC=1.84357028/0.80991149/2.65348177/22.5771474/0.592551777/23.1696992/25.823181; cumulative losses=1.13731492e-11/56170741.9/2.75923853e-19; charge/moment/eventual residuals=4.62e-17/3.47e-17/0.
- 38 ns, 4496 steps: N/N+/N−=73564569.4/161861871/28877681.7; Qe_acc/Qe_rem/Qe_proj/Q+/Q−/Qi/Qtotal pC=1.91125984/0.745991648/2.65725149/22.6701063/0.605772976/23.2758793/25.9331308; cumulative losses=1.13731492e-11/59419620.2/4.99539707e-19; charge/moment/eventual residuals=4.6e-17/0/0.

From 35 to 38 ns, absolute charge changes in that order are `[0.5708350490353902, -0.37659719531757074, 0.19423785371781932, 2.239411552446118, 0.11409201027529398, 2.3535035627214143, 2.5477414164392336]` pC. The common observed-endpoint fractions for the 35–38 ns interval are `[0.2986695150816251, -0.5048376049332208, 0.07309768466836299, 0.0987825837521819, 0.18834120162746118, 0.10111341700390207, 0.09824278484025602]` in the same order. Ratios: N(38 ns)/sampled prefix peak N = 0.77892204; Qe remaining/Qe accumulated at 38 ns = 0.39031409. Across suffix rows, maximum absolute charge/moment/eventual residuals are `9.83e-17`, `8.15e-17`, and `2.04e-16`. Collection remains unstable: `collection_stable=false`, no qualifying time, no persistent suffix. Ionic signals are conditional projections, not measured current; temporal increments/fractions are not causal attribution. No full-collection or experimental validation claim is made.

## Publication

Both authorized phases completed. This report and Sequence 81 handover are the only repository changes; no next phase is authorized. The shared checker must pass using previous Sequence 80 and expected parent `8c68cf52239b21f3caaaeede77c3e26689414484`, then push non-forced and verify remote presence and unchanged test/main.
