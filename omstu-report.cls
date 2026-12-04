\NeedsTeXFormat{LaTeX2e}
\ProvidesClass{omstu-report}[2026/12/04 v0.3 Academic reports]
\RequirePackage{kvoptions}
\SetupKeyvalOptions{family=omstuclass,prefix=omstuclass@}
\DeclareStringOption[Lab]{type}
\DeclareStringOption[asoiu]{profile}
\DeclareDefaultOption{\PassOptionsToClass{\CurrentOption}{core/gost-report}}
\ProcessKeyvalOptions*
\LoadClass{core/gost-report}
\RequirePackage{profiles/omstu-report}
\edef\OmstuSelectedProfile{\omstuclass@profile}
\ifcsname OmstuProfile@\OmstuSelectedProfile\endcsname
  \csname OmstuProfile@\OmstuSelectedProfile\endcsname
\else
  \ClassError{omstu-report}{Unknown profile \OmstuSelectedProfile}{Use omstu, asoiu, or lab-legacy.}
\fi
\expandafter\OmstuUseType\expandafter{\omstuclass@type}
