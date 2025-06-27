def generate_three_address_code(expression):
    # قائمة لحفظ التعليمات
    instructions = []
    temp_count = 1
    temp_values = {}  # لتخزين القيم المؤقتة المتكررة
    variables = set()

    def process_expression(expr):
        nonlocal temp_count
        expr = expr.strip()
        if isinstance(expr, (int, float)) or expr in variables:
            return expr
        elif expr in temp_values:
            return temp_values[expr]
        elif expr.startswith('(') and expr.endswith(')'):
            return process_expression(expr[1:-1])
        
        elif '+' in expr or '*' in expr or '-' in expr:
            # تقسيم التعبير إلى مكونات
            left, op, right = None, None, None
            if '+' in expr:
                op = '+'
                left, right = expr.split('+', 1)
            elif '*' in expr:
                op = '*'
                left, right = expr.split('*', 1)
            elif '-' in expr:
                op = '-'
                left, right = expr.split('-', 1)

            left = process_expression(left.strip())
            right = process_expression(right.strip())
            
            # التحقق من التكرار
            current_expr = f"{left} {op} {right}".strip()
            if current_expr in temp_values:
                return temp_values[current_expr]
            
            # إنشاء متغير مؤقت إذا لم يكن موجودًا
            temp = f'T{temp_count}'
            temp_count += 1
            instructions.append(f'{temp} = {left} {op} {right}')
            temp_values[current_expr] = temp
            return temp
        else:
            variables.add(expr)
            return expr

    # معالجة التعبير الرئيسي
    result = process_expression(expression)
    # لو التعبير فيه تعيين صريح (مثل F = ...)، نضيف السطر الأخير
    if '='  in expression:
        instructions.append(f'F = {result}')
    return instructions

# مثال من الصورة الثانية: a + a * (b - c) + (b - c) * d
expression = 'a + a * (b - c) + (b - c) * d'
three_address_code = generate_three_address_code(expression)
for instruction in three_address_code:
    print(instruction)

# مثال من الصورة الأولى: F = ((A+B*C)*(A*B*C))+C