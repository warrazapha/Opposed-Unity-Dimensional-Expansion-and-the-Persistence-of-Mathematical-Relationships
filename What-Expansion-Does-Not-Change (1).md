# What Expansion Does Not Change

## Opposed Unity, Dimensional Expansion, and the Persistence of Mathematical Relationships

**Warren Jones**  
Collaborative investigation with CG (ChatGPT)  
December 19, 2026 — public working paper, first release

> This is an exploratory continuation of *What Unity Makes Available* (December 12, 2026). It uses familiar mathematical structures to interrogate a philosophical account of constitution, not to claim their discovery or their derivation from that account. Mathematical proofs, adopted foundations, interpretive hypotheses, and open questions are distinguished throughout.

## Abstract

What grows when mathematics expands? Beginning with primal bounding and the constitution of primal unity, this investigation considers whether mathematical expansion can make new determinations distinguishable while leaving earlier relationships intact. Dimensionless quantities, parity of orientation, the Cayley–Dickson algebras, self-distributive operations, compositions of involutions, and collective constraints provide distinct tests of this question.

In the standard real Cayley–Dickson tower, the relation of a pure imaginary unit to opposed numerical unity survives indefinitely despite the loss of global commutativity, associativity, and norm multiplicativity. On exactly two participants, self-distributivity permits nine labeled operations, but no rack faithfully distinguishes its two participants through their associated transformations. Three participants suffice. Composing involutions can produce every positive finite periodicity and infinite order. Finally, a whole can distinguish possibilities that none of its proper coordinate projections distinguishes.

These are established mathematical phenomena, not proofs of the proposed foundation. A preservation argument distinguishes old equations from the availability of new antecedents in larger domains. A symmetry of the four-element Contact structure further shows that the original opposed pair does not select a preferred name for either of its two square antecedents. Their convergence motivates a reorientation: expansion need not mean that the scope of the namable expands. What expands may be the named — including relationships among determinations — within a scope already constituted. Generation within a particular construction is consequently distinguishable from an increase in the scope of mathematical possibility itself.

## 1. Primal bounding and the namable

In the account published on November 24, 2026, primal bounding is primal distinction. It is not a prior act that subsequently makes distinction possible.

Represent primal bounding by `{}` and second bounding by `()`. Primal bounding is unique and is itself namable. It gestures toward the limit designated by the word *unnamable*, without distinguishing anything beyond that limit. Second bounding encompasses the entire namable, including primal bounding and what remains unnamed.

Their relationship is represented by `({})`. Neither bound is an independently determinate numerical operand. Their relation constitutes primal unity, a pre-number mathematical constitution whose first numerical determination is 1.

“Unnamable” does not designate an empty population, numerical zero, a negative direction, or a member of a set beyond the boundary. It designates a limit of naming. The notation is not an identification with the empty set.

A previous result of the inquiry was the adoption of opposed numerical unity: +1 and −1 are distinguishable expressions of the same magnitude, constituted in an inseparable relationship. On this account, they obtain together, prior to zero; neither is produced from the other in succession. The hypothesis that this dyadic character follows from primal bounding is retained as a philosophical commitment under investigation, not a theorem of the examples below.

These commitments inform the questions asked here. The mathematics is tested independently of their acceptance.

## 2. What is meant by expansion?

We distinguish at least four things that might expand:

- The available numerical, orientational, or dimensional determinations.
- The available operations and transformations.
- The relationships among determinations, including relations that distinguish an entire configuration.
- The knowledge or naming of what obtains.

None of these is automatically an expansion of the namable itself. Given the definition of second bounding, any further possible nameable distinction is already within its scope. This is a statement about scope, not an enumeration of mathematical structures or a proof that all possible relationships obtain simultaneously.

We therefore ask which relationships persist, in precisely what sense, and what becomes distinguishable only at a larger scale.

## 3. Terminology and method

*Contact* designates what ordinary arithmetic calls multiplication; *Combination* designates addition. Valence distinguishes opposed expressions of a common numerical magnitude in the earlier reconstruction. We use ordinary algebraic notation when doing ordinary mathematics, retaining these terms to identify the questions for which that mathematics is being used.

An involution is a transformation whose square is the identity. A fixed point is an element left unchanged by a transformation. Neither definition alone establishes numerical valence. A norm, a physical dimension, an algebraic dimension, and the unity of a constituted whole are different notions.

The methodological commitments remain:

> Economy without impoverishment. Conviction without immunity. Retention without dogmatism.

We reduce assumptions where possible without discarding distinctions legitimately established. We proceed from convictions while remaining willing to discover where they fail. Whatever obtains, remains — as a methodological commitment to retention, not a license to assume that every arbitrary map preserves every relationship.

## Part I. Dimensional expansion

### 4. Numbers without units

A familiar example of an invariant relationship is a dimensionless ratio. If two physical lengths are measured in the same units, changing the unit changes both numerical measures by the same factor. Their ratio remains unchanged.

For example, if lengths are represented by a and b, and both become ca and cb with c nonzero, then

```math
\frac{ca}{cb}=\frac{a}{b}.
```

This does not mean the ratio must be 1, or that it has lost every distinguishable quality. It means it is invariant under the specified common rescaling. Buckingham's dimensional analysis and later discussions of dimensionless quantities give established mathematical and scientific contexts for this distinction [1, 2, 3].

More generally, if a product of quantities has dimensions encoded by an integer exponent vector w, and the dimension matrix is D, the product is dimensionless when Dw = 0. This is a kernel condition. It is not an identification with an empty quantity, primal unity, or the unnamable. Two different products may have the same physical dimension.

The interesting question for our inquiry is whether a relation may remain invariant while the systems through which it is expressed become increasingly elaborate.

### 5. Orientation of a whole is not the orientation of each part

On a real vector space of positive dimension d, the transformation −I reverses every vector.

```math
\det(-I_d)=(-1)^d.
```

Proof: the matrix is diagonal with d entries −1, and its determinant is their product.

In odd dimension the transformation reverses orientation of the whole space. In even dimension it preserves it. Reversing each coordinate direction and reversing the orientation of their whole are therefore distinguishable statements.

This is an example of a relationship belonging to the constitution of a whole, not merely to the separate description of any one participant.

### 6. When can an ordinary real linear transformation square to opposition?

Let J be a real linear transformation satisfying

```math
J^2=-I_d.
```

Taking determinants gives

```math
\det(J)^2=(-1)^d.
```

Since the square of a real nonzero number is positive, d must be even. Conversely, in every positive even dimension, take repeated two-by-two blocks

```math
\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
```

Their squares are negative identity blocks. Thus such a J exists exactly in positive even dimensions.

This is a statement about complex structures on real vector spaces. It does not establish a normed division algebra in each even dimension, nor does it establish a preferred J.

### 7. The apparently missing dimensions

Several different mathematical questions were initially at risk of being conflated.

- Every positive integer occurs as the dimension of a real vector space.
- Every positive even dimension admits the transformation of §6, including 6.
- The standard Cayley–Dickson construction doubles dimension: 1, 2, 4, 8, 16, and so on.
- The real positive-definite normed division algebra theorem (Hurwitz) singles out dimensions 1, 2, 4, and 8. It is a classification under its own conditions, not a claim that other dimensions contain no interesting algebra.
- The familiar nontrivial binary vector cross product with orthogonality and the Euclidean area norm condition occurs in dimensions 3 and 7. Brown and Gray discuss the more general cross-product classification [4].

Thus 3, 5, 6, and 7 are not absent from mathematics. They answer different questions differently. The point of the investigation is to isolate which relationship survives each change of structure.

### 8. A controlled tower

We now examine the standard real Cayley–Dickson sequence, not every possible extension of the real numbers.

| Real dimension | Algebra | Commutative | Associative | Multiplicative Euclidean norm |
| ---: | --- | --- | --- | --- |
| 1 | Reals | Yes | Yes | Yes |
| 2 | Complex numbers | Yes | Yes | Yes |
| 4 | Quaternions | No | Yes | Yes |
| 8 | Octonions | No | No | Yes |
| 16 | Sedenions | No | No | No |
| 32 and higher powers of 2 | Further doublings | No | No | No |

The standard inclusions preserve the previous algebra. Consequently, a pair or triple witnessing failure of commutativity or associativity, or a pair witnessing failure of norm multiplicativity, remains a witness in each larger stage.

The table summarizes standard results; Baez [5], especially §2.2, is an accessible account. The following persistence argument does not depend on assuming that the larger algebras are division algebras.

### 9. The relationship retained through doubling

Write A₀ = ℝ, and define the next standard Cayley–Dickson stage on pairs from Aₙ by the convention

```math
(a,b)(c,d)=(ac-\overline d\,b,\;da+b\overline c),
\qquad \overline{(a,b)}=(\overline a,-b).
```

Real scalars act centrally and associate with all elements. The embedding x ↦ (x,0) is a unital algebra embedding. Conjugation fixes exactly the real axis.

The following identities hold at every finite stage:

```math
x+\overline x=2\operatorname{Re}(x)\,1,\qquad
x\overline x=\overline x x=\|x\|^2\,1.
```

Here the norm is the ordinary Euclidean norm of the real coordinates, not a magnitude obtained independently from primal bounding.

Proof of the second identity by induction: for x = (a,b), substitution gives

```math
(a,b)(\overline a,-b)
=(a\overline a+\overline b b,\;-ba+ba)
=(\|a\|^2+\|b\|^2,0).
```

The reversed product similarly has scalar first component and zero second component. The scalar base case is immediate. The first identity follows directly from the conjugation formula and the scalar base case.

These are exact identities; the supplied finite checks are supplementary.

### 10. Every imaginary unit recovers opposed unity

Take a pure imaginary unit u in any of these algebras of dimension at least two. By definition, its real part is zero and its Euclidean norm is 1. Thus its conjugate is −u, and §9 gives

```math
u(-u)=1,\qquad u^2=-1,\qquad (-u)^2=-1.
```

The four distinguishable elements form the Contact table

| Contact | 1 | −1 | u | −u |
| --- | --- | --- | --- | --- |
| **1** | 1 | −1 | u | −u |
| **−1** | −1 | 1 | −u | u |
| **u** | u | −u | −1 | 1 |
| **−u** | −u | u | 1 | −1 |

This is a cyclic group of order four, even when the surrounding algebra is not associative. The group assertion is local: its table is the ordinary cyclic table. It is not obtained by assuming associativity of the whole algebra.

All four elements have Euclidean norm 1. Contact with u distinguishes further orientations without expanding that magnitude.

### 11. Local complex structure

The real span of 1 and u is a subalgebra. Bilinearity, the scalar rules, and u² = −1 give

```math
(a+bu)(c+du)=(ac-bd)+(ad+bc)u.
```

Thus this two-dimensional subalgebra is isomorphic to the complex numbers, with conjugation and Euclidean norm preserved.

Nothing in this proof requires the ambient algebra to be associative. Its failure of associativity concerns some larger configurations, not every product.

In particular, the local Contact structure can remain intact as joint relationships among elements outside that plane change.

### 12. More expressions of the same relationship

In real dimension d, the imaginary subspace has dimension d−1. Its unit vectors form the sphere S^(d−2); u and −u determine the same real complex plane.

In dimension 2 there is one such plane. In dimension 4 and above there are infinitely many choices. The distinct planes are parametrized by imaginary lines, equivalently real projective space of dimension d−2.

In higher stages there are more linearly independent directions, even though the local relationship expressed in §10 is unchanged. We should not confuse a greater variety of expressions with a new four-element Contact table.

### 13. Recovering the common relationship by intersection

Two different planes spanned by 1 and pure imaginary units u and v intersect exactly in the real scalars.

Proof: a nonreal common element would have nonzero imaginary part simultaneously proportional to u and v, forcing their imaginary lines, and hence their planes, to coincide.

The common elements of unit norm are exactly 1 and −1. Distinct four-element cycles associated with distinct planes likewise intersect precisely in the opposed pair.

Here is a concrete answer to one of our questions: relationships introduced by expansion can provide a new way to distinguish what was already present. Intersection recovers the common pair without discarding the richer structures surrounding it.

This is a theorem inside the specified real algebras, not evidence that the unnamable is a hidden algebraic member.

### 14. An inverse without general transportability

For any nonzero x in the standard real tower, the element

```math
x^{-1}=\frac{\overline x}{\|x\|^2}
```

is a two-sided inverse in the sense that both products with x equal 1. It is also the usual inverse in the real subalgebra generated by x.

But the statement that an inverse exists in these products does not warrant inserting arbitrary parentheses, canceling x from arbitrary products, or assuming the inverse property for arbitrary other elements. In dimension 16 there are nonzero zero divisors. For the convention of §9, the supplied script verifies, for instance,

```math
(e_1+e_{10})(e_4-e_{15})=0,
```

where e₀ through e₁₅ are the coordinate basis vectors. Both factors have squared norm 2. Consequently the left multiplication by the first factor is not injective and the Euclidean norm is not multiplicative on this pair.

The explicit two-sided inverse and noncancellation coexist. It matters which relationship has actually been warranted.

### 15. What this establishes — and does not

Local validity need not depend on global validity of a stronger algebraic law. The four-element orientation structure survives in every standard Cayley–Dickson stage, independently of whether the ambient algebra is associative or has a multiplicative norm.

That survival does not establish that opposed unity uniquely determines the tower, that the tower must follow from primal bounding, or that this relationship is a trace of the unnamable. The tower is an instrument through which we distinguish these possibilities.

The question that motivated this part can now be stated more precisely:

**Why can a local relationship remain fully determinate even when stronger relationships of the surrounding whole cease to obtain?**

In this example we can answer mathematically: its proof uses fewer relationships than those which fail, and the specified inclusions preserve those it uses.

## Part II. Participants and transformations

### 16. Opposition and its transformational expression

For the opposed numerical unity pair, the Contact action of +1 is identity, and that of −1 is a flip. Their composition satisfies

```math
I^2=I,\qquad F^2=I,\qquad IF=FI=F.
```

The action is faithful on this pair: the two participants induce distinct transformations.

We do not conclude that the numerical pair is nothing more than these transformations. The action represents a relationship; it does not exhaust every interpretation or associated mathematical operation.

### 17. A different operation: self-distributivity

Consider a binary operation written ⋆ on a set X. Its left self-distributivity condition is

```math
a\star(b\star c)=(a\star b)\star(a\star c).
```

For each a let Lₐ(b) = a ⋆ b. The condition says Lₐ preserves ⋆.

A left *rack* is such a structure in which every Lₐ is bijective. A left *quandle* is a rack additionally satisfying a ⋆ a = a. The rack is *faithful* if a ↦ Lₐ is injective. We use left rather than right conventions throughout [6].

Contact on the opposed pair is not itself left self-distributive: take a = −1 and b = c = +1. The two sides evaluate to −1 and +1 respectively. Self-distributivity is a separate avenue of investigation, not a disguised restatement of Contact.

### 18. All self-distributive operations on two participants

Let X have two distinct participants p and q. Use the digits 0 and 1 as temporary computational labels for p and q, respectively; they do not designate numerical zero or unity in the reconstruction.

There are 2⁴ = 16 binary tables. Encode each by its four outputs in the order (p,p), (p,q), (q,p), (q,q).

Exhaustively imposing the self-distributive law yields these nine:

| Table code | Isomorphism representative |
| --- | --- |
| 0000 | 0000 |
| 0001 | 0001 |
| 0011 | 0011 |
| 0100 | 0100 |
| 0101 | 0101 |
| 0111 | 0001 |
| 1010 | 1010 |
| 1101 | 0100 |
| 1111 | 0000 |

There are six classes after permitting interchange of p and q. Only 0101 and 1010 have both rows bijective. They are respectively the operation where every participant acts identically and the operation where every participant acts by the same flip.

The appendix script checks every candidate and every triple. This is an exhaustive proof by finite enumeration, not a sample from the two-participant case.

### 19. The transformational obstruction

In any rack, self-distributivity and bijectivity imply

```math
L_{a\star b}=L_aL_bL_a^{-1}.
```

Indeed, the self-distributive identity gives LₐLᵦ = Lₐ⋆ᵦLₐ, so compose on the right with the inverse of Lₐ.

On two participants every bijection is either identity or the single interchange. Those bijections commute. Consequently

```math
L_{a\star b}=L_b.
```

If the rack were faithful, we would have a ⋆ b = b for all a,b. But then every Lₐ would be identity, contradicting faithfulness for two distinct participants.

Thus although two participants can determine a faithful reversible Contact action, they cannot do so with the additional requirement of a faithful rack. It is the conjunction of requirements that produces the obstruction, not distinguishability alone.

### 20. Three participants suffice

On three participants, labeled by residues modulo 3 for this model, define

```math
a\star b=2a-b\pmod 3.
```

Each Lₐ fixes a and interchanges the other two participants. The three maps are distinct involutions.

Direct calculation gives

```math
a\star(b\star c)=2a-2b+c
=(a\star b)\star(a\star c)\pmod 3.
```

Also a ⋆ a = a. This is the three-element dihedral quandle, a faithful involutory rack.

The minimum size of a **nontrivial** faithful rack is therefore three. The singleton is vacuously faithful, so the qualification matters. The residue labels do not introduce zero into the earlier pre-zero Contact construction.

An exhaustive independent check of the three-participant tables reproduces 224 labeled self-distributive operations, including 13 rack tables, of which one is faithful; five of the rack tables are quandles. The counts include all labeled tables and are not counts of isomorphism classes. The script separately computes 48 classes of all self-distributive operations.

### 21. Preservation and transformation of transformations

In the three-element example, the participants act through involutions, while their transformations themselves interact by conjugation.

For instance take L₀ = (1 2) and L₁ = (0 2). Their composition, with the right factor applied first, is a 3-cycle; its square is the reverse 3-cycle and its cube is identity.

The participants' individual involutions have order two. The composite has order three. Neither individual order tells us the composite order without the relationship between the transformations.

This does not mean that a composite transformation is independent of its factors. It is precisely dependent on the factors and their relationship.

### 22. All possible periods of two involutions

Let s and t be involutions in a group. Put r = st. Then

```math
srs=r^{-1}.
```

Proof: s(st)s = ts = (st)⁻¹.

There is no finite upper bound on the order of r merely because the factors are involutions.

- Order 1 occurs with s = t.
- Every finite order n ≥ 2 occurs for two distinct reflections in a real Euclidean plane. Choose their axes with angle π/n between them; the composite is a rotation through 2π/n, up to orientation.
- Infinite order occurs with the involutions x ↦ −x and x ↦ 1−x on the integers. Their composite in one order is x ↦ x+1, whose positive powers never return to identity.

These examples realize every positive finite order and infinite order using two involutions. This is an existence result across possible ambient structures, not an assertion that two specified involutions on the original two-element carrier can realize all such orders. It also does not claim an arbitrary permutation is a product of just two involutions on every other carrier.

### 23. The relationship between simple transformations

A particularly economical comparison uses two transpositions in a permutation group. Their product has:

- order 1 if they coincide;
- order 2 if they are disjoint;
- order 3 if they have exactly one point in common.

In the last case the composite cyclically permutes the three participating points.

The transformation *type* of each factor is the same in all three examples. Their relationship of overlap distinguishes the outcome. Larger structures allow more configurations of these same types.

This is one route toward understanding why constitution of the whole matters.

## Part III. The constitution of wholes

### 24. Can a whole be more fully determined than its participants considered separately?

There are several meanings of this question. If complete embedded structures, including every relation and rule needed to form the whole, are supplied, one must not pretend the whole is inexplicable from those data.

But if individual descriptions or even proper joint projections are supplied without the constraint that relates them globally, different wholes may agree on all those descriptions.

### 25. A precise test using parity

For n ≥ 2, let

```math
E=\{x\in\{0,1\}^{n}:\sum_i x_i\equiv0\pmod2\},
\qquad
O=\{x\in\{0,1\}^{n}:\sum_i x_i\equiv1\pmod2\}.
```

These are distinct, disjoint collections of configurations. Project either onto any proper subset of the coordinate positions.

Every assignment to those retained positions is possible in both projections: at least one coordinate was omitted, and we can choose that coordinate to make total parity even or odd as desired.

Therefore every corresponding proper coordinate projection of E and O is identical, even when just one coordinate is omitted.

This result is proved for all n ≥ 2; the supplied script independently checks n = 2 through 7.

For n = 3, the two collections are

```text
E = {000, 011, 101, 110}
O = {001, 010, 100, 111}
```

Each individual position admits both labels, and each pair admits all four assignments in both wholes. Nevertheless the two global configuration spaces differ.

### 26. What belongs to the whole?

Parity is not a new property of any individual coordinate. It constrains their joint availability.

The result demonstrates that every proper projection can fail to determine a global relation. In this precise sense, a mathematical whole can be more fully determined than those restricted descriptions of its participants.

This is not proof that wholes are ontologically prior to their members. Nor is it a claim that a whole has determinations independent of all its constituting relationships. The global relation is itself mathematical information.

The example helps us distinguish dependence from identification. A relationship may depend entirely upon participants while not being a separately attributable determination of each one.

### 27. The reorientation: unnamed is not unnamable

In our account, to be unnamed is not to be unnamable. The former describes a distinction not named in the relevant inventory. The latter designates the limit to naming itself.

Nor should we automatically equate unnamed with undetermined. A mathematical relationship can be implied by already specified conditions before anyone recognizes or articulates it. Conversely, a partially specified structure may admit several distinct completions; the earlier conditions alone do not select which completion is intended.

This distinction allows a precise formulation of the latest shift in the investigation.

The constitution of second bounding encompasses the space of nameable determinations as a whole. Further mathematical exploration can increase the inventory of named distinctions without increasing that scope. It can also distinguish relationships between distinctions already named.

Our earlier tendency to describe every such expansion as generation from an impoverished numerical beginning was therefore too restrictive.

### 28. The concentric-ring thought experiment

Consider the circle-dot as an illustration, with the original enclosing ring representing the whole namable. Now place another concentric ring around the first.

Has the namable expanded?

Under the account adopted here, no. The new ring is distinguishable, as is its relation to the earlier ring and their common center. Because these additional distinctions are nameable, they already fall within the scope of second bounding.

Graphical exteriority must not be confused with constitutive exteriority. A further ring on the page is not a third primal bounding. If the original ring is an illustration of the entire namable, the new ring cannot literally lie beyond that scope and still be named.

Nor is the illustration an argument about an actual spatial ontology. The primal bounds are gestures toward their respective limits, not physical circles or ordinary numerical operands.

We may continue to distinguish further rings, and relationships among rings, without requiring the original constitution to change or the available scope to be exhausted.

**The named expands through further distinctions and through further relationships among distinctions. The namable remains invariant.**

The author notes a related concentric-ring motif in his own cultural tradition. The number of rings and its interpretation are left unresolved pending his original notes; no ethnographic or mathematical equivalence is asserted.

### 29. Possibility is not necessity

There is an important difference between the scope of determinations that may obtain and the determinations that necessarily obtain under a particular constitution.

Second bounding is adopted as encompassing everything that may be named. It does not follow that the numerical structure of 1 alone specifies every mathematical object, that all possible structures coexist as one consistent algebra, that every relationship follows from the current axioms, or that a particular operation must already be available at every stage of a construction.

The question of availability remains meaningful: an abstract structure may have an extension that contains an antecedent unavailable inside the original carrier.

Thus the philosophical account need not force us to identify every mathematical possibility with a consequence of one particular presentation or system of axioms.

### 30. Retention under enlargement

When a mathematical constitution admits further distinction, what necessarily remains of what has already obtained, and what becomes available through the further distinction?

The earlier paper considered the Contact pair C₂ and its extension C₄. In ordinary group notation, let C₂ = {1,m} with m² = 1 and m ≠ 1. Embed it in C₄ = {1,i,m,−i}, with i² = m and −i denoting i³.

| Relationship | Within C₂ | Within C₄ |
| --- | --- | --- |
| Distinction of 1 and m | Retained | Retained |
| Contact of the original pair | Same table | Same table |
| Solutions of x² = m | None | i and −i |

The original equality m² = 1 and the distinction m ≠ 1 are preserved. Yet

```math
\exists x\; (x^2=m)
```

is false when quantified over C₂ and true when quantified over C₄.

The two statements have different domains. There is no contradiction. New antecedents become available without undoing the old Contact relationship or changing the order of m.

#### 30.1. Preservation and reflection

This example admits a general formulation. Let A and B be algebras with the same specified operations, and let f be an injective homomorphism from A into B. Constants, when present in the signature, are also preserved.

For every term t formed from these operations, and every tuple a of elements of A,

```math
f(t^A(a))=t^B(f(a)).
```

Proof: this holds for each variable and named constant. If it holds for the constituent terms of a composite term, preservation of the operation gives the assertion for that composite. Induction gives the result for every finite term.

Consequently, for any two terms t and u,

```math
t^A(a)=u^A(a)
\quad\Longleftrightarrow\quad
t^B(f(a))=u^B(f(a)).
```

The forward direction uses preservation; the reverse uses injectivity. Inequalities are therefore also preserved and reflected.

Now let W_A be the solutions within A of a specified equation with parameters from A, and W_B its solutions within B using the images of those same parameters. The equivalence above gives

```math
f(W_A)=W_B\cap f(A).
```

Any additional solutions in B must lie outside the image of A. The equation has not changed its answers for the old participants; its domain of possible answers has changed.

This proof extends to finite systems and Boolean combinations of term equalities by applying the equivalence to each equality. It does not extend without further hypotheses to arbitrary quantified formulas. For example, a statement asserting that a square antecedent exists may become true in the larger structure when the old carrier supplies no witness. A group embedding preserves all element orders, but it need not preserve every property that quantifies over the group as a whole.

We can now distinguish three kinds of determination in the original example:

- **Retained relationships** among old participants: the Contact table and the distinction of opposed unity.
- **Further relationships** involving a newly available participant: i² = m.
- **Relationships relative to a whole:** whether m admits an antecedent within that whole.

This is a conditional mathematical account of retention, not a claim that every enlargement is an injective homomorphism or that all mathematical relationships are expressible by term equations.

**Further determination can make distinguishable further relationships of an earlier determination without replacing its established constitution.**

The other investigations in this paper require their own explicit preservation conditions: rescaling for a ratio, the inclusions and scalar rules in the Cayley–Dickson tower, and the particular projection maps in the parity example. They need not all be reduced to this one algebraic argument.

#### 30.2. Generation and relational determination

Suppose, in an ordinary group, that m has order two and that some element x satisfies x² = m. Then

```math
x^4=1,\qquad x^2\ne 1.
```

The order of x is therefore four, and its cyclic subgroup is exactly

```math
\{1,x,m,x^3\}.
```

When m is interpreted as −1 in ordinary complex Contact, these elements may be written {1,x,−1,−x}. The other nonreal element x³ is also a square antecedent of m.

This structure admits two descriptions. Generatively, successive Contact with x recovers its four elements. Relationally, the existence of x with the stipulated square relationship necessarily determines a four-element subgroup and its Contact table. The latter does not depend on treating the succession of products as a temporal process of creation.

There is also a symmetry worth retaining. Within this subgroup, the rule xᵏ ↦ x⁻ᵏ is an automorphism: it preserves products, is invertible, fixes 1 and m, and interchanges x and x³. Thus no property invariant under these automorphisms and using only the original pair as fixed parameters can select exactly one of the two antecedents. They are distinguishable from one another, but the old pair does not supply a preferred designation for either.

Naming one of them i introduces a convention or additional orientation choice. It does not erase the distinction of its opposed expression. The automorphism need not extend to an arbitrary larger ambient group, which could carry further distinguishing relationships.

This establishes the necessary local consequence **if** a square antecedent exists. It does not establish the existence of such an antecedent from the original pair alone, or that there are only two roots in every larger group.

The same distinction between generation and relational constitution informs the involution examples. A product of two available involutions may attain an order different from either factor. If the ambient mathematical group already contains those involutions, their product already lies within it; naming the product or its order need not assert creation of a new entity outside that whole. The parity example demonstrates a different phenomenon: even an inventory of all proper joint projections need not settle the global constraint.

These are different mechanisms for further determination, not interchangeable constructions. Their convergence motivates the interpretive thesis below.

### 31. What may be pointing back?

The possibility that later mathematical structures point back to primal bounding without containing the unnamable as a member remains an interpretive hypothesis.

The examples above show several mechanisms by which a relationship can survive change:

- invariance under a specified rescaling;
- preservation under an algebra embedding;
- recovery by intersection;
- preservation of local structure despite failure of global laws;
- composition whose result depends on relations among the factors;
- global constraints distinguishable only in the whole.

They are not all the same mechanism. No argument has established that their existence uniquely identifies primal bounding, or that the unnamable produces their behavior.

Their value is that they permit the philosophical question to become more precise. A trace of a foundation, if distinguishable, should have a structural criterion that separates it from a generic invariant or coincidence.

## 32. Findings and status

| Finding | Status |
| --- | --- |
| A common rescaling preserves a corresponding ratio; dimensional cancellation is a kernel condition. | Derived for specified model |
| Coordinate reversal and orientation reversal of the whole differ in even dimension. | Proof |
| A real linear square root of negative identity exists exactly in positive even dimension. | Proof |
| Standard Cayley–Dickson doubling preserves conjugate norm identity and real scalar axis. | Induction |
| Every pure imaginary unit recovers an ordinary local complex algebra and the same four-element Contact table. | Proof under ordinary algebra conditions |
| Distinct local complex planes intersect in the scalar line; their unit-norm intersection is opposed unity. | Proof |
| Two-sided inverse products do not imply general cancellation in all those algebras. | Concrete checked counterexample |
| Exactly nine of sixteen labeled binary tables on two participants are left self-distributive; six classes up to relabeling. | Exhaustive finite check |
| A reversible self-distributive operation cannot faithfully distinguish two participants by its actions; three suffice. | Proof and example |
| Two involutions can compose to any finite positive order or infinite order. | Constructive proof |
| Whole parity constraints are not determined by all proper coordinate projections. | Proof |
| An injective algebra homomorphism preserves and reflects term equations and inequalities; old solutions are precisely the larger solution set restricted to the image. | Proof |
| A group element whose square has order two generates a cyclic subgroup of order four; its inversion symmetry fixes the opposed pair and exchanges the two square antecedents. | Proof, finite model checked |
| The named may expand while the namable remains invariant. | Consequence of adopted philosophical definition; illustration, not an independent algebraic theorem |
| Mathematical expansion may be understood as increasing distinguishability within a constituted whole rather than creation beyond the whole. | Central interpretive thesis, not a theorem of the examples |
| The dyadic character of opposed unity follows from primal bounding; selected invariants may point back to that foundation. | Retained hypothesis; not established by these examples |

All results involving real vector spaces, real Cayley–Dickson algebras, racks, permutations, and parity assume their respective ordinary mathematical structures. Nothing here claims to construct them from primal bounding alone.

## 33. Open questions

The mathematical examples establish a number of distinct ways in which a relationship is retained, recovered, or newly distinguished. The general preservation argument of §30 applies when the specified operations and distinctions are retained through an injective algebraic inclusion. Other arrangements require their own account of preservation. Not every relationship is preserved under arbitrary expansion, and not every structure is required to admit every conceivable extension.

A question for further investigation is whether there is a useful general criterion for a relationship to be recoverable from different expansions — stronger than resemblance but weaker than requiring precisely the same presentation.

The Laver-table avenue, broader self-distributive systems, and full classification of local structures beyond the chosen tower remain open. The possibility of a specifically identifiable trace of primal bounding remains an interpretive hypothesis. None of these unresolved questions is represented as settled by this paper. Neither the cultural meaning nor the number of concentric rings is needed for the illustrative argument.

## Conclusion: What expansion does not change

Much of the earlier inquiry had been organized around a question of generation: once 1 obtains, how do we get everything else?

But on the account of primal bounding adopted here, we had not constituted an impoverished mathematical universe containing only the number 1. We had constituted the whole namable scope and distinguished its unity. The obtaining of 1 is its first numerical determination, not an inventory of its contents.

Generation remains a legitimate mathematical description of how determinations become available within a specified construction. The cyclic group of order four, for example, can be described by successive Contact with a generator. It can equally be described by the relationship that determines its four participants and their Contact table. The two accounts need not be opposed. What is important is that generation relative to a construction is distinguishable from creation beyond the scope of the namable.

Through the dimensional, transformational, and collective inquiries, we have encountered several mathematically precise forms of retention and further determination. An invariant can survive changes of representation. A local relationship can remain fully valid even when stronger global laws fail. A composite can acquire a periodicity different from the orders of its factors. A global constraint can be invisible to every proper coordinate projection. A larger carrier can admit further antecedents without changing the equations or distinctions already established among the old participants.

The concentric-ring illustration returns these observations to the distinction between the named and the namable. Adding a distinguishable ring makes further relationships of earlier rings distinguishable while retaining their earlier relationships in the illustration. It does not require a third primal bound or an enlargement of the namable itself.

**Mathematical expansion may be understood as the increasing distinguishability of mathematical constitution through the articulation of further determinations and their relationships.**

This is the central interpretive thesis of the investigation. The examples establish mathematical mechanisms that make the thesis fruitful; they do not establish its exclusive validity as a mathematical ontology, or derive the entirety of mathematics from primal unity. They do not turn the unnamable into a mathematical object.

The namable remains invariant. The named may grow, and so may the richness of the relationships we can distinguish among its determinations.

Whatever obtains, remains. Our work is to determine what has obtained and to be precise about what its retention means.

We began by trying to understand how everything might follow from so little. We may instead have learned that what we began with was never so little.

## References and companion materials

1. E. Buckingham, “On Physically Similar Systems; Illustrations of the Use of Dimensional Equations,” *Physical Review* 4 (1914), 345–376. [DOI](https://doi.org/10.1103/PhysRev.4.345).
2. M. J. Duff, L. B. Okun, and G. Veneziano, “Trialogue on the number of fundamental constants,” *JHEP* 03 (2002), 023. [DOI](https://doi.org/10.1088/1126-6708/2002/03/023).
3. D. W. Flater, “Redressing grievances with the treatment of dimensionless quantities in SI” (2017), [NIST publication record](https://www.nist.gov/publications/redressing-grievances-treatment-dimensionless-quantities-si); see also [“Unit one is intrusive”](https://doi.org/10.1088/1681-7575/ad4bea) (2024).
4. R. B. Brown and A. Gray, “Vector Cross Products,” *Commentarii Mathematici Helvetici* 42 (1967), [DOI](https://doi.org/10.5169/seals-32138). This is a related classification for precisely specified cross-product axioms.
5. J. C. Baez, “The Octonions,” *Bulletin of the American Mathematical Society* 39 (2002), 145–205, especially [§2.2](https://math.ucr.edu/home/baez/octonions/). Background for Hurwitz's theorem and the Cayley–Dickson sequence.
6. C. Kassel and V. Turaev, *Braid Groups* (2008), Appendix D, “Left Self-Distributive Sets,” [text](https://web.math.ucsb.edu/~bigelow/books/kasselturaev.pdf).
7. Warren Jones, *What Unity Makes Available: Explorations Following Primal Bounding*, consolidated reviewed working draft, December 12, 2026. Preceding investigation; not revised by this manuscript.

For reproduction, run `python3 verify-expansion.py` using the companion script (standard library only). The finite checks supplement the proofs and distinguish examples from universal statements.

**Review invitation:** Corrections, counterexamples, missing hypotheses, and relevant established mathematical connections are especially welcome. The philosophical account is offered as a framework for inquiry, not as a claim of priority over established mathematics.
