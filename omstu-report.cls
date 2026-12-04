\NeedsTeXFormat{LaTeX2e}
\ProvidesClass{omstu-report}[2026/12/04 v0.4 OmSTU extension]
% Thin convenience class: all option parsing and selection belong to the core.
\PassOptionsToClass{extension=profiles/omstu-report,profile=asoiu,type=Lab}{core/gost-report}
\DeclareOption*{\PassOptionsToClass{\CurrentOption}{core/gost-report}}
\ProcessOptions*\relax
\LoadClass{core/gost-report}
