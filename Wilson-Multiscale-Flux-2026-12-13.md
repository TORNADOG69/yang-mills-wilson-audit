# The magnetic logarithm survives arbitrarily many averaged-link constraints

13 December 2026 · [Base 9179cb5](https://github.com/TORNADOG69/yang-mills-wilson-audit/commit/9179cb5593f0142879f2ab711a8b5b726b520b69)

Companion to **Wilson-Magnetic-Determinant-2026-12-13.md** (the determinant note). Use the normalized quaternion mean with common comb connectors of [#59](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/59). This calculation treats the derivative of the nonlinear **composition**, retaining the final output density and gauge volume. It estimates a particular stationary contribution through one loop. Its large-coupling expansion is at fixed lattice before the number of steps grows.

## 1. Fixed coarse outputs and result

Fix a sufficiently large coarse side $n$. Let $H=2^k$, $L=nH$. Denote by $\mathcal B_H$ the composition of $k$ factor-two averages. The two coarse outputs are the backgrounds in Section 1 of the determinant note at side $n$ (one unit of abelian flux and zero flux, both with the two perpendicular charged holonomies $-1$). Their values do **not** vary with $k$. Put $b=2\pi/L^2$ for the magnetic input and use $b=0$ for the comparison.

Let $F^{\rm loc}_{L,b}$ be the negative log density at the prescribed output contributed by a small neighborhood of the stationary configuration below, modulo fine gauges fixing all coarse roots. Use the isotropic Wilson weight, product fine Haar, and density relative to product coarse Haar. Take a smooth local cutoff equal to one on a smaller neighborhood. For fixed $n,k$,

$$
 F^{\rm loc}_{L,b}-F^{\rm loc}_{L,0}
        =\beta L^4(1-\cos b)+\gamma_{n,H}+O_{n,H}(\beta^{-1}).
$$

The assertion about the one-loop coefficient is

$$
                   \gamma_{n,H}=-\frac{22}{3}\log H+O_n(1).        \tag{1}
$$

The bound in (1) is independent of $k$. It includes the covariance determinant of the final coarse constraints. No uniformity of the $O_{n,H}(\beta^{-1})$ term is claimed.

## 2. Exact path on constant flux backgrounds

Start with the fine background of the determinant note and multiply links in directions 1 and 2 respectively by

$$
                 \exp(i b(H-1)/2),\qquad \exp(-i b(H-1)/2).
$$

The two perpendicular directions are unchanged. In one blocking step at plaquette angle $b_j$, the ratio of the path at offset $r$ to the straight link of length two is $\exp(-2i b_j r_2)$ in direction 1 and $\exp(2i b_j r_1)$ in direction 2. This follows by sliding the two steps through the translated comb using the constant elementary commutator. It holds at the periodic seam. The normalized mean multiplies the straight product by $e^{-i b_j}$ and $e^{i b_j}$ respectively. The mean norm is $\cos b_j>0$ there and one in perpendicular directions. Thus the successive angles are $b_j=4^j b$, and at mesh factor $h=2^j$ the added phases in the same axial formula are $\pm b_j(H/h-1)/2$. Indeed the update is doubling the old added phase and subtracting or adding $b_j$. The terminal added phases vanish. The straight stride also takes the original seam into the new axial seam by evaluating the old seam at even transverse coordinates.

These changes preserve the determinant estimate. All zero-displacement loop phases and the perpendicular heat bound stay unchanged. For the diagonal trace cancellation in Section 2 of the determinant note, reverse both plane axes by $x_l\mapsto H-1-x_l$. The direction-1 period at transverse coordinate $x_2$ has phase $L b((H-1)/2-x_2)$ and the direction-2 period at $x_1$ has phase $L b(x_1-(H-1)/2)$. The transformed periods agree after orientation reversal. This proves gauge equivalence as in that note.

## 3. The derivative modulo coarse gradients

Use left link coordinates and counting norms. Let $D_f,D_c$ be the covariant gradients at the two endpoints of the blocking trajectory. Write $B$ for the terminal differential. Gauge covariance gives $B D_f=D_c\,{\rm res}$, where restriction takes the values at the coarse roots. Let $P_c$ project off coarse gradients. We prove

$$
 \|P_c B\|\le C/H,\qquad
 \forall u\in{\rm ran}\,P_c\quad
 \exists a:\quad P_c B a=u,\quad
 \|a\|\le CH\|u\|,\quad \|\nabla_f a\|\le C\|u\|.                  \tag{2}
$$

Here $\nabla_f$ takes all covariant forward differences of every fine link component based at the tail. Constants in (2) are absolute for $n$ above a fixed threshold.

### Removing the connector tangent

Consider one step at mesh factor $h$, output $V$. In each path $P S P'^{-1}$ take the left generator of its variation. It has three parts
$$
          c_Y(r)+\operatorname{Ad}_{P}\,s_Y(r)
                    -\operatorname{Ad}_{P S P'^{-1}}\,c_{Y'}(r)
$$
for the two connector tangents $c$ and the straight two-step tangent $s$. Here $Y'$ is the neighboring root. For the differential of unit normalization, a path with generator $g$ contributes the imaginary part of $g(P S P'^{-1})V^{-1}$ divided by the mean norm, with weight $1/16$. Each path differs from $V$ by $O(|b_j|)$. Thus replacing these factors by identity and the final adjoint by $\operatorname{Ad}_V$ costs an operator of norm at most $C|b_j|$ by bounded path length and overlap. The remaining averaged connector terms are exactly a coarse gauge gradient up to sign.

Consequently one may use a reduced operator $R_j$ by subtracting that gradient. It differs by at most $C|b_j|$ from the transported straight average $A_j$ of the link variations. Since each input link occurs twice in the unweighted rows and each row has 32 link terms with weight $1/16$, the row and column sums of the scalar norm majorant are 2 and $1/8$, so $\|A_j\|\le1/2$. Further differentials take gradients to gradients. In particular

$$
        P_c B=P_c R_{k-1}\cdots R_0,\qquad
        \|R_{k-1}\cdots R_0\|\le H^{-1}\exp(C\sum_j |b_j|)
                                    \le C/H .
$$

The unprojected product here is a chosen representative modulo gradients. The raw comb sums need not satisfy this norm bound.

### Local interpolation with a uniform correction

In a contractible patch of a fixed number of coarse cells, choose a fine gauge by ordered paths. Fine links there are within $C H |b|$ of one by sorting steps. The induced gauges at subsequent meshes are its restrictions to the roots. At mesh factor $h$ each link in the patch is within $C h H |b|$ of one by the straight-product rule, with accumulated phase at most $C h^2 |b|$. Equivalently use an unseamed axial gauge on this patch. For the comparison at zero flux the gauge is exactly flat. The patch is chosen large enough to contain the full dependency cone since the sum of all step ranges is $O(H)$.

In this frame compare each reduced operator with its identity-background straight average. On the required stencils the norm error is at most $C h H |b|$ by finite overlap. Telescoping the product and using the step norms above gives a local product error at most $C H^{-1} H^2 |b|$. Indeed restrict at each stage to outputs reachable from a supported input. Intermediate restrictions have norm one and each telescoping term costs at most $C H^{-1} h H |b|$. The union of the reachable sites lies in a fixed enlargement in coarse units.

For the identity product the coefficient for a link in direction $\mu$ at offset $v$ from an output tail is
$$
      H^{-4}t_H(v_\mu)\prod_{\nu\ne\mu}\mathbf1_{[0,H-1]}(v_\nu),
 \qquad t_H(s)=\#\{(l,r)\in\{0,\ldots,H-1\}^2:l+r=s\}.
$$
Indeed iterating the straight averages adds independent binary digits for each starting offset and for the distance down the line.

For each coarse edge construct an input in its tail cell supported in direction $\mu$ alone. In its own local frame take values $H^{-1} f(v_\mu)\prod_{\nu\ne\mu} g(v_\nu)$ times the desired color. Require
$$
 \frac1H\sum g=1,\qquad
 \frac1H\sum f(v)=1,\qquad
 \frac1H\sum \frac{v+1}{H} f(v)=1 ,
$$
with sums from 0 to $H-1$. These give unit response on the edge, zero on its predecessor and zero elsewhere by the tent formula. The functions can be chosen bounded with first differences $O(1/H)$ after extension by zero. Sample $p(t)=t(1-t)$ at $t=(v+1/2)/H$, take $g$ proportional to $p$, and take $f=p(c_0+c_1 t)$. Its two moment equations have a uniformly invertible matrix for $H\ge2$, since subtracting $1/(2H)$ times the first row from the second gives a positive weighted moment matrix with positive limiting determinant and distinct nodes at every finite $H$. For $H=1$ use identity.

Return each input to the original frame and sum. Denote the map by $W$. Counting the $H^4$ sites and using the link smallness in the local gauge shows $\|W\|\le CH$, $\|\nabla_f W\|\le C$. A covariant difference of an individual profile costs $O(H^{-2}+|b|)$ pointwise, also at the boundary by zero extension. All supports after enlargement have bounded overlap. The local product error therefore gives

$$
                  \|R_{k-1}\cdots R_0 W-I\|\le C H^2 |b|.
$$

Each column was constructed in its own gauge using the frame at the corresponding output tail. The ideal output has no other nonzero entries, so it transforms back to exactly that column of the identity. At most a fixed number of coarse columns contribute per output independent of $H$. Choose $n$ large enough for $2\pi C/n^2<1/2$. Invert this near-identity map and apply $W$ to the corrected data. This proves (2).

## 4. Final constraint covariance

The charged color planes and neutral lines are preserved by equivariance under the common stabilizer. First use the charged space. With $P_f$ the orthogonal projection off fine gradients, let $K$ be the positive Hessian on that complement. The covariance of the coarse transverse constraint at unit Gaussian precision is

$$
             \Sigma=(P_c B P_f)\,K^{-1}\,(P_c B P_f)^*
$$
on the range of $P_c$. It obeys $c_n I\le\Sigma\le C_n I$ independently of $H$. Indeed the fine scalar floor and comparison in the determinant note give $\|K^{-1}\|\le C L^2$, so (2) gives the upper bound. For the lower bound the quadratic cost to realize $u$ is $\langle u,\Sigma^{-1}u\rangle$ by the minimum-norm identity. Use the lift of (2). Projection off fine gradients preserves the constraint after $P_c$ and preserves the Hessian form by stationarity. Its cost is bounded by $C\|\nabla_f a\|^2$ via comparison with the gauge-fixed form. This gives the lower bound. In particular the log determinant of $\Sigma$ is $O_n(1)$ since its dimension is fixed.

On the neutral space separate constant link harmonics as well as gradients at both ends. Each constant fine variation goes to $H$ times that constant on the coarse grid, because every path has the same net displacement. The gain between normalized constant vectors is $1/H$ in counting norms. Hence projecting the interpolation off fine constants leaves its coarse nonconstant transverse constraint unchanged. The same bounds apply to the remaining transverse covariance, using the ordinary nonzero momentum floor and the neutral curl estimate of the determinant note. When imposing the harmonic output constraint integrate the free fine harmonic variables by this scalar map, regardless of the harmonic offset caused by other variations. Its Jacobian is identical for both backgrounds.

## 5. Stationary density and gauge factors

At fixed $n,H$ choose a forest rooted at the coarse sites, one tree per cell. Fine gauge transformations fixed at those roots act freely. The forest gauge is a smooth coordinate choice with constant Haar factor, so the local contribution can be defined on this slice. Equations (2) and gauge covariance give full rank of the output map including gradient directions (coarse gauge parameters extend by arbitrary values off the roots). No nontrivial Hessian zero direction remains in its kernel on the slice. Indeed the only fine nulls are gradients and neutral constants. The latter map bijectively to coarse harmonics. A gauge parameter giving zero coarse gradient has restriction zero in the charged sector and constant in the neutral sector. Subtract that same fine neutral constant to make it zero at the roots. This proves nondegeneracy on the fiber modulo removed gauges. Ordinary smooth Laplace expansion of the finite-dimensional local integral now applies, with the Haar factors evaluated at the background. The terms of odd Gaussian degree integrate to zero. Choose the cutoff inside a submersion chart with strictly positive Hessian on the constraint surface.

We detail the gauge determinants. At stationarity use the linear density on fine tangents with delta constraint $B a=0$, divided by Lie-algebra volume for gauges fixed at the coarse roots. This is the leading coarea formula on the forest slice, since parameterizing tree variations along the removed gauge orbit is triangular with diagonal orthogonal blocks. Equivalently decompose a charged tangent as $a=P_f a+D_f\lambda$. The Jacobian is $\det\Delta_f$ in complex notation. Split the scalar gauge parameters into their values at the roots and the remaining parameters. The latter gauge volume cancels. The longitudinal output constraint integrates the root parameters via $D_c$ with factor $(\det\Delta_c)^{-1}$, independently of any transverse offset. The transverse Gaussian contributes $(\det K)^{-1}$ and the output density $(\det\Sigma)^{-1}$ up to common powers of $\beta$ and constants. Thus the charged negative log difference is the difference of
$$
       \log\det M_f-2\log\det\Delta_f
                     +\log\det\Delta_c+\log\det\Sigma .
$$
Both coarse determinants are bounded in log by constants depending on $n$ only. The coarse charged floor is positive by the fixed perpendicular twists. On neutral parameters take the real square-root versions and pin the common constant gauge at one coarse root. Neutral gradient Jacobians depend only on the grid, so all cancel, including any conversion from pinned parameters to zero-mean parameters. The nonzero transverse neutral contribution is bounded as above. This proves (1) by the determinant note and $\log L=\log H+\log n$.

## 6. Exact scope

The two outputs are fixed and the number of block steps in the **one-loop coefficient** is arbitrary. This controls the logarithmic contribution on one magnetic comparison. The estimate does not bound other stationary regions, the error of local Laplace expansion uniformly as the lattice is refined, or the flow of every effective coupling. In particular substituting a running $\beta$ into the fixed-lattice remainder and inferring a physical scale would exchange unproved limits. The first missing dynamical estimate for the mass question is still exponential decay of the ordered shear ratio in [#64](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/64).
