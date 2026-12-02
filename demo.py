from validator import UserInputValidator

validator1 = UserInputValidator()
validator2 = UserInputValidator()

values1 = ["5", "-3", "0", "12", "abc", "2.5"]
values2 = ["10", "20", "-7", "hello", "3", "0"]

result1 = validator1.validate_positive_integers(values1)
result2 = validator2.validate_positive_integers(values2)

print("Result 1:", result1)
print("Result 2:", result2)