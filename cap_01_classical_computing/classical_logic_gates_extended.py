"""Standalone migration of classical_logic_gates_extended.ipynb."""

from pathlib import Path

def display(value):
    """Print notebook output or save generated figures under artifacts/."""
    if hasattr(value, "savefig"):
        folder = Path(__file__).resolve().parent / "artifacts"
        folder.mkdir(exist_ok=True)
        stem = Path(__file__).stem
        n = 1
        while (folder / f"{stem}_{n:03d}.png").exists():
            n += 1
        value.savefig(folder / f"{stem}_{n:03d}.png", bbox_inches="tight")
    elif hasattr(value, "data") and type(value).__name__ == "Markdown":
        print(value.data)
    elif value is not None:
        print(value)


def main():
    # Purpose: Import the numerical, visualization, and quantum-computing libraries used below.
    from itertools import product
    import pandas as pd
    import numpy as np

    import pyzx
    import schemdraw
    import schemdraw.logic as logic
    from schemdraw.parsing import logicparse

    # ============================
    # Explanation translated; consult the archived notebook for the original wording.
    # ============================

    # Explanation translated; consult the archived notebook for the original wording.
    def OR(a, b):
        return a | b

    # Explanation translated; consult the archived notebook for the original wording.
    def AND(a, b):
        return a & b

    # Explanation translated; consult the archived notebook for the original wording.
    # Explanation translated; consult the archived notebook for the original wording.
    def NOT(a):
        return ~a + 2

    # Explanation translated; consult the archived notebook for the original wording.
    # Retorna 0 apenas quando a = 1 e b = 1
    def NAND(a, b):
        return int(not(a and b))

    # Explanation translated; consult the archived notebook for the original wording.
    # Retorna 1 apenas quando a = 0 e b = 0
    def NOR(a, b):
        return int(not(a or b))

    # Explanation translated; consult the archived notebook for the original wording.
    def XOR(a, b):
        return int(a ^ b)

    # Explanation translated; consult the archived notebook for the original wording.
    # Explanation translated; consult the archived notebook for the original wording.
    def XNOR(a, b):
        return int(not (a ^ b))


    # ============================
    # Explanation translated; consult the archived notebook for the original wording.
    # ============================

    # Explanation translated; consult the archived notebook for the original wording.
    # Explanation translated; consult the archived notebook for the original wording.
    def circuit1(a, b, c):
        return int(a and b or not c)

    # Explanation translated; consult the archived notebook for the original wording.
    # Explanation translated; consult the archived notebook for the original wording.
    def circuit2(a, b, c):
        return int(a and not (b or c))

    # Explanation translated; consult the archived notebook for the original wording.
    # Explanation translated; consult the archived notebook for the original wording.
    # XNOR( a AND b , NOT (a OR NOT c) )
    def circuit3(a, b, c):
        return int(XNOR(a and b, not (a or not c)))


    # ============================
    # Explanation translated; consult the archived notebook for the original wording.
    # ============================
    def print_classgates():
        # Explanation translated; consult the archived notebook for the original wording.
        test_inputs = np.array(list(product([0, 1], repeat=2)))
        # Explanation translated; consult the archived notebook for the original wording.
        df_input = pd.DataFrame({
            'a': test_inputs[:, 0],
            'b': test_inputs[:, 1]
        })
        # Explanation translated; consult the archived notebook for the original wording.
        results = {
            "NOT(a)":   [NOT(a[0]) for a in test_inputs],
            "AND(a,b)": [AND(a[0], a[1]) for a in test_inputs],
            "OR(a,b)":  [OR(a[0], a[1]) for a in test_inputs],
            "XOR(a,b)": [XOR(a[0], a[1]) for a in test_inputs],
            "NAND(a,b)":[NAND(a[0], a[1]) for a in test_inputs],
            "NOR(a,b)": [NOR(a[0], a[1]) for a in test_inputs],
            "XNOR(a,b)":[XNOR(a[0], a[1]) for a in test_inputs],
        }
        # Explanation translated; consult the archived notebook for the original wording.
        df_output = pd.DataFrame(results)
        df = df_input.join(df_output)
        return df


    # ============================
    # Explanation translated; consult the archived notebook for the original wording.
    # ============================
    def print_circuits():
        # Explanation translated; consult the archived notebook for the original wording.
        test_inputs = np.array(list(product([0, 1], repeat=3)))
        # Explanation translated; consult the archived notebook for the original wording.
        df_input = pd.DataFrame({
            'a': test_inputs[:, 0],
            'b': test_inputs[:, 1],
            'c': test_inputs[:, 2]
        })
        # Explanation translated; consult the archived notebook for the original wording.
        out = {
            'Circ1': [circuit1(a[0], a[1], a[2]) for a in test_inputs],
            'Circ2': [circuit2(a[0], a[1], a[2]) for a in test_inputs],
            'Circ3': [circuit3(a[0], a[1], a[2]) for a in test_inputs],
        }
        # Explanation translated; consult the archived notebook for the original wording.
        df = df_input.join(pd.DataFrame(out))
        return df

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    # Explanation translated; consult the archived notebook for the original wording.
    # Explanation translated; consult the archived notebook for the original wording.
    df1 = print_classgates()
    display(df1)

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    print("A | Output")
    for a in [0, 1]:
        res = 1 if a == 0 else 0
        print(f"{a} |   {res}")

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    print("A B | Output")
    for a in [0, 1]:
        for b in [0, 1]:
            res = a & b
            print(f"{a} {b} |   {res}")

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    print("A B | Output")
    for a in [0, 1]:
        for b in [0, 1]:
            res = 0 if a & b else 1
            print(f"{a} {b} |   {res}")

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    print("A B | Output")
    for a in [0, 1]:
        for b in [0, 1]:
            res = a | b
            print(f"{a} {b} |   {res}")

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    print("A B | Output")
    for a in [0, 1]:
        for b in [0, 1]:
            res = 0 if a | b else 1
            print(f"{a} {b} |   {res}")

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    print("A B | Output")
    for a in [0, 1]:
        for b in [0, 1]:
            res = a ^ b
            print(f"{a} {b} |   {res}")

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    print("A B | Output")
    for a in [0, 1]:
        for b in [0, 1]:
            res = 1 if a == b else 0
            print(f"{a} {b} |   {res}")

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    # Explanation translated; consult the archived notebook for the original wording.
    # Explanation translated; consult the archived notebook for the original wording.
    df2 = print_circuits()
    display(df2)

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    # Explanation translated; consult the archived notebook for the original wording.
    abc = np.array(list(product([0,1], repeat = 3)))
    df = pd.DataFrame({'a': abc[:, 0], 
                       'b': abc[:, 1], 
                       'c': abc[:, 2],
                       'b or c': [int(v[1] or v[2]) for v in abc],
                       'not (b or c)': [int(not(v[1] or v[2])) for v in abc],
                       'a and not (b or c)': [int(v[0] and not(v[1] or v[2])) for v in abc]
                      })
    display(df)

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    display(logic.Not().label('NOT'))

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    display(logic.And().label('AND'))

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    display(logic.Nand().label('NAND'))

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    display(logic.Or().label('OR'))

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    display(logic.Nor().label('NOR'))

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    display(logic.Xor().label('XOR'))

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    display(logic.Xnor().label('XNOR'))

    # Purpose: Render the current mathematical object, circuit, or numerical result.
    with schemdraw.Drawing() as d:
        d += logic.And().label('AND')
        d += logic.Not().right().label('NOT')
        d.draw()

    # Purpose: Render the current mathematical object, circuit, or numerical result.
    # Draws the circuit for F = (A and B) or C
    with logicparse('(A and B) or C', outlabel='$D$') as d:
        # d.draw() or d.save('boolean_circuit.svg')
        pass

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    d = logicparse('not (not a or not b)', outlabel='$c$')
    display(d)

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    d = logicparse('(a and b) or (not c)', outlabel='$d$')
    display(d)

    # Purpose: Import the numerical, visualization, and quantum-computing libraries used below.
    import pyzx

    qubit_amount = 5
    gate_count = 8

    # Generate a random circuit of Clifford+T gates
    circuit = pyzx.generate.cliffordT(qubit_amount, gate_count)

    # Draw the circuit (works well in a Jupyter environment)
    display(pyzx.draw(circuit))


if __name__ == "__main__":
    main()
