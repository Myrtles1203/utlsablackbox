> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/public_benchmark/confirmation_statistics/runtime/README.md`；源文件SHA-256：`8ff04353337f9eb1b309e37153eb51a981dfc71ff557c24d7376eca0c882843e`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Isolated R reference runtime

The machine had no R executable. Ubuntu Focal package archives were downloaded
with `apt-get download` into this owned directory, then unpacked with
`dpkg-deb -x <archive.deb> local`. No sudo/system installation was used.
Versions, repository archive paths and checksum verification are recorded in
`../reference/provenance.json`.

Required executed packages: r-base-core 3.6.3-2; r-cran-sandwich 2.5-1-2;
r-cran-zoo 1.8-7-2; r-cran-lattice 0.20-40-1. lifecycle, rlang and glue were
also unpacked during dependency preparation, but are not loaded on the
validated reference path. The original author functions are sourced directly;
the full clubSandwich package was not installed or rebuilt.

Ubuntu's unpacked `local/usr/lib/R/etc` uses absolute `/etc/R` symlinks.
Only those links in this private tree were replaced with copies of the matching
`local/etc/R/{Makeconf,Renviron.site,Rprofile.site,ldpaths,repositories}`;
`Renviron` was copied from `local/etc/R/Renviron.ucf`.
`run_reference.py` explicitly sets R_HOME, R_SHARE_DIR, R_INCLUDE_DIR,
R_DOC_DIR, LD_LIBRARY_PATH, R_LIBS_SITE and R_DEFAULT_PACKAGES, and invokes
`local/usr/lib/R/bin/exec/R --vanilla --slave`. It never changes the caller's
environment or the global installation. System BLAS/LAPACK/shared libraries
are still dependencies; see each fixture's reference_session.txt.

The main analysis needs Python/NumPy/SciPy only and does not require R.
Independent numerical validation requires this reference runtime and fails
explicitly if unavailable. Avoid interpreting old R as a current package/API
recommendation; it is an isolated reproducibility tool for these base lm and
sandwich calculations.
