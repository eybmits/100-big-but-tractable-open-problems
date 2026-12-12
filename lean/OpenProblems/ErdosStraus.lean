import Std

/-! Explicit Egyptian fractions for eleven of the twelve residue classes modulo 12. -/
namespace ErdosStraus

/-- Clear the denominators of 4/n = 1/x + 1/y + 1/z, retaining all positivity conditions. -/
def Represents (n x y z : Nat) : Prop :=
  0 < n ∧ 0 < x ∧ 0 < y ∧ 0 < z ∧ 4*x*y*z = n*(y*z + x*z + x*y)

def Solvable (n : Nat) : Prop := ∃ x y z, Represents n x y z

theorem even (k : Nat) (hk : k > 0) : Solvable (2*k) := by
  refine ⟨k, 2*k, 2*k, by omega, hk, by omega, by omega, ?_⟩
  grind

theorem multiple_three (k : Nat) (hk : k > 0) : Solvable (3*k) := by
  refine ⟨k, 6*k, 6*k, by omega, hk, by omega, by omega, ?_⟩
  grind

theorem two_mod_three (k : Nat) : Solvable (3*k+2) := by
  refine ⟨3*k+2, k+1, (3*k+2)*(k+1), by omega, by omega, by omega,
    Nat.mul_pos (by omega) (by omega), ?_⟩
  grind

theorem three_mod_four (k : Nat) : Solvable (4*k+3) := by
  refine ⟨k+1, 2*(4*k+3)*(k+1), 2*(4*k+3)*(k+1), by omega, by omega,
    Nat.mul_pos (by omega) (by omega), Nat.mul_pos (by omega) (by omega), ?_⟩
  grind

/-- Only n ≡ 1 (mod 12) is left by these four constructions. -/
theorem eleven_classes (n : Nat) (hn : 2 ≤ n) (hr : n % 12 ≠ 1) : Solvable n := by
  by_cases he : n % 2 = 0
  · have h := even (n / 2) (by omega)
    rwa [show 2*(n / 2) = n by omega] at h
  by_cases ht : n % 3 = 0
  · have h := multiple_three (n / 3) (by omega)
    rwa [show 3*(n / 3) = n by omega] at h
  by_cases hs : n % 3 = 2
  · have h := two_mod_three (n / 3)
    rwa [show 3*(n / 3)+2 = n by omega] at h
  have hf : n % 4 = 3 := by omega
  have h := three_mod_four (n / 4)
  rwa [show 4*(n / 4)+3 = n by omega] at h

end ErdosStraus
