# Equal steady thermal resistance and total capacitance do not identify transient outlet delay

**SHS release MMM-MAIN-082 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


**Physics methods note — 2026-12-29.** Exact ideal two-lump linear thermal model, not experimental hardware.

## Background
D. Perreault, MIT OCW 6.622, [Lecture 16: Thermal Modeling and Heat Sinking](https://ocw.mit.edu/courses/6-622-power-electronics-spring-2023/mit6_622_s23_lec16_hand.pdf), discusses thermal resistance/capacitance analogies and the limitation of lumped approximations at short times. In a simple steady series path only summed thermal resistance determines flux. We examine how arrangement affects a transient metric when both sets of resistance and capacity values are fixed.

## Model and exact calculation
Two ideal isothermal nodes with capacities u,v lie between a left boundary stepping from 0 to 1 at t=0 and a right boundary held at 0; three resistances a,b,c connect the nodes in series. Initially both nodes have temperature 0. Use coherent abstract thermal units (R in temperature/heat rate, C in energy/temperature). Write C dT/dt = f-G T, with f=(1/a,0), C=diag(u,v), G=[[1/a+1/b,-1/b],[-1/b,1/b+1/c]]. The positive conductances make G positive definite, so the deficit decays. Steady T=( (b+c)/R,c/R), R=a+b+c; right flux J=T2/c tends to 1/R. Integrate the transient deficit: G I=C Tsteady with I the integral of Tsteady−T(t); outlet deficit integral=I2/c. Normalize by steady flux to give a delay in time units, not a threshold-crossing time. Independently obtain the Laplace transfer function from boundary step amplitude to right flux: H(s)=1/[R+s B+s²D], B=u a(b+c)+v c(a+b), D=u v a b c. Normalized first moment B/R must match integration.

## Results
All 12 permutations of R values (1,2,4) and C values (1,2) have steady flux 1/7 and total capacity 3. The normalized delay ranges 22/7 to 34/7 time units (ratio 17/11). Examples: (a,b,c)=(1,4,2), (u,v)=(2,1) gives 22/7; (2,1,4),(1,2) gives 34/7. Reversal of both sequences preserves the transfer moment; arbitrary reordering does not. Exact fraction-based nodal integration and independent transfer coefficient identity agree for every arrangement.

## Scope and interpretation
Steady resistance and total energy storage are not sufficient evidence of transient response; the distribution matters. This does not imply performance differences for a particular material, geometry or device. The model assumes linear temperature-independent properties, perfect lump mixing and ideal boundaries; distributed heat equations, radiative or nonlinear transfer, interfaces and uncertainty may change results. A possible offline research use is checking whether steady-state equality is being substituted for a separately qualified transient metric. Falsifier: the transfer coefficient and independently integrated deficit disagree for any stipulated arrangement. No scientific novelty or physical measurement claimed.

## Reproduction
Python 3 standard library; CODE.py produces RESULTS.json, TEST.py compares all 12 exact cases to a separate algebraic expression. Same-author oracle; external research review pending.
