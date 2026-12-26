"""Standalone migration of quantum_bayesian_network.ipynb."""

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
    from pgmpy.models import DiscreteBayesianNetwork
    from pgmpy.factors.discrete import TabularCPD
    from pgmpy.inference import VariableElimination
    from pgmpy.estimators import (
        MaximumLikelihoodEstimator,
        BayesianEstimator,
        HillClimbSearch,
    )

    BayesianNetwork = DiscreteBayesianNetwork

    from sklearn.metrics import (
        recall_score,
        precision_score,
        confusion_matrix,
        accuracy_score,
    )

    import logging

    import qiskit_aer as Aer
    from qiskit_aer import AerSimulator
    from qiskit import QuantumCircuit, transpile
    from qiskit.visualization import plot_histogram
    from qiskit.circuit.library import RealAmplitudes
    from qiskit_machine_learning.algorithms import VQC
    from qiskit_machine_learning.optimizers import COBYLA

    from qiskit.primitives import StatevectorSampler
    Sampler = StatevectorSampler

    import matplotlib.pyplot as plt
    import networkx as nx
    import pandas as pd
    import numpy as np

    # Purpose: Construct or analyze the probabilistic graphical model and its conditional probability tables.
    def graph_example_bn(x_size=8, y_size=4):
        # Creating a directed graph for the Bayesian Network
        G = nx.DiGraph()

        # Adding nodes
        nodes = ["A", "B", "C", "D", "E"]
        G.add_nodes_from(nodes)

        # Adding directed edges (dependencies)
        edges = [("A", "B"), ("A", "C"), ("B", "D"), ("C", "D"), ("C", "E")]
        G.add_edges_from(edges)

        # Set positions using a force-directed algorithm
        pos = nx.spring_layout(G, seed=42)  # Adding seed for consistent layout

        # Create the figure and axes
        fig, ax = plt.subplots(figsize=(x_size, y_size))

        # Draw the graph
        nx.draw(G, pos, with_labels=True, 
                node_size=2000, node_color='skyblue', 
                font_size=15, font_weight='bold', 
                edge_color="black", width=2,
                arrows=True, arrowstyle='->', arrowsize=15, ax=ax)

        # Set the title
        ax.set_title('Bayesian Network Example', fontsize=16)

        # Show the plot
        plt.show()

        # Return the figure and axes for further customization if needed
        return fig, ax


    def create_example_bn1():
        array_A = [[0.7], [0.3]]
        array_B = [[0.8, 0.4], [0.2, 0.6]]
        array_C = [[0.6, 0.2], [0.4, 0.8]]
        array_D = [[0.9, 0.6, 0.7, 0.1], [0.1, 0.4, 0.3, 0.9]]   
        array_E = [[0.7, 0.1], [0.3, 0.9]]
        # Define the structure of Bayesian model
        model = BayesianNetwork([('A', 'B'), ('A', 'C'), ('B', 'D'), ('C', 'D'), ('C', 'E')])
        # Define the conditional probability distributions (CPDs) for node A
        cpd_A = TabularCPD(variable = 'A', variable_card = 2, values = array_A)
        # Define the conditional probability distributions (CPDs) for node B
        cpd_B = TabularCPD(variable ='B', variable_card=2, values = array_B, evidence=['A'], evidence_card=[2])
        # Define the conditional probability distributions (CPDs) for node C
        cpd_C = TabularCPD(variable='C', variable_card=2, values= array_C, evidence=['A'], evidence_card=[2])
        # Define the conditional probability distributions (CPDs) for node D
        cpd_D = TabularCPD(variable = 'D', variable_card = 2,values=array_D, evidence = ['B', 'C'], evidence_card = [2, 2])
        # Define the conditional probability distributions (CPDs) for node E
        cpd_E = TabularCPD(variable = 'E', variable_card = 2, values = array_E,evidence=['C'], evidence_card=[2])
        # Adding CPDs to the model
        model.add_cpds(cpd_A, cpd_B, cpd_C, cpd_D, cpd_E)
        # Validate the model
        assert model.check_model()
        # Performing inference
        infer = VariableElimination(model)
        # Compute the probability of B given A=1
        result = infer.query(variables=['B'], evidence={'A': 1})
        return result


    def create_graph_example_bn1(x_size=8, y_size=6):
        # Creating a directed graph for the Bayesian Network
        G = nx.DiGraph()

        # Adding nodes
        nodes = ["A", "B", "C", "D", "E"]
        G.add_nodes_from(nodes)

        # Adding directed edges with weights (CPT)
        edges = [
            ("A", "B", "B|A\n0.8, 0.2 | 0.4, 0.6"),
            ("A", "C", "0.6, 0.4 | 0.2, 0.8"),
            ("B", "D", "0.9, 0.1 | 0.6, 0.4"),
            ("C", "D", "0.7, 0.3 | 0.1, 0.9"),
            ("C", "E", "0.7, 0.3 | 0.1, 0.9")
        ]

        # Add edges to the graph with weights
        for src, dst, weight in edges:
            G.add_edge(src, dst, weight=weight)

        # Manually specifying node positions
        pos = {
            "A": (0, 1),
            "B": (-1, 0),
            "C": (1, 0),
            "D": (0, -1),
            "E": (2, 0)
        }

        # Node labels (CPT representations)
        node_labels = {
            "A": "A\n0.7, 0.3",
            "B": "B\n0.8, 0.2 | 0.4, 0.6",
            "C": "C\n0.6, 0.4 | 0.2, 0.8",
            "D": "D\n0.9, 0.1 | 0.6, 0.4\n0.7, 0.3 | 0.1, 0.9",
            "E": "E\n0.7, 0.3 | 0.1, 0.9"
        }

        # Create the figure and axes
        fig, ax = plt.subplots(figsize=(x_size, y_size))

        # Draw the graph
        nx.draw(
            G, pos, with_labels=True, 
            node_size=2000, node_color='skyblue', 
            font_size=12, font_weight='bold', 
            edge_color="black", width=2,
            arrows=True, arrowstyle='->', arrowsize=20, ax=ax
        )

        # Add node labels
        nx.draw_networkx_labels(G, pos, labels=node_labels, font_size=10, font_color='black')

        # Adding edge labels (weights)
        edge_labels = nx.get_edge_attributes(G, 'weight')
        nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=10, font_color='green')

        # Set the title
        ax.set_title('Bayesian Network with Edge Weights', fontsize=14)

        # Show the plot
        plt.show()

        return fig, ax  # Returning fig and ax for further customization

    # Purpose: Define a reusable function for the calculation or visualization performed in later cells.
    # Creates a synthetic healthcare DataFrame
    def create_healthcare_df(n_samples, # Number of samples in the DataFrame
                             p_disease, # Base rate probability of having the disease
                             p_risk, # Probability of having the risk factor
                             p1, # Probability of Symptom 1 given disease
                             p2, # Probability of Symptom 2 given disease
                             p3, # Probability of Symptom 3 given disease
                             p4, # Probability of Symptom 4 given disease
                             p_positive # Probability of a positive test given disease
                            ): 
        # Generate 'Disease' and 'Risk Factor' columns
        diseases = np.random.binomial(1, p_disease, n_samples)
        #
        q_risk = 1 - p_risk # complementary probability of risk given disease
        q1 = 1 - p1 # complementary probability of symptom 1 given disease
        q2 = 1 - p2 # complementary probability of symptom 2 given disease
        q3 = 1 - p3 # complementary probability of symptom 3 given disease
        q4 = 1 - p4 # complementary probability of symptom 4 given disease
        q_positive = 1 - p_positive
        # Generate 'RiskFactors', 'Symptoms', and 'Test Result' columns based on the presence of disease
        risk_factors = [np.random.binomial(1, p_risk if d else q_risk) for d in diseases]
        symptom1 = [np.random.binomial(1, p1 if d else q1) for d in diseases]
        symptom2 = [np.random.binomial(1, p2 if d else q2) for d in diseases]
        symptom3 = [np.random.binomial(1, p3 if d else q3) for d in diseases]
        symptom4 = [np.random.binomial(1, p4 if d else q4) for d in diseases]
        test_results = [np.random.binomial(1, p_positive if d else q_positive) for d in diseases]
        # Creating the DataFrame
        df =  pd.DataFrame({'RiskFactor': risk_factors,
                            'Disease': diseases,
                            'Symptom1': symptom1,
                            'Symptom2': symptom2,
                            'Symptom3': symptom3,
                            'Symptom4': symptom4,
                            'TestResult': test_results
                           })
        return df

    # Purpose: Construct or analyze the probabilistic graphical model and its conditional probability tables.
    def run_bayesian_network(df):
        model = DiscreteBayesianNetwork([
            ('RiskFactor', 'Disease'),
            ('Disease', 'Symptom1'),
            ('Disease', 'Symptom2'),
            ('Disease', 'Symptom3'),
            ('Disease', 'TestResult')
        ])

        model.fit(df)

        inference = VariableElimination(model)

        return model, inference


    def solve_bn_model(df):
        # Structure Learning
        hc = HillClimbSearch(df.drop(columns = 'TestResult'))
        # selecting estimate method for the bayesian model
        best_model = hc.estimate(scoring_method="bic-g")
        # Creating the Bayesian Network
        model = BayesianNetwork(best_model.edges())
        # Learning CPDs using Maximum Likelihood Estimators
        model.fit(df.drop(columns='TestResult'))
        print(model)
        # Print the CPDs for each node
        for cpd in model.get_cpds():
            print("CPD of {variable}:".format(variable=cpd.variable))
            print(cpd)
        # Print the edges of the model
        print("\nEdges in the model:")
        print(model.edges())
        return model


    def print_graph_bn_solved(model):
        # Allow both BayesianModel and BayesianNetwork
        if not isinstance(model, (BayesianModel, BayesianNetwork)):
            raise ValueErrorr(f"Expected model to be a BayesianModel or BayesianNetwork, but got {type(model)}")

        if not model.nodes():
            print("The Bayesian Network has no nodes to display.")
            return

        # Create a directed graph
        nx_graph = nx.DiGraph()

        # Add nodes and edges from the Bayesian Model
        nx_graph.add_nodes_from(model.nodes())
        nx_graph.add_edges_from(model.edges())

        # Create a figure explicitly
        fig, ax = plt.subplots(figsize=(8, 6))  

        pos = nx.spring_layout(nx_graph, seed=42)  # Fix layout for better visualization
        nx.draw(nx_graph, pos, with_labels=True, node_color="lightblue", edge_color="gray", 
                node_size=2000, font_size=10, arrows=True, ax=ax)

        plt.title("Bayesian Network Graph")
        plt.show()


    def print_graph_bn_solved(model):
        if not model.nodes():
            raise ValueErrorr("The Bayesian Network has no nodes.")

        G = nx.DiGraph()
        G.add_nodes_from(model.nodes())
        G.add_edges_from([
            (u, v) for u, v in model.edges()
            if u != v
        ])

        plt.figure(figsize=(8, 6))

        pos = nx.spring_layout(G, seed=42)

        nx.draw_networkx_nodes(
            G,
            pos,
            node_size=2500,
            node_color="lightblue"
        )

        nx.draw_networkx_labels(
            G,
            pos,
            font_size=10,
            font_weight="bold"
        )

        nx.draw_networkx_edges(
            G,
            pos,
            arrows=True,
            arrowsize=20,
            arrowstyle="-|>",
            connectionstyle="arc3,rad=0.08",
            min_source_margin=15,
            min_target_margin=15
        )

        plt.axis("off")
        plt.show()

    # Purpose: Create or modify the quantum circuit and make the register structure explicit.
    def solving_bn_qml(df):
        # Set the logging level to WARNING to suppress info messages
        logging.getLogger('qiskit').setLevel(logging.WARNING)
        # Creates a sample of train labels as numpy array
        train_labels = np.array(df[['Disease']])
        # Creates a sample of train features as numpy array
        train_input = np.array(df[['Symptom1','Symptom2','Symptom3','Symptom4']])

        # Use AerSimulator instead of deprecated Aer.get_backend
        backend = AerSimulator()

        # Specify the quantum state that results in either 0 or 1
        initial_state = np.array([1/np.sqrt(2), 1/np.sqrt(2)])

        # Call classifier_report function (ensure it's correctly defined elsewhere)
        classifier_report("Random PQC", run, lambda state: pqc_classify(backend, initial_state), train_input, train_labels)

    def pqc_classify(backend, state):
        qc = QuantumCircuit(1)
        qc.initialize(state, 0)
        qc.measure_all()

        sampler = StatevectorSampler(default_shots=1024)
        job = sampler.run([qc])
        result = job.result()

        counts = result[0].data.meas.get_counts()

        prediction = max(counts, key=counts.get)

        return int(prediction, 2)

    def run(f_classify, x):
        return list(map(f_classify, x))

    def specificity(conf_matrix):
        # Add your implementation of specificity here
        tn, fp, _, _ = conf_matrix.ravel()
        return tn / (tn + fp)

    def npv(conf_matrix):
        # Add your implementation of NPV here
        tn, _, fn, _ = conf_matrix.ravel()
        return tn / (tn + fn)

    def classifier_report(name, run, classify, input_data, labels):
        cr_predictions = run(classify, input_data)
        cr_cm = confusion_matrix(labels, cr_predictions)
        cr_precision = precision_score(labels, cr_predictions, zero_division=0)
        cr_recall = recall_score(labels, cr_predictions, zero_division=0)
        cr_specificity = specificity(cr_cm)
        cr_npv = npv(cr_cm)
        cr_level = 0.25 * (cr_precision + cr_recall + cr_specificity + cr_npv)
        cr_accuracy = accuracy_score(labels, cr_predictions)
        print(f'The accuracy of the {name} classifier is {cr_accuracy:.2f}')
        print(f'The precision score of the {name} classifier is {cr_precision:.2f}')
        print(f'The recall score of the {name} classifier is {cr_recall:.2f}')
        print(f'The specificity score of the {name} classifier is {cr_specificity:.2f}')
        print(f'The npv score of the {name} classifier is {cr_npv:.2f}')
        print(f'The information level is: {cr_level:.2f}')

    def specificity(conf_matrix):
        # Add your implementation of specificity here
        tn, fp, _, _ = conf_matrix.ravel()
        return tn / (tn + fp)

    def npv(conf_matrix):
        # Add your implementation of NPV here
        tn, _, fn, _ = conf_matrix.ravel()
        return tn / (tn + fn)

    def classifier_report(name, run, classify, input_data, labels):
        cr_predictions = run(classify, input_data)
        cr_cm = confusion_matrix(labels, cr_predictions)
        cr_precision = precision_score(labels, cr_predictions)
        cr_recall = recall_score(labels, cr_predictions)
        cr_specificity = specificity(cr_cm)
        cr_npv = npv(cr_cm)
        cr_level = 0.25 * (cr_precision + cr_recall + cr_specificity + cr_npv)
        cr_accuracy = accuracy_score(labels, cr_predictions)
        print(f'The accuracy of the {name} classifier is {cr_accuracy:.2f}')
        print(f'The precision score of the {name} classifier is {cr_precision:.2f}')
        print(f'The recall score of the {name} classifier is {cr_recall:.2f}')
        print(f'The specificity score of the {name} classifier is {cr_specificity:.2f}')
        print(f'The npv score of the {name} classifier is {cr_npv:.2f}')
        print(f'The information level is: {cr_level:.2f}')

    # Purpose: Create or modify the quantum circuit and make the register structure explicit.
    def example_hadamard():
        # Set logging level to WARNING to suppress info messages
        logging.getLogger('qiskit').setLevel(logging.WARNING)
        # Create a Quantum Circuit with 2 qubits
        qc = QuantumCircuit(2)
        # Explanation translated; consult the archived notebook for the original wording.
        qc.h(0)
        # Explanation translated; consult the archived notebook for the original wording.
        qc.cx(0, 1)
        # Measure the qubits
        qc.measure_all()
        # Use the AerSimulator for execution
        simulator = AerSimulator()
        # Transpile the circuit for the simulator
        compiled_circuit = transpile(qc, simulator)
        # Run the compiled circuit on the simulator
        sim_result = simulator.run(compiled_circuit, shots=1000).result()
        # Get the measurement counts
        counts = sim_result.get_counts()
        return counts, qc

    # Purpose: Define a reusable function for the calculation or visualization performed in later cells.
    def cpd_df_analysis(df,a,b):
        tb = df.groupby([a,b]).agg(counter = (a,'count')).reset_index()
        tb['Probability'] = tb['counter'] / tb['counter'].sum()
        tb.drop(columns = 'counter', inplace = True)
        return tb

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    display(graph_example_bn(x_size = 8, y_size = 4))

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    display(create_graph_example_bn1(x_size = 12, y_size = 6))

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    result = create_example_bn1()
    print(result)

    # Purpose: Apply a Hadamard gate to create or recombine computational-basis amplitudes.
    # Run the function
    counts, qc = example_hadamard()

    # Print the measurement results
    print("Measurement Outcomes:", counts)

    # Draw the circuit
    qc.draw(output='mpl')
    display(plt.show())

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    print(qc)

    # Purpose: Measure the circuit or inspect the finite-shot outcome distribution.
    # Print the counts
    print(counts)
    display(plot_histogram(counts))

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    # Example usage
    df = create_healthcare_df(n_samples = 1000, # Number of samples in the DataFrame
                              p_disease = 0.25, # Base rate probability of having the disease
                              p_risk = 0.33, # Probability of having the risk factor
                              p1 = 0.70, # Probability of Symptom 1 given disease
                              p2 = 0.60, # Probability of Symptom 2 given disease
                              p3 = 0.65, # Probability of Symptom 2 given disease
                              p4 = 0.65, # Probability of Symptom 2 given disease
                              p_positive = 0.90 # Probability of a positive test given disease
                             )

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    display(df)

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    # Base rate probability probabilities for each feature
    display(df.mean())

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    # Probability of having the disease given a risk factor P(Disease | RiskFactor)
    display(df.groupby('RiskFactor').agg(prob_disease = ('Disease','mean')).reset_index())

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    # Probability of having the disease given a positive test result P(Disease | TestResult)
    display(df.groupby('TestResult').agg(prob_disease = ('Disease','mean')).reset_index())

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    # Probability of having the disease given the presence of Symptom1 P(Disease | Symptom1)
    display(df.groupby('Symptom1').agg(prob_disease = ('Disease','mean')).reset_index())

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    # Probability of having the disease given the presence of Symptom2 P(Disease | Symptom2)
    display(df.groupby('Symptom2').agg(prob_disease = ('Disease','mean')).reset_index())

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    # Probability of having the disease given the presence of Symptom3 P(Disease | Symptom3)
    display(df.groupby('Symptom3').agg(prob_disease = ('Disease','mean')).reset_index())

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    # Probability of having the disease given the presence of Symptom4 P(Disease | Symptom4)
    display(df.groupby('Symptom4').agg(prob_disease = ('Disease','mean')).reset_index())

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    print('P(Disease and Symptom1) =', (df['Disease'] & df['Symptom1']).mean(), '\n'
          'P(Disease and Symptom2) =', (df['Disease'] & df['Symptom2']).mean(), '\n'
          'P(Disease and Symptom3) =', (df['Disease'] & df['Symptom3']).mean(), '\n'
          'P(Disease and Symptom4) =', (df['Disease'] & df['Symptom4']).mean(), '\n'
          'P(Disease and RiskFactor) =', (df['Disease'] & df['RiskFactor']).mean(), '\n'
         )

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    # Conditional probabilities of Sympton1 given disease: P(Disease and Symptom1)
    display(cpd_df_analysis(df, a = 'Disease', b = 'Symptom1'))

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    # Conditional probabilities of Sympton2 given disease: P(Disease and Symptom2)
    display(cpd_df_analysis(df, a = 'Disease', b = 'Symptom2'))

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    # Conditional probabilities of Sympton3 given disease: P(Disease and Symptom3)
    display(cpd_df_analysis(df, a = 'Disease', b = 'Symptom3'))

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    # Conditional probabilities of Sympton4 given disease: P(Disease and Symptom4)
    display(cpd_df_analysis(df, a = 'Disease', b = 'Symptom4'))

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    # Conditional probabilities of RiskFactor given disease: P(Disease and RiskFactor)
    display(cpd_df_analysis(df, a = 'Disease', b = 'RiskFactor'))

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    # Conditional probabilities of TestResult given disease: P(Disease and TestResult)
    display(cpd_df_analysis(df, a = 'Disease', b = 'TestResult'))

    # Purpose: Construct or analyze the probabilistic graphical model and its conditional probability tables.
    result = run_bayesian_network(df)

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    print(result)

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    model = solve_bn_model(df)

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    display(print_graph_bn_solved(model))

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    display(solving_bn_qml(df))


if __name__ == "__main__":
    main()
