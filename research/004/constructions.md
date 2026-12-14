[Main notebook](notes.md) · [Session report](README.md) · [PDF](report.pdf)

# Attempts to construct a counterexample

*Working argument for #004. No independent proof review or claim of priority.*

## Exact target for finite constructions

Write |x|_q for distance to qℤ, and ‖x‖ for distance to ℤ. For any positive c and integer N, a cyclic certificate consists of integers A,B and q≥2 with

  n |nA|_q |nB|_q ≥ c q²   for all 1≤n≤N.

Unbounded N with fixed c suffice by sequential compactness of [0,1]² for the points ((A mod q)/q,(B mod q)/q). For each fixed n, the inequality passes to the limit by continuity. Conversely a counterexample gives some uniform c>0 for all integers n≥1, since any zero value gives a rational coordinate, hence infinitely many zeros. With q>N²/c, nearest rounding A,B of the coordinates multiplied by q changes n‖nα‖‖nβ‖ by at most n²/(2q), by the Lipschitz bound and both factors ≤1/2. This gives certificates with c/2. Primality, coprimality, N≈q and compatible successive choices are unnecessary.

By contrast, Q times a common lower bound for products at n≤Q yields only a lower bound proportional to n/Q. A positive limsup under that normalization, as in Schleischitz [arXiv 2603.12611](https://arxiv.org/abs/2603.12611) Theorem 1.1, cannot be passed to the limit for fixed n.

## Checking nested alternating denominators

For D_j dividing D_{j+1}, D_{j+1}≥2D_j, put α and β equal to the sums of 1/D_j over the two parities. At n=D_j the product is at most 4D_j³/(D_{j+1}D_{j+2}), by discarding integral terms and bounding each tail geometrically. Therefore D_{j+2}≳D_j² together with D_{j+1}/D_j→∞ rules out this construction. In particular this rules out removing the shifts from Moshchevitin's [arXiv 2612.15829](https://arxiv.org/abs/2612.15829) Theorem 1, which uses D_j=b^{j!}. The affine shift is essential there.

## A limitation of transferring cubic norms directly

For fixed A,B,q the cyclic lattice Λ={ (n,x,y)∈ℤ³ : x≡An, y≡Bn mod q } has covolume q². A single comparison to an anisotropic cubic product would work if a linear map T gives |∏(Tw)_i|≥d q² on Λ∖{0} and approximates each coordinate at all relevant scales. Specifically one can demand, for every 1≤s≤N, that the first coordinate be O(s) on the box |n|≤s, |x|,|y|≤q, and that the second be O(q/s) on |n|≤s, |x|≤q/s, |y|≤q, and the third symmetrically. At w=(0,q,0), a lattice point excluded from Littlewood's target but included in the norm inequality, these upper bounds give |(Tw)_1|≲1, |(Tw)_2|≲q, |(Tw)_3|≲q/N. Hence d≲1/N. A single norm comparison with these uniform box bounds fails even when N grows arbitrarily slowly. This does not exclude using different norms at different scales or a certificate respecting the rational axes.

## Varying integral cubic norm certificates at comparable scales

A more flexible construction attempts a different cubic norm for each s, with integer s unrestricted. Fix a totally real cubic field K and order the embeddings σ₀,σ₁,σ₂. Fix C≥1, α,β. One would like nonzero algebraic integers A,B and an algebraic integer W in K, independent over ℚ, such that
```
|σ_i(A)| ≤ C·(s,1,1/s)_i,
|σ_i(B)| ≤ C·(s,1/s,1)_i,
|σ_i(W)−α σ_i(A)−β σ_i(B)| ≤ C·(1,1/s²,1/s²)_i.       (∗)
```
These are the scales for comparing the three factors of N(nW−pA−qB) to n, e=nα−p, f=nβ−q for s/2≤n≤s. In fact (∗) would suffice for a badly approximable pair with n‖nα‖ and n‖nβ‖ ≥d>0. For nearest p,q the three factors are O_C(s), O_{C,d}(|e|), O_{C,d}(|f|), while the absolute norm is a nonzero integer. If such certificates existed with fixed C at every dyadic s, the lower bound on n|ef| would be uniform.

Obstruction. For fixed K and C the scales admitting (∗) cannot include arbitrarily large pairs with ratios within any fixed compact interval [R,S], when R is sufficiently large in terms of K,C. This holds without assuming bad approximability. The same obstruction applies to finitely many fields.

Proof. The first two bounds and the nonzero integer norms imply two-sided comparability for all their entries and |N(A)|≤C³. Thus, for D the least common multiple of the integers 1 through ⌊C³⌋, the elements V=DB/A and Z=DW/A belong to the ring of integers. Their ordered embedding vectors satisfy
```
|σ(V)| ≍ (1,1/s,s) coordinatewise,
|σ(Z)−Dα(1,1,1)−βσ(V)| ≲ (1/s,1/s²,1/s).
```
Fix an integral basis 1,ω,ν and write V=v+pω+qν, Z=z+rω+tν. The last two coordinates P=(p,q)ᵀ and T=(r,t)ᵀ satisfy |P|≍s, |T−βP|≲1/s. Indeed, the last two entries of the final column of the inverse embedding matrix form a vector g such that P=σ₂(V)g+O(1). The ratio of the two entries of g has degree three. To see this, the inverse embedding matrix has rows (σ_i(b*))_{i=0}² for the corresponding trace-dual basis elements b*. The two relevant entries are nonzero and their ratio cannot be rational, by independence of the dual basis. A cubic field has no intermediate quadratic subfield.

The integer matrix M=[P,T] has nonzero determinant by independence of 1,V,Z. Its determinant is bounded by the size estimates. For scales s≤s'≤S s satisfying (∗), U=M' M⁻¹ has bounded rational denominators and entries O(S), since one can replace T,T' by T−βP,T'−βP' simultaneously in the product. If an unbounded sequence of such pairs existed, a subsequence would have constant U. Passing to the projective limit in P'=UP shows Ug is parallel to g. A nonscalar rational 2×2 matrix has only fixed projective slopes satisfying a nontrivial polynomial of degree ≤2, so U must be scalar. Its scalar then has bounded absolute value independent of S, by the determinant bound. This contradicts |P'|/|P| ≳ s'/s if R is sufficiently large. With finitely many fields, take a fixed large geometric progression of dyadic scales longer than the list of fields and use pigeonholing.

In fact the ratio of two such scales satisfies either s'/s ≪1 or s'/s ≳ s^{1/3}. Clearing denominators in U with a bounded factor gives an integer matrix U₀ of size O(s'/s). If nonscalar, the nonzero algebraic number det(g,U₀g) is bounded below by a constant times (s'/s)^{-2}, using its two other conjugates and the fixed denominators of g. Since P=σ₂(V)g+O(1), P'=σ₂(V')g+O(1) and U₀P is a bounded scalar multiple of P', the same determinant is O((s'/s)/s). Comparing gives the claim.

This is an obstruction for this particular comparison, not a necessity theorem for arbitrary counterexamples. The multiplication step V=DB/A uses a fixed number field, hence does not extend directly to an arbitrary compact family of admissible lattices.

## Mixed integer Hankel construction

Consider integer streams a_i,b_i (i≥0), the two formal Laurent series with coefficients a_i,b_i at x^{-i-1}, and
D_{m,n}=det[(a_{i+j})_{0≤i<m}; (b_{i+j})_{0≤i<n}], with j=0,…,m+n−1. If D_{m,n}≠0, let P_{m,n} be the unique monic polynomial of degree m+n annihilated by those m+n moment functionals. Write t_{m,n} for its subleading coefficient, with t_{0,0}=0. The proposed homogeneous real construction would evaluate the cleared denominators D_{m,n}P_{m,n} and associated numerators at a fixed integer x=B≥2. It needs actual uniform bounds on the resulting real approximation bases. Bounded formal determinants alone would not ensure this. The strongest unimodular pattern already fails by determinant total degree five.

Here is the recurrence used to test the pattern. With u=(m,n), e₁=(1,0), e₂=(0,1), and 0 as default when a lower index is negative, set
```
A_u=D_{u+e₁} D_{u−e₁}/D_u², C_u=D_{u+e₂} D_{u−e₂}/D_u²,
δ_u=t_{u+e₁}−t_{u+e₂}=D_{u+e₁+e₂}D_u/(D_{u+e₁} D_{u+e₂}).
```
If the relevant D are nonzero then P_{u+e₁}−P_{u+e₂}=δ_u P_u by shared orthogonality. Applying the moment functional a_m gives the determinant ratio. Writing b_u=t_u−t_{u+e₁}, d_u=t_u−t_{u+e₂}, the nearest-neighbour recurrences are
```
P_{u+e₁}=(x−b_u)P_u−A_u P_{u−e₁}−C_u P_{u−e₂},
P_{u+e₂}=(x−d_u)P_u−A_u P_{u−e₁}−C_u P_{u−e₂}.
```
Indeed the moment rows through m−2 and n−2 vanish automatically, and the remaining rows a_{m−1},b_{n−1} give the two displayed ratios via Cramer's rule. Comparing the two recurrences for P_{u+e₁+e₂} gives
```
t_{u+e₁+e₂}=t_{u+e₁}+t_{u+e₂}−t_u−[(A+C)_{u+e₂}−(A+C)_{u+e₁}]/δ_u.
```

If all D with m+n≤5 were odd, reduction modulo two and translation of x allow t_{1,0}=0 and t_{0,1}=1. In this calculation δ_u=1 whenever |u|≤2. The one-step differences along shells through total degree 3 are also 1 because |u|≤2 in that statement. Then t_{1,1}=1, t_{2,0}=t_{0,2}=0, t_{2,1}=0, t_{1,2}=1, t_{3,0}=1. Thus t_{3,1}=0 and t_{2,2}=0. Their difference would make D_{3,2}=0 modulo two. So this argument rules out odd D *through total degree five*, by failure of the required difference on shell four. It does not by itself rule out having odd determinants through degree four.

The scripts [unimodular.py](unimodular.py) and [bounded_hankel.py](bounded_hankel.py) enumerate the stronger absolute constraints by the same recurrence with the necessary integrality D_u t_u∈ℤ. A state of length k+1 stores t,D on shell k, and the next mixed determinants on shell k+1 are already forced by the first displayed ratio. Trial choices of the two new axial determinants on shell k+1 and the two determinants adjacent to the axes on shell k+2 complete the shell. Thus the absence of a possible state k implies failure through determinant degree k+1, not necessarily through degree k. With M=1 the counts for k=1,2,3 in bounded_hankel.py were 1,16,144, with none at k=4. With M=2 counts for k=1 through 11 were 6,896,25368,156944,364508,360308,159844,38224,4376,304,64, with none at k=12. The initial symmetries used are signs of the streams, swapping the streams, x→−x, and integral translation of x. The direct check below uses a separate algorithm.

Direct mod-two check. Since D₁₀=D₀₁=D₁₁=1 in this field, we may swap the two streams to start a=(1,0), b=(1,1). The successive tests D₂₀,D₀₂,D₂₁,D₁₂,D₃₀,D₀₃,D₃₁,D₁₃,D₄₀,D₀₄ each fix one new entry, because the coefficient of the last entry in the relevant stream is a previously tested determinant. They force a=(1,0,1,0,0,1,0), b=(1,1,0,0,1,0,0). Directly D₃₂=D₂₃=0.

Independent direct search. Run `python3 direct_hankel.py 2 13` using [direct_hankel.py](direct_hankel.py). This computes signed determinants by fraction-free Bareiss elimination without Padé recurrences. Changing the signs of individual streams, swapping the streams, replacing x by −x, and translating x by an integer act by triangular row and column transformations of determinant ±1 on the mixed moment matrices. Thus one may assume 1≤a₀≤b₀≤M, D₁₁>0, 0≤a₁<a₀. All choices of D₁₁ in {1,…,M} determine b₁ by a₀b₁−a₁b₀=D₁₁. Retain integral b₁. Determinants D₂₀,D₀₂ fix the next two entries. Thereafter for streams through index 2k−2, D_{k,1},D_{1,k} control the new entries at 2k−1, and D_{k+1,0},D_{0,k+1} control those at 2k. Each new entry occurs once, with nonzero cofactor up to sign an already tested determinant. All options in {±1,±2} are examined. Interior determinant failures are pruned as soon as the required entries are available. For k=2 through k=11 the numbers of prefixes entering the next search step (shell k and interior of shell k+1 valid) were 56,1221,9259,25030,26444,12105,2914,275,18,4, and none at k=12. Therefore no two integer moment streams have 1≤|D_{m,n}|≤2 throughout m+n≤13. This is purely a limitation of that construction.

### Reproduction

Run in this directory using Python 3.10 or later. Each program prints counts of surviving prefixes. The two methods apply different filters and their intermediate counts need not match.

```sh
python3 bounded_hankel.py 1 4
python3 bounded_hankel.py 2 12
python3 direct_hankel.py 2 13
```
