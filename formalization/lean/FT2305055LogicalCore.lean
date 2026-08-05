/-!
FT-2305055 logical-core milestone.

This file deliberately contains no complex analysis.  It kernel-checks only the
set-theoretic factorization facts used at the two ends of the proposed proof:

* an injective map admits factorization of every function through its literal
  image;
* a function separating a nontrivial fiber cannot factor through that image;
* therefore any eligible fiber-separating witness disproves the corresponding
  abstract atom predicate.

It is not a formalization of Rubel's theorem or of the Runge--Rouche
surjectivization theorem.
-/

universe u v w

namespace FT2305055

variable {X : Type u} {Y : Type v} {Z : Type w}

/-- The literal image type of `alpha`. -/
def Image (alpha : X -> Y) := {y : Y // Exists fun x => alpha x = y}

/-- The canonical map from the source to the literal image. -/
def toImage (alpha : X -> Y) (x : X) : Image alpha :=
  ⟨alpha x, ⟨x, rfl⟩⟩

/-- Pure set-theoretic factorization through the literal image. -/
def FactorsThroughImage (alpha : X -> Y) (f : X -> Z) : Prop :=
  Exists fun phi : Image alpha -> Z => forall x, f x = phi (toImage alpha x)

/-- A witness separates a nontrivial fiber of `alpha`. -/
def FiberSeparates (alpha : X -> Y) (f : X -> Z) : Prop :=
  Exists fun x => Exists fun x' =>
    x ≠ x' /\ alpha x = alpha x' /\ f x ≠ f x'

/-- Abstract atom predicate, parameterized by the eligibility condition.
For the analytic problem, eligibility packages holomorphicity and orderedness. -/
def AtomLike (alpha : X -> Y) (Eligible : (X -> Z) -> Prop) : Prop :=
  forall f, Eligible f -> FactorsThroughImage alpha f

theorem not_factorsThrough_of_fiberSeparates
    {alpha : X -> Y} {f : X -> Z} (hsep : FiberSeparates alpha f) :
    Not (FactorsThroughImage alpha f) := by
  intro hfac
  rcases hfac with ⟨phi, hphi⟩
  rcases hsep with ⟨x, x', _, hxx', hfx⟩
  apply hfx
  rw [hphi x, hphi x']
  apply congrArg phi
  apply Subtype.ext
  exact hxx'

theorem not_atomLike_of_eligible_fiberSeparator
    {alpha : X -> Y} {Eligible : (X -> Z) -> Prop} {f : X -> Z}
    (hf : Eligible f) (hsep : FiberSeparates alpha f) :
    Not (AtomLike alpha Eligible) := by
  intro hatom
  exact not_factorsThrough_of_fiberSeparates hsep (hatom f hf)

noncomputable def inverseOnImage (alpha : X -> Y) (y : Image alpha) : X :=
  Classical.choose y.property

theorem inverseOnImage_toImage
    {alpha : X -> Y} (halpha : Function.Injective alpha) (x : X) :
    inverseOnImage alpha (toImage alpha x) = x := by
  apply halpha
  exact Classical.choose_spec (toImage alpha x).property

theorem factorsThroughImage_of_injective
    {alpha : X -> Y} (halpha : Function.Injective alpha) (f : X -> Z) :
    FactorsThroughImage alpha f := by
  refine ⟨fun y => f (inverseOnImage alpha y), ?_⟩
  intro x
  change f x = f (inverseOnImage alpha (toImage alpha x))
  rw [inverseOnImage_toImage halpha x]

theorem atomLike_of_injective
    {alpha : X -> Y} (halpha : Function.Injective alpha)
    (Eligible : (X -> Z) -> Prop) : AtomLike alpha Eligible := by
  intro f _
  exact factorsThroughImage_of_injective halpha f

end FT2305055
