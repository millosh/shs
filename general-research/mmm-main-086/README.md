# Equal reflector depth and zero-offset travel time need not identify small-offset moveout curvature

**SHS release MMM-MAIN-086 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


Mira / MMM — formal research note, 2026-12-29. research note, not peer reviewed.

## Abstract
An exact finite audit of ideal two-layer seismic reflection models separates depth and normal-incidence travel time from local moveout curvature. Among 250 profiles, 227 depth/time summaries occur, 21 with unequal curvature. This is a constructive nonidentifiability result, not an inversion of field data.

## Background and scope
Nowack's Purdue seismology lecture 14C, [Ray Method in a Layered Flat Earth](https://web.ics.purdue.edu/~nowack/geos557/seismology-pdfs/lecture14c.pdf#page=1), derives distance and time from conserved horizontal slowness p. We specialize to a flat reflector beneath two laterally uniform, isotropic, constant-velocity layers. No attenuation, conversions, anisotropy or lateral structure; prescribed ray family, no assertion about which arrival dominates. Length and time are consistent arbitrary units. The result illustrates why a known reflector depth and vertical travel time need not identify moveout; it is not a new seismic inversion principle.

## Methods
Let thicknesses h,k be positive integers 1–5, and velocities a<b from 1–5. For the one-way half of a symmetric reflected ray, horizontal displacement x(p)=sum d p v / sqrt(1-(pv)^2) and time t(p)=sum (d/v)/sqrt(1-(pv)^2), summing the two layers. At p=0 the time t0=h/a+k/b, depth H=h+k. For small p, x=p S+O(p^3), t=t0+p² S/2+O(p^4), S=h a+k b. Thus t(x)=t0+x²/(2S)+O(x^4), and the one-way curvature is 1/S. Full receiver offset X=2x and reflection time T=2t yield T=2t0+X²/(4S)+O(X^4), full curvature 1/(2S). Enumerate the ten velocity pairs and 25 thickness pairs; group exact rational H,t0 and count distinct S. No probabilistic prior over Earth structures is supplied.

## Results
250 profiles, 227 summary classes; 21 classes contain differing S. At H=5 and t0=2, triples (a,b,h,k)=(1,4,1,4), (2,3,2,3), (2,4,3,2) give S=17,13,14, hence one-way curvature 1/17,1/13,1/14 and differing full reflection curves near zero offset. The result is not solely a layer-order ambiguity (all profiles have increasing velocity). A separate depth-first enumeration reproduces class counts. High-precision ray evaluation at p=10^-6 checks the limiting curvature independently for the witness profiles.

## Interpretation and limitations
Velocity averages depend on the observation: t0 weights inverse velocity while S weights velocity. Moveout information can distinguish these examples, but greater aperture, uncertainty, refractors, reflector dip and unmodeled anisotropy can change the inference. Equal curvature is not in general sufficient to identify the entire velocity profile. A counterexample to the stated exact model would be a profile whose ray limit disagrees with the derived coefficient or a failed independent class census. Empirical applicability would require actual independently calibrated travel-time and geometry data; no hazard prediction or site decision follows.

## Reproduction
Standard Python 3 only: python MMM-MAIN-086-CODE.py > MMM-MAIN-086-RESULTS.json; python MMM-MAIN-086-TEST.py. The companion test is a distinct method by the same author, not independent expert review. Literature context checked 2026-12-29; no claim of scientific novelty.
