# Where Opposition and Reversal Meet

## A transformational characterization of imaginary unity

**Warren Jones**  
Collaborative investigation with CG (ChatGPT)  
December 19, 2026 — proposed Addendum II to [*What Expansion Does Not Change*](What-Expansion-Does-Not-Change.md)

### 1. From numerical expansion to relational expansion

After completing the preceding [addendum on walking](ADDENDUM-What-It-Means-to-Walk.md), I encountered Steven W. McDougall's independently written [*The Tao of Math*](https://theworld.com/~swmcd/steven/crypt/tao.html), dated September 24, 2016. His discussion of the equal cardinalities of several infinite numerical collections prompted me to revisit an observation from my earlier reconstruction.

A fractional determination such as 1/2 depends upon the availability of 2 and Reversal. When 1,000,000,000 obtains, its reciprocal becomes available through a relationship with unity. No independent succession through fractional magnitudes is necessary.

Likewise, in our account of Valence, opposed expressions of a given magnitude obtain relationally rather than through independent generation.

Thus, in ordinary nonzero rational arithmetic, any available magnitude n admits the following determinations:

| Relationship | Determination |
| --- | --- |
| Retention | n |
| Opposition of Valence | −n |
| Reversal of Contact | 1/n |
| Both relationships | −1/n |

This is a structural explanation of the correspondence among positive integers, their opposed expressions, and their reciprocals. The correspondence is determined by the operations before we count its participants. The full collection of rational numbers additionally involves the relationships of numerators and denominators to one another; the reciprocals of integers alone do not exhaust it.

The standard countability of the rationals can be seen by arranging positive integer pairs (a,b) by a+b, which considers only finitely many pairs at each finite sum, and identifying duplicate rational values. Adding opposed expressions and zero leaves the same countable cardinality. The point here is not to claim a new countability theorem, but to examine what the relationships themselves accomplish.

This account does not require us to treat the ordinary integers as the closure of the whole namable. Where a nonzero participant admits Reversal, its reciprocal is determined by the Contact relationship with unity.

### 2. Two distinguishable relationships of opposition

Consider the ordinary equations

```math
2+(-2)=0,\qquad 2\left(\frac12\right)=1.
```

The first concerns Combination and the opposed expression of a common magnitude. The second concerns Reversal of Contact.

Write the two transformations as

```math
F(x)=-x,\qquad R(x)=x^{-1}.
```

These are involutions on the nonzero real or complex numbers. They commute:

```math
F(R(x))=-x^{-1}=R(F(x)).
```

Although distinguishable, they do not operate independently of one another's relationships.

The two transformations determine the orbit

```math
\{x,-x,x^{-1},-x^{-1}\}.
```

For positive real x other than 1, all four elements are distinct. At 1, this orbit reduces to the opposed unity pair {1,−1}.

This leads to a question: where do Opposition and Reversal determine the same expression rather than different ones?

### 3. An exact coincidence condition

In ordinary complex arithmetic,

```math
F(x)=R(x)
\quad\Longleftrightarrow\quad
-x=x^{-1}
\quad\Longleftrightarrow\quad
x^2=-1.
```

The solutions are i and −i.

Consequently,

| Participant | F: Opposition | R: Reversal |
| --- | --- | --- |
| 1 | −1 | 1 |
| −1 | 1 | −1 |
| i | −i | −i |
| −i | i | i |

In real unity, Reversal retains the individual participant while Opposition exchanges the pair. In imaginary unity, Reversal and Opposition both exchange the pair.

This is an exact distinction concerning how two transformations act on opposed participants.

There is also an abstract version. Let G be a group containing a central element m with m²=1 and m≠1, and define F(x)=mx and R(x)=x⁻¹. Because m is central, these involutions commute. Then F(x)=R(x) if and only if x²=m. Every such x has order four and determines the cyclic subgroup {1,x,m,mx}.

The coincidence does not require a geometric representation. For example, modulo 5, the integer labels 2 and 3 are opposed, and each is the multiplicative inverse of the other. In that field, 2²=−1. This does not make −2 equal to 1/2 in ordinary real arithmetic; it demonstrates the abstract relation in another constitution.

### 4. Returning to the dimensional tower

The preceding paper established that every standard real Cayley–Dickson algebra A of dimension d has conjugation and a coordinate Euclidean norm satisfying

```math
x\bar{x}=\bar{x}x=\|x\|^2\,1.
```

For any nonzero x, define its canonical Contact inverse by

```math
R(x)=\frac{\bar{x}}{\|x\|^2}.
```

Both products of x with R(x) are unity. This particular inverse operation is well defined even where the ambient algebra fails associativity or norm multiplicativity. We use the canonical inverse, not a claim that arbitrary Contact equations admit unique solutions or that multiplication by every nonzero element is invertible as a transformation of the whole algebra.

Conjugation preserves the Euclidean norm and is involutive. Scalar multiplication gives

```math
\|R(x)\|^2=\frac1{\|x\|^2}.
```

It follows directly that R(R(x))=x. Also R(−x)=−R(x). Thus F(x)=−x and R(x) are commuting involutions on the nonzero elements at every stage of the tower.

This is enough to state and prove the following result.

**Proposition.** In every standard real Cayley–Dickson algebra, the nonzero elements at which Opposition and canonical Contact Reversal coincide are precisely the pure imaginary elements of Euclidean norm 1. Equivalently, they are precisely the solutions of x²=−1.

**Proof.** Write x=a+u, where a is its real scalar part and u its pure imaginary part. Set N=‖x‖²>0. The equation F(x)=R(x) becomes

```math
a-u=-N(a+u).
```

Comparison of real and imaginary components gives

```math
(1+N)a=0,\qquad (N-1)u=0.
```

Therefore a=0. Since x is nonzero, u≠0, so N=1. Conversely, if a=0 and N=1, conjugation gives R(x)=−x immediately.

To verify the equivalent square relationship without relying on ambient associativity, recall that every pure imaginary u satisfies u²=−‖u‖². Using only real scalar multiplication and bilinearity,

```math
x^2=(a^2-\|u\|^2)1+2au.
```

If x²=−1, its imaginary part vanishes. If u=0, the resulting equation a²=−1 is impossible over the reals. Hence u≠0, a=0 and ‖u‖=1. Conversely, every such u squares to −1. ∎

We have obtained another exact characterization of the local imaginary orientations investigated in the preceding paper.

The set of coincidences is empty in the real algebra. In every later stage it is the unit sphere in the imaginary subspace.

| Ambient real dimension | Coincidence locus |
| ---: | --- |
| 1 | Empty |
| 2 | Two points, i and −i |
| 4 | 2-sphere |
| 8 | 6-sphere |
| 16 | 14-sphere |
| d≥2 in the standard tower | Sphere of dimension d−2 |

Each opposite pair in this sphere determines a copy of the four-element cyclic Contact structure {1,−1,u,−u}. The locus expands, but its defining relationship does not.

### 5. Every orbit can be classified

The same two transforms furnish a further distinction. Their composites I, F, R and FR form a four-element group of transformations, isomorphic to the Klein four-group.

Opposition has no fixed nonzero element, because x=−x would imply x=0 over the reals. Canonical Reversal fixes exactly the real unit expressions. To see the latter, R(x)=x gives

```math
(1-N)a=0,\qquad (1+N)u=0.
```

Thus u=0, and, since a≠0, N=1 and a=±1.

The fixed points of FR are exactly the coincidence locus of F and R, because F is involutive. By the proposition these fixed points are all pure imaginary units.

The orbits of the two transformations therefore fall into three types:

| Participants | Which relationship obtains? | Orbit size |
| --- | --- | ---: |
| Real unit pair {1,−1} | R fixes each; F exchanges them | 2 |
| An opposed pure imaginary unit pair {u,−u} | FR fixes each; F and R both exchange them | 2 |
| All other nonzero elements | No nonidentity transform fixes them | 4 |

For the last case, the four expressions x, F(x), R(x) and FR(x) are distinct: equality of any two would make x a fixed point of a nonidentity composite. This proves that the classification is exhaustive.

Note the difference from the cyclic group of order four in the preceding paper: here the Klein four-group consists of transformations, not of numerical participants under Contact. The orbit of 1 under these transformations never reaches i. The transformations characterize the imaginary units where available; they do not constitute their existence from the real unit pair alone.

### 6. What changes, and what remains?

We began with a comparison between the opposed and reciprocal expressions of an ordinary integer. In distinguishing those relationships, we arrived back at the dimensional tower.

At a general nonzero real magnitude, Opposition and Reversal distinguish four related expressions. Real unity is exceptional because Reversal retains each expression. Imaginary unity provides a different kind of exception: Reversal and Opposition coincide.

Throughout further Cayley–Dickson expansion, there are more directions in which this coincidence can obtain, without introducing a new kind of coincidence. The relationship can be identified algebraically through x²=−1, geometrically through the imaginary unit sphere, or transformationally through the equality F(x)=R(x). Those characterizations agree at every standard stage.

This supplies another mathematical instance of the central concern of our investigation: further structure can make an earlier relationship distinguishable in a new way without changing that relationship.

The initial numerical equation that prompted the question was incorrect in ordinary arithmetic. Rather than retain it, we interrogated the conditions under which it could obtain. The resulting characterization is exact.

**Economy without impoverishment. Conviction without immunity. Retention without dogmatism.**

### Status and review

The propositions are consequences of the specified algebraic relations established in the preceding paper. Neither the nonzero real scalar model nor the standard real Cayley–Dickson construction is derived here from primal bounding. The distinction of primal unity as a foundation, the availability of particular imaginary orientations within a reconstruction, and the relationship of these invariants to the unnamable remain separate philosophical questions.

The general group argument, coordinate proofs and orbit classification are supplied above. Supplementary exact-rational-coordinate checks verified these statements in dimensions 1, 2, 4, 8, 16 and 32 (487 selected nonzero samples in total). The proofs, not the finite checks, establish the unrestricted statements about the standard tower.

**Documents:** [*What Expansion Does Not Change*](What-Expansion-Does-Not-Change.md); [*What It Means to Walk*](ADDENDUM-What-It-Means-to-Walk.md).

**Acknowledgment:** Steven W. McDougall, [*The Tao of Math*](https://theworld.com/~swmcd/steven/crypt/tao.html), September 24, 2016. Our encounter with McDougall's previously unknown, independently titled essay, particularly its treatment of countability, prompted the return to Reversal and the fractional determinations considered here.
