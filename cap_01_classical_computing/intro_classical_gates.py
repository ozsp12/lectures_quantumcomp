"""Standalone migration of intro_classical_gates.ipynb."""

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

    # Purpose: Define a reusable function for the calculation or visualization performed in later cells.
    # Function to simulate OR Gate
    def OR(a, b):
        return a | b

    # Function to simulate AND Gate
    def AND(a, b):
        return a & b

    # Function to simulate NOT Gate
    def NOT(a):
        return ~a+2

    # Function to simulate NAND Gate
    def NAND(a, b):
        return int(not(a and b))

    # Function to simulate NOR Gate
    def NOR(a, b):
        return int(not(a or b))

    # Function to simulate XOR Gate
    def XOR(a, b):
        return int(a ^ b)

    # Function to simulate XNOR Gate
    def XNOR(a, b):
        return int(not(a ^ b))

    def circuit1(a, b, c):
        return int(a and b or not c)

    def circuit2(a, b, c):
        return int(a and not(b or c))

    def circuit3(a, b, c):
        return int(XNOR(a and b, not(a or not c)))

    # Purpose: Define a reusable function for the calculation or visualization performed in later cells.
    def print_classgates():
        test_inputs = np.array(list(product([0, 1], repeat=2)))
        df_input = pd.DataFrame({'a':test_inputs[:,0], 'b':test_inputs[:,1]})
        # Results
        results = {
            "NOT(a)": [NOT(a[0]) for a in test_inputs],
            "AND(a,b)": [AND(a[0], a[1]) for a in test_inputs],
            "OR(a,b)": [OR(a[0], a[1]) for a in test_inputs],
            "XOR(a,b)": [XOR(a[0], a[1]) for a in test_inputs],
            "NAND(a,b)": [NAND(a[0], a[1]) for a in test_inputs],
            "NOR(a,b)": [NOR(a[0], a[1]) for a in test_inputs],
            "XNOR(a,b)": [XNOR(a[0], a[1]) for a in test_inputs],
                    }
        df_output = pd.DataFrame(results)
        df = df_input.join(df_output)
        return df

    def print_circuits():
        test_inputs = np.array(list(product([0, 1], repeat=3)))
        df_input = pd.DataFrame({'a':test_inputs[:,0], 'b':test_inputs[:,1],'c':test_inputs[:,2]})
        out = {'Circ1':[circuit1(a[0],a[1],a[2]) for a in test_inputs],
               'Circ2':[circuit2(a[0],a[1],a[2]) for a in test_inputs],
               'Circ3':[circuit3(a[0],a[1],a[2]) for a in test_inputs],
              }
        df = df_input.join(pd.DataFrame(out))
        return df

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    # generates 2-uples with test inputs
    test_inputs = list(product([0, 1], repeat=2))
    # runs the function to generate classical gates outputs
    df1 = print_classgates()
    df2 = print_circuits()

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    display(df1)

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    display(df2)


if __name__ == "__main__":
    main()
