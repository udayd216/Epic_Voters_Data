# def transform_expression(expression):
#     transformed = ""
#     for char in expression:
#         if char.isalpha():
#             transformed += str(char)
#         else:
#             transformed += char
#     return transformed

# # Example usage:
# expression = "\\( 8218 y 5 \\)"
# result = transform_expression(expression)
# print(result)

# expression = "\\( n 1 \\times s 7 n \\)"
# expression = expression.replace(" ", "")
# expression = expression.replace("(", "")
# expression = expression.replace(")", "")
# expression = expression.replace("\\", "")

# print(expression)

# val1 = ["\\( n 1 \\times s 7 n \\)", "\\( 8218 y 5 \\)", "\\( 3 d 78 t 4 \\)", "\\( 2 d y 50 s \\)",  "\\( b c 0 s 4 n \\)",  
#         "\\( 2 \\times g \\vee d a \\)","\\( 2 \\mathrm{fepca} \\)"]


x = "\\( n 1 \\times s 7 n \\)"
out_val = x.replace("\\(","").replace("\\)","").replace("\\times","x").replace(" ", "")
print(out_val)

#print(val1[0])