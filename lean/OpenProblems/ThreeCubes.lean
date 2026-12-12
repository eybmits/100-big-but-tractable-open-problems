import Std

/-! The local obstruction for the sum of three integer cubes. -/
namespace ThreeCubes

theorem cube_mod_nine (x : Int) :
    x^3 % 9 = 0 ∨ x^3 % 9 = 1 ∨ x^3 % 9 = 8 := by
  have reduce : x^3 % 9 = (x % 9)^3 % 9 := by
    simp only [Int.pow_succ, Int.pow_zero, Int.one_mul]
    rw [Int.mul_emod, Int.mul_emod x x, Int.mul_emod (x % 9 * (x % 9)), Int.mul_emod (x % 9) (x % 9)]
    simp
  rw [reduce]
  have h : x % 9 = 0 ∨ x % 9 = 1 ∨ x % 9 = 2 ∨ x % 9 = 3 ∨ x % 9 = 4 ∨
      x % 9 = 5 ∨ x % 9 = 6 ∨ x % 9 = 7 ∨ x % 9 = 8 := by omega
  rcases h with h | h | h | h | h | h | h | h | h <;> rw [h] <;> decide

/-- A sum of three cubes misses the two classes ±4 modulo 9. -/
theorem obstruction (x y z : Int) :
    (x^3 + y^3 + z^3) % 9 ≠ 4 ∧ (x^3 + y^3 + z^3) % 9 ≠ 5 := by
  have hx := cube_mod_nine x
  have hy := cube_mod_nine y
  have hz := cube_mod_nine z
  omega

end ThreeCubes
