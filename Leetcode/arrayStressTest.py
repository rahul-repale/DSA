import random

def test(optimal_solution, brute_force):
  try:
    for i in range(10000):
      n = random.randint(1, 15)
      nums = [random.randint(-5, 5) for _ in range(n)]
      
      result = optimal_solution(nums[:])
      expected_result = brute_force(nums[:])
      
      result_sum = sum(result) if result else None
      
      if result_sum != expected_result:
        print(f"MISMATCH: nums={nums} -> got {result_sum}, expected {expected_result}")
        break
  except:
    print()