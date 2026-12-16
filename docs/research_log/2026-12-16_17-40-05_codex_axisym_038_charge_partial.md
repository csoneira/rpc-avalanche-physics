# AXISYM-038 charge verification — execution record

Created: 2026-12-16T17:40:05+02:00 (Europe/Bucharest).

## Request and synchronization

The user asked Codex to continue AXISYM-038. Fetched Sequence 76 READY, owner CODEX, based on `465bf23f36799d79221aacb95de10ad9d6249eb7`. The clean principal checkout fast-forwarded to `de70f1d529b6c3cf9617e7f49dc4db1174b09588`; `origin/test` remained `a61ef06934a28258513746d2131ecce25281f83f` and `origin/main` remained `821087811e8ba9247712fbac53985287dea85b49`.

The only current source change beyond accepted numerical candidate `51a5be9f1367e2630f169100c7e47a221b17c68b` was the explicitly authorized phase wrapper. Guard and focused-test hashes remain `daa50632be720fe52ebf035071958b6c27c9c975cabd98700f0f091deecd0ceb` and `ddc014cd711d8f2dd088fb82a15835bce76b7bacefda776b4f665999e59e8eaf`; wrapper hash is `4b253fc0cf555a7ecb40130630507dfac4260d9c3db1caf8a373af5c5888a4da`. `bash -n` passed. Shell-only invalid segment arguments 0 and 6 each exited 20 before cgroup access.

All external artifacts are in `$HOME/.local/state/rpc-avalanche-physics/axisym-evidence/AXISYM-038-20261216T173633/`. The store path was resolved from the immutable AXISYM-037 receipt. Before analysis it contained exactly frames 0 and 1, with steps 4,115/4,177 at 35/35.5 ns, no terminal record and an available writer lock. Receipt, plan, frames and payloads matched pinned hashes; no NPZ was loaded outside the protected scope.

## Protected charge-only analysis

Preflight at `2026-12-16T17:36:33+02:00`: MemAvailable 2,897,132 KiB; SwapFree 380 KiB (advisory); PSI avg10 some/full 0.00%/0.00%; disk free 5,591 MiB; no current-boot OOM entries. Scope `rpc-axisym038-charge35-20261216T173658-22660.scope` verified `memory.max=536870912`, `memory.swap.max=0`. Both in-scope resource gates passed. The direct-argv helper ran phase `analyze`, segments 0, and exited 0 in 1.00 s; peak RSS 77,136 KiB; cgroup peak 87,728,128 bytes; all memory.events counters unchanged at zero. No new warning was emitted. Post snapshot at 17:36:59+02:00: MemAvailable 2,697,892 KiB; PSI 0.00/0.00%; disk free 5,567 MiB.

Analysis report SHA-256: `811702deb5b9253e9c6efe2f2db29da98e66e491bebd8da75108051517f4c697`. It contains 72 unique half-ns rows from 0 to 35.5 ns, with the 35 ns seam once; `horizon_complete=false` and `reference_collection_verified=false`. JSON-only verification confirmed finite species counts, seven charge terms, three finite nonnegative cumulative loss components, monotone losses, suffix residuals below 1e-10, and exact before/after hashes for all six existing artifacts. Store inventory was unchanged.

| Quantity | 35 ns | 35.5 ns | Change |
| --- | ---: | ---: | ---: |
| N | 93,564,539.4721 | 91,408,282.6889 | — |
| Npositive | 145,960,120.1136 | 151,643,184.3820 | — |
| Nnegative | 20,098,383.5399 | 21,985,084.2104 | — |
| Qe accumulated (pC) | 1.3404247890 | 1.4635139208 | +0.1230891317 |
| Qe remaining (pC) | 1.1225888428 | 1.0717349261 | -0.0508539168 |
| Qe projected (pC) | 2.4630136319 | 2.5352488469 | +0.0722352150 |
| Qpositive projected (pC) | 20.4306947962 | 21.2443089841 | +0.8136141879 |
| Qnegative projected (pC) | 0.4916809661 | 0.5163588412 | +0.0246778752 |
| Qi projected (pC) | 20.9223757623 | 21.7606678254 | +0.8382920631 |
| Qtotal projected (pC) | 23.3853893942 | 24.2959166722 | +0.9105272780 |

Cumulative loss components (electron counts) at 35 ns: `[1.1373149227606415e-11, 32297197.101589598, 1.1527719188959521e-20]`; at 35.5 ns: `[1.1373149227606415e-11, 38249817.48268559, 2.242584144651212e-20]`. At 35.5 ns the relative charge/moment/eventual residuals were `9.826462860547153e-17`, `7.369847145410364e-17`, and `0.0`. Remaining/accumulated electron-charge ratios were 0.83749 at 35 ns and 0.73230 at 35.5 ns. N/sample-prefix-peak ratio was 0.96786. The 35–35.5 ns interval contributed common observed-endpoint fractions from 0.02849 (Qe projected) to 0.04779 (Qnegative projected); full values are in `charge35-verification.json`. Ionic terms are conditional projections, not measured current; interval changes are not causal attribution. Collection remains unstable/unverified.

Two initial standalone JSON verifiers stopped before completion (one assumed residual fields on every historical row; one assumed the import receipt was inside the new job directory). Both errors are recorded in `charge35-verification-error.txt`; corrected read-only verification passed. No data was modified by either verifier.

## Stop and publication

No second import or tests ran. The five-interval batch and final analysis were not started because the packet review/stop time budget had been reached. The known PCHIP warning from the prior interval remains for review. No further scientific phase is claimed. This record and Sequence 77 handover are the only repository changes. Validate against previous Sequence 76 and expected parent `de70f1d529b6c3cf9617e7f49dc4db1174b09588`; publish non-forced and verify remote presence and unchanged test/main.
