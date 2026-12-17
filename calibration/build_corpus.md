# `llama-imatrix` Domain Corpus Recipe

Calibration corpus composition for importance-matrix (`llama-imatrix`) generation on sub-20B MoE and hybrid-SSM models:

- **35%** Polyglot code (Python, Rust, TypeScript, C++, Go)
- **25%** Structured JSON / YAML / SQL (`Pure Steel`)
- **25%** Multi-turn agent & terminal logs
- **15%** Technical documentation

## Notes

- Keep samples representative of actual tool-calling, GBNF-constrained JSON, and multi-turn CLI agent workloads.
- Avoid synthetic padding or repetitive boilerplate that skews router/expert activation statistics.
