# A strict magnetic p-Laplacian bound on the plane

[![Partial Lean verification](https://github.com/DannyExperiments/strict-magnetic-p-laplacian/actions/workflows/lean.yml/badge.svg)](https://github.com/DannyExperiments/strict-magnetic-p-laplacian/actions/workflows/lean.yml) [![PDF build](https://github.com/DannyExperiments/strict-magnetic-p-laplacian/actions/workflows/pdf.yml/badge.svg)](https://github.com/DannyExperiments/strict-magnetic-p-laplacian/actions/workflows/pdf.yml) [![Repository verification](https://github.com/DannyExperiments/strict-magnetic-p-laplacian/actions/workflows/verify.yml/badge.svg)](https://github.com/DannyExperiments/strict-magnetic-p-laplacian/actions/workflows/verify.yml) [![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24719974-blue)](https://doi.org/10.5281/zenodo.24719974)

For a nonzero constant magnetic field and $p>2$, the plane's magnetic $p$-Laplacian infimum strictly exceeds the published nonlinear Landau coefficient $(2/p)^{p/2}|B|^{p/2}$. A local positive defect on a square transfers to every square by magnetic translation.

[Paper](paper/main.pdf) · [Proof](proof/PROOF.md) · [Original question](https://arxiv.org/pdf/2609.37313v1#page=25) · [Literature review](audits/LITERATURE.md)

## Illustrated example

![Animated mathematical illustration](figures/guide.gif)

[Interactive guide](figures/guide.html)

The green outline marks a unit square. A positive lower bound on the defect inside it transfers to adjacent squares by magnetic translation. The disk marks an interior region where the local limiting function is nonzero.

## Verification

Lean checks the vanishing Hessian component deduction in the Bochner contradiction, over the integers. [Reproducibility](REPRODUCIBILITY.md) · [Evidence](CLAIMS_EVIDENCE_MATRIX.md) · [Status](STATUS.md)
