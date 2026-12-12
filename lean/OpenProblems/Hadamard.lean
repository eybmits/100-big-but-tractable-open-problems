import Std

/-! Sylvester's construction. Rows and columns are indexed by binary words. -/
namespace Hadamard

def Word : Nat → Type
  | 0 => Unit
  | k+1 => Bool × Word k

/-- Sum over both choices of every bit, with the empty word counted once. -/
def total : (k : Nat) → (Word k → Int) → Int
  | 0, f => f ()
  | k+1, f => total k (fun t => f (false, t)) + total k (fun t => f (true, t))

theorem order (k : Nat) : total k (fun _ => 1) = 2^k := by
  induction k with
  | zero => rfl
  | succ k ih => rw [total, ih, Int.pow_succ]; omega

/-- Double each block, changing the sign in the bottom right corner. -/
def entry : (k : Nat) → Word k → Word k → Int
  | 0, _, _ => 1
  | k+1, (a, r), (b, c) =>
    if a && b then -entry k r c else entry k r c

theorem signs (k : Nat) (r c : Word k) : entry k r c = 1 ∨ entry k r c = -1 := by
  induction k with
  | zero => exact Or.inl rfl
  | succ k ih =>
    obtain ⟨a, r⟩ := r
    obtain ⟨b, c⟩ := c
    rw [entry]
    have := ih r c
    split <;> omega

private theorem total_neg (k : Nat) (f : Word k → Int) :
    total k (fun t => -f t) = -total k f := by
  induction k with
  | zero => rfl
  | succ k ih =>
    rw [total, total, ih (fun t => f (false, t)), ih (fun t => f (true, t))]
    omega

def dot (k : Nat) (r s : Word k) : Int :=
  total k (fun c => entry k r c * entry k s c)

theorem orthogonal (k : Nat) (r s : Word k) (h : r ≠ s) : dot k r s = 0 := by
  induction k with
  | zero =>
    change Unit at r s
    exact (h (Subsingleton.elim r s)).elim
  | succ k ih =>
    obtain ⟨a, r⟩ := r
    obtain ⟨b, s⟩ := s
    unfold dot
    rw [total]
    cases a <;> cases b <;> simp [entry, Int.neg_mul, Int.mul_neg, total_neg, Int.add_right_neg]
    all_goals
      have hrs : r ≠ s := fun e => h (by rw [e])
      have hz := ih r s hrs
      unfold dot at hz
      rw [hz, Int.add_zero]

theorem sylvester (k : Nat) :
    total k (fun _ => 1) = 2^k ∧
    (∀ r c, entry k r c = 1 ∨ entry k r c = -1) ∧
    (∀ r s, r ≠ s → dot k r s = 0) :=
  ⟨order k, signs k, orthogonal k⟩

end Hadamard
