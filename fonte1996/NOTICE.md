# Scientific attribution and provenance

## Original scientific model: Paulo Fonte (1996)

The cylindrical hydrodynamic avalanche and breakdown model on which the `fonte1996/` module is founded is the scientific creation of Paulo Fonte. He is explicitly credited as the originator of the model. This research starts from his published work and develops independent numerical implementations, diagnostics and extensions of that foundation.

**Primary reference:** P. Fonte, *A Model of Breakdown in Parallel-Plate Detectors*, IEEE Transactions on Nuclear Science **43**(3), 2135–2140 (1996). DOI: [10.1109/23.502307](https://doi.org/10.1109/23.502307).

The cylindrical approximation, longitudinal electron and ion transport, self-consistent space-charge calculation, electrode image-charge treatment and photoionization framework in the baseline reconstruction are derived from that publication. The Python source in this repository is an independent reconstruction from the published description, not a copy of Fonte's original simulator or a representation that he authored, reviewed or endorsed these Python files. The finite-volume discretization, approximate gas-law parameters, FFT acceleration, orchestration, diagnostics, fits and subsequent investigations are reconstruction and extension work; their limitations are documented separately.

## Citation and preservation of credit

Research reports, figures and publications using or extending this model should cite Fonte (1996) and distinguish the original model from later numerical or scientific additions. Preserve this attribution when redistributing or extending the implementation. A BibTeX entry is supplied in [CITATION.bib](CITATION.bib).

## Licensing status

This notice records scientific credit and provenance. It is not a software license or a claim to ownership of Fonte's original code, the published article, or any third-party material. No original source code or permission to redistribute it has been established here. Copyright and applicable rights in the publication remain with their respective holders. Any software license for the independently written repository code must be selected by the appropriate rights holders separately; this notice grants no additional permissions.
