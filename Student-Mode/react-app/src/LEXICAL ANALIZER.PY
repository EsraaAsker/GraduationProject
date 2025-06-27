import re

# Define token patterns
token_patterns = [
    ('KEYWORD', r'\b(if|else|while|return|int|float|void)\b'),
    ('IDENTIFIER', r'\b[a-zA-Z_][a-zA-Z0-9_]*\b'),
    ('NUMBER', r'\b\d+\b'),
    ('OPERATOR', r'[+\-*/=]'),
    ('WHITESPACE', r'\s+'),
    ('UNKNOWN', r'.')
]

# Compile the patterns into a regular expression object
token_regex = '|'.join(f'(?P<{name}>{pattern})' for name, pattern in token_patterns)
compiled_regex = re.compile(token_regex)

def lexical_analyzer(code):
    tokens = []
    symbol_table = {}
    for match in compiled_regex.finditer(code):
        token_type = match.lastgroup
        token_value = match.group(token_type)
        if token_type != 'WHITESPACE':  # Ignore whitespace tokens
            tokens.append((token_type, token_value))
            if token_value not in symbol_table:
                symbol_table[token_value] = {'type': token_type, 'value': token_value}
    return tokens, symbol_table

def display_symbol_table(symbol_table):
    print("\nSymbol Table:")
    print(f"{'Symbol':<15} {'Type':<15} {'Value':<15}")
    print("-" * 45)
    for symbol, attributes in symbol_table.items():
        print(f"{symbol:<15} {attributes['type']:<15} {attributes['value']:<15}")

# Example usage
code = "int a = b + 3"
tokens, symbol_table = lexical_analyzer(code)
for token in tokens:
    print(f"Token: {token[0]}, Value: {token[1]}")

display_symbol_table(symbol_table)