import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
from sklearn.neural_network import MLPClassifier
from sklearn.preprocessing import MinMaxScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

def create_dataset(num_samples, noise):
    """Generates a non-linear synthetic dataset."""
    X = np.random.rand(num_samples, 2) * 2 - 1
    y = (np.sin(X[:, 0] * 5) + np.cos(X[:, 1] * 5) > 0).astype(int)
    
    # Add noise
    X += np.random.normal(scale=noise, size=X.shape)
    
    # Scale the data
    scaler = MinMaxScaler()
    X_scaled = scaler.fit_transform(X)
    return X_scaled, y

def plot_decision_boundary(model, X, y):
    """Plots the decision boundary of the neural network."""
    x_min, x_max = X[:, 0].min() - 0.1, X[:, 0].max() + 0.1
    y_min, y_max = X[:, 1].min() - 0.1, X[:, 1].max() + 0.1
    xx, yy = np.meshgrid(np.arange(x_min, x_max, 0.01),
                         np.arange(y_min, y_max, 0.01))
    
    Z = model.predict(np.c_[xx.ravel(), yy.ravel()])
    Z = Z.reshape(xx.shape)
    
    fig, ax = plt.subplots()
    ax.contourf(xx, yy, Z, alpha=0.3, cmap=plt.cm.coolwarm)
    ax.scatter(X[:, 0], X[:, 1], c=y, cmap=plt.cm.coolwarm, edgecolor='k')
    ax.set_title("Neural Network Decision Boundary")
    st.pyplot(fig)

# --- Streamlit App Layout ---
st.title("Interactive Neural Network Explorer")
st.write(
    "Adjust the hyperparameters and see how they affect a simple neural network's "
    "decision boundary on a synthetic dataset."
)

# --- Sidebar for user controls ---
st.sidebar.header("Hyperparameters")

# User inputs
num_samples = st.sidebar.slider("Number of Samples", 100, 1000, 500)
noise_level = st.sidebar.slider("Noise Level", 0.0, 0.5, 0.1)
hidden_layers_str = st.sidebar.text_input("Hidden Layers (e.g., '10, 10, 10')", "10, 10")
max_iter = st.sidebar.slider("Maximum Iterations", 50, 500, 200)
learning_rate = st.sidebar.slider("Learning Rate", 0.001, 0.1, 0.01, step=0.001)

# Process hidden layers input
try:
    hidden_layer_sizes = tuple(int(x) for x in hidden_layers_str.split(','))
except ValueError:
    st.sidebar.error("Invalid input for hidden layers. Please enter comma-separated numbers.")
    hidden_layer_sizes = (10, 10)

# --- Main content ---
if st.button("Train and Visualize"):
    # Generate data
    X, y = create_dataset(num_samples, noise_level)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # Train the neural network
    model = MLPClassifier(
        hidden_layer_sizes=hidden_layer_sizes,
        max_iter=max_iter,
        learning_rate_init=learning_rate,
        activation='relu',
        solver='adam',
        random_state=42,
        tol=1e-4,
        verbose=False
    )
    
    st.info("Training neural network...")
    model.fit(X_train, y_train)
    st.success("Training complete!")

    # Evaluate the model
    train_accuracy = accuracy_score(y_train, model.predict(X_train))
    test_accuracy = accuracy_score(y_test, model.predict(X_test))

    # Display results
    col1, col2 = st.columns(2)
    with col1:
        st.metric(label="Training Accuracy", value=f"{train_accuracy:.2f}")
    with col2:
        st.metric(label="Testing Accuracy", value=f"{test_accuracy:.2f}")

    # Plot the decision boundary
    plot_decision_boundary(model, X, y)
