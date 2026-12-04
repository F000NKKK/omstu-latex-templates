# Architecture / public API

LaTeX is macro-based rather than a classical object-oriented language. The framework implements inheritance through ordered type/profile declarations and composition through shared page components.

## Layers

1. `core/gost-report.cls`: universal class, semantic commands, typography and cross references.
2. `omstu-report.cls`: extends the core class and provides `type` and `profile` options.
3. Profiles: `omstu` → `asoiu` → `lab-legacy` (last is optional legacy formatting). A child inherits the parent then applies its own overrides.
4. Document types: `Report` → `ExplanatoryNote` → `Thesis`, `Coursework` → `Courseproject`. `Lab`, `Calculation`, `Practice`, `Research` extend `Report`. Type defines page composition; profile defines formatting and institution defaults.
5. Data and content: `ReportSetup` and `content/`. These are the only parts that should change for an ordinary report.

## Minimal entry point

```latex
\documentclass[type=Thesis,profile=asoiu]{omstu-report}
\input{config/metadata}
\OmstuBuild
```

The repository main.tex additionally reads config/document-type.tex so existing export tools remain compatible. For a minimal three-line entry point use the class option instead and omit that input.

## Extension API

```latex
\OmstuDeclareType{MyThesis}{Thesis}{\ReportSetup{kind={Магистерская диссертация}}}
\OmstuUseType{MyThesis}
```

New type declarations contain only overrides; no copied document or title page. The profile declaration has the same parent/override pattern. Select one profile before document start. A selected profile is not dynamically unloaded. Prefer composition to deep chains. Metadata overrides must follow profile/type selection. `OmstuBuild` assembles the entire document from shared content files; alternatively use `begin{document}` and semantic commands for custom composition.

The interface is an early v0.3 API. Strict conformance of every institutional form and visual regression are separate validation tasks.
