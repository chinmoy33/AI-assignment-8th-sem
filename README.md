# Artificial Intelligence Projects Collection

This repository contains three Artificial Intelligence projects demonstrating classical AI search algorithms and probabilistic reasoning techniques.

---

# Projects Included

## 1. Tic-Tac-Toe AI using Minimax Algorithm

An implementation of the Minimax Search Algorithm where a human player competes against an AI opponent.

### Objective

The objective of this project is to demonstrate how adversarial search can be used to create an optimal game-playing agent.

### Features

* Human vs AI gameplay
* AI uses Minimax algorithm
* Optimal move selection
* Board visualization after every move
* Win, lose, and draw detection

### Concepts Demonstrated

* Game Trees
* Adversarial Search
* Minimax Algorithm
* Utility Evaluation Functions
* Decision Making Under Competition

### How to Run

```bash
python tic_tac_toe.py
```

---

## 2. Alpha-Beta Pruning Visualizer

A graphical visualization tool demonstrating Alpha-Beta Pruning in Minimax Search.

### Objective

The objective of this project is to visually explain how Alpha-Beta pruning reduces the number of nodes evaluated during game tree search.

### Features

* Graphical tree visualization using Tkinter
* Custom tree construction
* Demo tree generation
* Alpha and Beta value tracking
* Step-by-step execution
* Automatic execution mode
* Traversal logging panel
* Node color visualization

### Node Colors

| Color  | Meaning           |
| ------ | ----------------- |
| Yellow | Currently Visited |
| Green  | Evaluated         |
| Red    | Pruned            |

### Concepts Demonstrated

* Minimax Search
* Alpha-Beta Pruning
* Search Space Reduction
* Tree Traversal
* AI Decision Optimization

### How to Run

```bash
python alpha_beta_visualizer.py
```

### Example Input

Tree Structure:

```text
1 3 2 2 2 2 1 2 1 1 2
```

Leaf Values:

```text
5 6 7 4 5 3 1 2 1
```

---

## 3. Weather Prediction using Hidden Markov Model

An implementation of the Hidden Markov Model (HMM) using the Viterbi Algorithm to determine the most likely sequence of hidden weather states.

### Objective

The objective of this project is to demonstrate probabilistic reasoning and sequential prediction using Hidden Markov Models.

### Features

* Hidden Markov Model implementation
* Viterbi Algorithm
* Weather state prediction
* State transition modeling
* Emission probability modeling
* Probability visualization using Matplotlib

### Hidden States

```text
Sunny
Rainy
```

### Observable Events

```text
Walk
Shop
Clean
```

### Concepts Demonstrated

* Hidden Markov Models
* Viterbi Algorithm
* Probabilistic Inference
* Dynamic Programming
* Sequential Prediction

### Generated Output

The program generates:

1. Predicted hidden weather states
2. State probability matrix
3. Probability graph

Example graph output:

```text
hmm_probability_plot.png
```

### How to Run

```bash
python weather_prediction_hmm.py
```

---

# Technologies Used

* Python 3.x
* Tkinter
* NumPy
* Matplotlib

---

# Installation

Clone the repository:

```bash
git clone https://github.com/your-username/artificial-intelligence-projects.git
```

Navigate into the project directory:

```bash
cd artificial-intelligence-projects
```

Install dependencies:

```bash
pip install numpy matplotlib
```

---

# Suggested Repository Structure

```text
Artificial-Intelligence-Projects/
│
├── TicTacToe-Minimax/
│   ├── tic_tac_toe.py
│   └── README.md
│
├── AlphaBeta-Pruning-Visualizer/
│   ├── alpha_beta_visualizer.py
│   └── README.md
│
├── Weather-Prediction-HMM/
│   ├── weather_prediction_hmm.py
│   ├── hmm_probability_plot.png
│   └── README.md
│
└── README.md
```

---

# Learning Outcomes

These projects demonstrate several foundational Artificial Intelligence techniques:

* Adversarial Search
* Minimax Algorithm
* Alpha-Beta Pruning
* Game Tree Evaluation
* Hidden Markov Models
* Viterbi Algorithm
* Dynamic Programming
* Probabilistic Reasoning
* Decision Making in AI

---

# Author

Chinmoy Sharma

8th Semester , Roll No. 220710007021

Department of Computer Science and Engineering
