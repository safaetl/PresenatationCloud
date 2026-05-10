import matplotlib.pyplot as plt
import numpy as np

# Example 1: Simple Line Plot
def line_plot():
    """Create a simple line plot"""
    x = np.linspace(0, 10, 100)
    y = np.sin(x)
    
    plt.figure(figsize=(10, 6))
    plt.plot(x, y, label='sin(x)', linewidth=2, color='blue')
    plt.xlabel('X axis')
    plt.ylabel('Y axis')
    plt.title('Simple Line Plot')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.show()


# Example 2: Bar Chart
def bar_chart():
    """Create a bar chart"""
    categories = ['A', 'B', 'C', 'D', 'E']
    values = [23, 45, 56, 78, 32]
    
    plt.figure(figsize=(10, 6))
    plt.bar(categories, values, color='skyblue', edgecolor='navy')
    plt.xlabel('Categories')
    plt.ylabel('Values')
    plt.title('Bar Chart Example')
    plt.grid(axis='y', alpha=0.3)
    plt.show()


# Example 3: Scatter Plot
def scatter_plot():
    """Create a scatter plot"""
    np.random.seed(42)
    x = np.random.randn(100)
    y = np.random.randn(100)
    colors = np.random.rand(100)
    
    plt.figure(figsize=(10, 6))
    scatter = plt.scatter(x, y, c=colors, cmap='viridis', s=100, alpha=0.6, edgecolors='black')
    plt.xlabel('X axis')
    plt.ylabel('Y axis')
    plt.title('Scatter Plot with Color Map')
    plt.colorbar(scatter, label='Color Values')
    plt.grid(True, alpha=0.3)
    plt.show()


# Example 4: Multiple Subplots
def multiple_subplots():
    """Create multiple subplots in one figure"""
    x = np.linspace(0, 10, 100)
    
    fig, axes = plt.subplots(2, 2, figsize=(12, 10))
    
    # Subplot 1: Line plot
    axes[0, 0].plot(x, np.sin(x), 'b-', linewidth=2)
    axes[0, 0].set_title('sin(x)')
    axes[0, 0].grid(True, alpha=0.3)
    
    # Subplot 2: Cosine plot
    axes[0, 1].plot(x, np.cos(x), 'r-', linewidth=2)
    axes[0, 1].set_title('cos(x)')
    axes[0, 1].grid(True, alpha=0.3)
    
    # Subplot 3: Exponential plot
    axes[1, 0].plot(x, np.exp(x/10), 'g-', linewidth=2)
    axes[1, 0].set_title('exp(x/10)')
    axes[1, 0].grid(True, alpha=0.3)
    
    # Subplot 4: Histogram
    data = np.random.normal(100, 15, 1000)
    axes[1, 1].hist(data, bins=30, color='purple', alpha=0.7, edgecolor='black')
    axes[1, 1].set_title('Histogram')
    axes[1, 1].grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.show()


# Example 5: Pie Chart
def pie_chart():
    """Create a pie chart"""
    sizes = [30, 25, 20, 15, 10]
    labels = ['Python', 'JavaScript', 'Java', 'C++', 'Others']
    colors = ['#ff9999', '#66b3ff', '#99ff99', '#ffcc99', '#ff99cc']
    explode = (0.1, 0, 0, 0, 0)
    
    plt.figure(figsize=(10, 8))
    plt.pie(sizes, explode=explode, labels=labels, colors=colors, autopct='%1.1f%%',
            shadow=True, startangle=90)
    plt.title('Programming Languages Usage')
    plt.axis('equal')
    plt.show()


# Example 6: Histogram
def histogram():
    """Create a histogram"""
    data = np.random.normal(0, 1, 10000)
    
    plt.figure(figsize=(10, 6))
    plt.hist(data, bins=50, color='skyblue', edgecolor='black', alpha=0.7)
    plt.xlabel('Values')
    plt.ylabel('Frequency')
    plt.title('Normal Distribution Histogram')
    plt.grid(True, alpha=0.3)
    plt.show()


# Example 7: Box Plot
def box_plot():
    """Create a box plot"""
    data = [np.random.normal(0, std, 100) for std in range(1, 5)]
    
    plt.figure(figsize=(10, 6))
    plt.boxplot(data, labels=['Std=1', 'Std=2', 'Std=3', 'Std=4'])
    plt.ylabel('Values')
    plt.title('Box Plot Example')
    plt.grid(True, alpha=0.3, axis='y')
    plt.show()


# Example 8: Heatmap
def heatmap():
    """Create a heatmap"""
    data = np.random.rand(10, 10)
    
    plt.figure(figsize=(10, 8))
    im = plt.imshow(data, cmap='hot', interpolation='nearest')
    plt.colorbar(im, label='Values')
    plt.title('Heatmap Example')
    plt.xlabel('X axis')
    plt.ylabel('Y axis')
    plt.show()


if __name__ == '__main__':
    # Uncomment the function you want to run
    
    # line_plot()
    # bar_chart()
    # scatter_plot()
    # multiple_subplots()
    # pie_chart()
    # histogram()
    # box_plot()
    # heatmap()
    
    # Run all examples (comment out if you prefer to run individually)
    print("Running matplotlib examples...")
    print("1. Line Plot")
    line_plot()
    print("2. Bar Chart")
    bar_chart()
    print("3. Scatter Plot")
    scatter_plot()
    print("4. Multiple Subplots")
    multiple_subplots()
    print("5. Pie Chart")
    pie_chart()
    print("6. Histogram")
    histogram()
    print("7. Box Plot")
    box_plot()
    print("8. Heatmap")
    heatmap()
