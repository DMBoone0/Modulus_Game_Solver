from itertools import permutations

# Get all the initial values

# Get modulus
modulus :int
valid_mod = False
while not valid_mod:
    try:
        modulus = int(input('Enter your modulus:\n>> '))
        valid_mod = True
    except:
        print('Please input an integer')

# Get numbers
numbers :list
valid_numbers = False
while not valid_numbers:
    try:
        numbers = [int(num) for num in input('Enter space separated integers:\n>> ').split(' ')]
        valid_numbers = True
    except:
        print('There was a problem with your input. Try again.')

if len(numbers) == 1:
    print(f'Only one number. Closest can only be {numbers[0] % modulus}')
    quit()

# Get operators
while True:
    operators = input('Enter space separated operators.\n' \
    'Valid operators are "+", "-", "*", and "i" (i is for mult. inverse)\n'
    '>> ').split(' ')
    
    all_valid = True
    unary_op_count = 0
    for operator in operators:
        this_valid = operator == '+' or operator == '-' or operator == '*' or operator == 'i'
        all_valid = all_valid and this_valid
        unary_op_count = unary_op_count + 1 if operator == 'i' else unary_op_count

        if not this_valid:
            print(f'invalid operator {operator}')
    if len(operators) - unary_op_count != len(numbers) - 1:
        print('Invalid number of operators')
        all_valid = False

    if all_valid:
        break

# Get goal
goal :int
valid_goal = False
while not valid_goal:
    try:
        goal = int(input('Enter your goal integer:\n>> '))
        valid_goal = True
    except:
        print('Please input an integer')

# Function for multiplicative inverses
def inverse(base: int) -> int | None:
    t = 0
    r = modulus
    new_t = 1
    new_r = base if base > 0 else base % modulus

    while new_r != 0:
        quotient = r // new_r
        (t, new_t) = (new_t, t - quotient * new_t)
        (r, new_r) = (new_r, r - quotient * new_r)
    
    if r > 1: return None
    if t < 0: t = t + modulus
    return t

# Brute Force

# abs(result - goal) => postfix formulas to get result
result_dict :dict[int, list[str]] = {}

def solve_perm (num_perm, op_perm, result, formula):
    # Error handling
    if (len(op_perm) == 0 and len(num_perm) != 0) or (len(num_perm) == 0 and len(op_perm) > 1):
        raise ValueError('There was an imbalance between the number of operators and operands')
    elif (len(num_perm) == 0 and len(op_perm) > 1) and op_perm[0] != 'i':
        raise ValueError('There was a dangling operator that was not unary')
    
    # Base case, no numbers left
    if len(num_perm) == 0:
        if len(op_perm) == 0:
            return result, formula
        else:
            return inverse(result), f'{formula} i'
        
    # Recursive case, apply next operation
    if op_perm[0] == 'i':
        result = inverse(result)
        if result is None:
            # Early return for non-extant inverse
            return None, formula
        else:
            formula = f'{formula} i'
            return solve_perm(num_perm, op_perm[1:], result, formula)
    else:
        formula = f'{formula} {num_perm[0]}'
        match op_perm[0]:
            case '+':
                result += num_perm[0]
                formula = f'{formula} +'
            case '-':
                result -= num_perm[0]
                formula = f'{formula} -'
            case '*':
                result *= num_perm[0]
                formula = f'{formula} *'
        return solve_perm(num_perm[1:], op_perm[1:], result, formula)

num_perms = set(permutations(numbers))
op_perms = set(permutations(operators))

for num_perm in num_perms:
    for op_perm in op_perms:
        # Preload result and formula
        init_value = num_perm[0]
        init_formula = f'{init_value}'

        result, formula = solve_perm(num_perm[1:], op_perm, init_value, init_formula)

        if result is not None:
            diff = abs((result % modulus) - goal)
            result_dict.setdefault(diff, []).append(formula)

closest = sorted(result_dict.keys())[0]
print(f'The closest to the goal is {"exactly on it" if closest == 0 else f"+/- {closest}"}')
print('The formulas to get there are:')
for formula in result_dict[closest]:
    print(formula)
# print('Valid formulas are:')
# for key in result_dict.keys():
#     print(f'---- {key} -----')
#     for formula in result_dict[key]:
#         print(formula)