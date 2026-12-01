# Q4284: the constant-field magnetic p-Laplacian bound is strict

**Theorem.** For every \(p>2\) and \(B\ne0\), the bottom of the spectrum on the whole plane satisfies
\[
\lambda_p^B(\mathbb R^2) > (2/p)^{p/2}|B|^{p/2}.
\]
For \(B=0\) the infimum is zero, by dilation. Thus the indexed equality question has a negative answer in every nonzero field. We do not determine the exact infimum or claim it is attained.

Krejčiřík and Sannipoli, [*Spectral geometry of the magnetic \(p\)-Laplacian*, arXiv:2609.37313v1, §5(1), PDF page 25](https://arxiv.org/pdf/2609.37313v1#page=25): “We leave as an open problem whether there is actually an equality even if \(p>2\).” This refers to Theorem 1.1, equation (8), which gives the non-strict lower bound displayed above, with \(D=\nabla+iA\), \(A(x)=B(-x_2,x_1)/2\), and the infimum taken over the magnetic Sobolev completion of smooth compactly supported complex functions. The following, separate question about existence of a minimizer is not Q4284 and is not resolved here.

## 1. Exact defect formula

It suffices to consider \(B>0\), since conjugation reverses \(B\). Set \(q=p/2>1\) and \(c=B/q\). For a smooth function \(u\) let \(\rho=|u|\), \(Y=|Du|^2\), and \(L=D_1-iD_2\). For \(u\) compactly supported, the current
\[
J=\rho^{p-2}\operatorname{Im}(\bar u Du)
\]
is \(C^1\), including at the zeros of \(u\): the coefficient \(|u|^{p-2}\bar u\) is a \(C^1\) function of the two real components of \(u\), whose derivative at zero vanishes. At a nonzero point write \(u=\rho e^{i\theta}\) locally and \(V=\nabla\theta+A\). Then \(J=\rho^p V\), \(\operatorname{curl}V=B\), and
\[
\operatorname{Im}(\overline{D_1u}D_2u)
=\rho(\partial_1\rho\,V_2-\partial_2\rho\,V_1).
\]
Thus, with \(\operatorname{curl}J=\partial_1J_2-\partial_2J_1\), the product rule gives
\[
\operatorname{curl}J=B\rho^p+p\rho^{p-2}\operatorname{Im}(\overline{D_1u}D_2u).
\]
The identity holds at the zeros too, since both sides vanish. The integral of the curl is zero by compact support. Using
\[
|Lu|^2=Y+2\operatorname{Im}(\overline{D_1u}D_2u),
\]
we obtain
\[
\int \rho^{p-2}(Y-|Lu|^2)=c\int\rho^p.
\]

The pointwise convexity defect
\[
H(u,Du)=Y^q-q(c\rho^2)^{q-1}Y+(q-1)(c\rho^2)^q
\]
is nonnegative: \(Y^q\) lies above its tangent at \(c\rho^2\), with equality exactly when \(Y=c\rho^2\). Define the equally nonnegative local density
\[
F(u,Du)=H(u,Du)+q c^{q-1}\rho^{p-2}|Lu|^2.
\]
The integrated identity becomes
\[
\int_{\mathbb R^2}F(u,Du)=\int_{\mathbb R^2}|Du|^p-c^q\int_{\mathbb R^2}|u|^p. \tag{1}
\]

## 2. Positive local gap for the defect

Let \(Q=(0,1)^2\). We show that there is \(\delta>0\) (allowed to depend on \(p,B\)) with
\[
\int_Q F(u,Du)\ge \delta\int_Q |u|^p \tag{2}
\]
for every smooth \(u\) on a neighborhood of \(\overline Q\), with no boundary condition. Otherwise, by homogeneity there is a sequence \(u_j\) of such functions with \(\int_Q |u_j|^p=1\) and \(\int_Q F(u_j,Du_j)\to0\).

Young's inequality gives \(q(c\rho^2)^{q-1}Y\le \tfrac12 Y^q+C\rho^{2q}\) for a constant \(C=C(p,B)\). Therefore \(H\ge \tfrac12 |Du|^p-C|u|^p\), and the sequence is bounded in magnetic \(W^{1,p}(Q)\). The vector potential is bounded on \(Q\), so the ordinary \(W^{1,p}(Q)\) norms are bounded as well. The Morrey embedding and compactness into continuous functions on the closed square, since \(p>2\), yield a uniformly convergent subsequence with limit \(u\) and \(\int_Q|u|^p=1\).

Choose a disk \(U\Subset Q\) on whose closure \(|u|\) has a positive lower bound, and a nonempty disk \(U'\Subset U\). By uniform convergence \(|u_j|\) is bounded below on \(U\) for all sufficiently large \(j\); the second term of \(F\) now shows that \(Lu_j\to0\) strongly in \(L^2(U)\). In distributions \(Lu=0\) on \(U\). In this gauge,
\[
L=\partial_1-i\partial_2+\tfrac B2(x_1-i x_2).
\]
Multiplication by \(e^{B|x|^2/4}\) turns the equation into the anti-holomorphic Cauchy–Riemann equation. By the Cauchy–Riemann Weyl lemma, \(e^{B|x|^2/4}u\) is a smooth anti-holomorphic function on \(U\).

In fact \(Du_j\to Du\) strongly in \(L^2(U')\). To see this, take a real smooth cutoff \(\chi\), compactly supported in \(U\), identically one on \(U'\). For \(v_j=\chi(u_j-u)\), the Leibniz rule, uniform convergence and convergence \(Lu_j\to0\) imply \((\partial_1-i\partial_2)v_j\to0\) in \(L^2\); the bounded zeroth-order term of \(L\) contributes \(o(1)\). For compactly supported \(v_j\),
\(\|\nabla v_j\|_2^2=\|(\partial_1-i\partial_2)v_j\|_2^2\) by Plancherel (or integration by parts). This proves the claimed local convergence. A subsequence converges almost everywhere in the derivatives, so Fatou's lemma and \(\int_{U'}H(u_j,Du_j)\to0\) imply \(H(u,Du)=0\) there. By smoothness, \(|Du|^2=c|u|^2\) everywhere on \(U'\).

On this zero-free disk set \(f=\log|u|\). The smooth nonvanishing anti-holomorphic factor above has harmonic log modulus, so \(\Delta f=-B\). Meanwhile \(Lu=0\) gives \(\partial_1\rho=-\rho V_2\) and \(\partial_2\rho=\rho V_1\) in the local polar expression. Combining these with \(|Du|^2=c\rho^2\) gives \(|\nabla f|^2=c/2\). Now the Euclidean identity
\[
\tfrac12\Delta|\nabla f|^2=|\nabla^2 f|^2+\nabla f\cdot\nabla(\Delta f)
\]
forces the Hessian of \(f\) to vanish on \(U'\), contradicting \(\Delta f=-B\). This proves (2).

## 3. Global consequence

The same \(\delta\) applies on every \(Q+m\), \(m\in\mathbb Z^2\): \(A(x+m)=A(x)+A(m)\), so the translated function \(v(x)=e^{iA(m)\cdot x}u(x+m)\) satisfies \(D v(x)=e^{iA(m)\cdot x}(Du)(x+m)\) and likewise for \(L\). Hence \(F\) and \(|u|^p\) transform without change in values. Sum (2) over the tiles (their boundaries have measure zero) and apply (1). For every \(u\in C_c^\infty(\mathbb R^2;\mathbb C)\),
\[
\int |Du|^p\ \ge\ (c^q+\delta)\int|u|^p.
\]
Norm convergence in the magnetic Sobolev completion extends this inequality to the precise variational domain. In particular the strict inequality is for the **infimum**, not only each individual Rayleigh quotient; it does not assume global compactness or existence of a minimizer.

## Source and literature check (2026-11-30)

The [arXiv record](https://arxiv.org/abs/2609.37313) lists v1 (29 September 2026). Title, identifier, author-pair, question wording, and constant-field strictness searches did not surface a later author version, journal edition or prior proof of this strict statement. The paper's Theorem 1.1 is non-strict, and Proposition 1.2 bounds the infimum from above by \(\Gamma(1+p/2)c^q\), not a lower gap. The ordinary Landau-level identity is for \(p=2\); in the argument here, \(H\) then vanishes identically and no constant-magnitude-gradient conclusion follows. Indeed the linear equality is attained. The related [Cazacu–Krejčiřík–Lam–Laptev magnetic Hardy inequalities](https://arxiv.org/abs/2201.02482) estimate weighted Hardy energies (the strict sharp-constant comparison is for an Aharonov–Bohm field), not the unweighted constant-field plane infimum at the specific \(p>2\) coefficient. No novelty or peer-review certification is implied by this bounded search.

