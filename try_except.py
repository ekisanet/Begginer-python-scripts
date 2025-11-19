def safe_divide(numerator,denominator):
      try:  return numerator/denominator

      except ZeroDivisionError:
          print("Please enter a valid value")
          return None
try:
      result=safe_divide(5,0)
      print(result)
except Exception as e:
      print(f"Ekisa EERROR OCCURRED {e}")

