import flet as ft
import random
import math

class AntColony:
    def __init__(self, distances, n_ants, n_best, n_iterations, decay, alpha=1, beta=2):
        self.distances = distances
        self.n_ants = n_ants
        self.n_best = n_best
        self.n_iterations = n_iterations
        self.decay = decay
        self.alpha = alpha
        self.beta = beta
        n = len(distances)
        self.pheromones = [[1.0 for i in range(n)]for i in range(n)]
        self.best_path = None
        self.best_distance = float('inf')
        self.all_cities = range(len(distances))


    def compute_path_distance(self, path):
        distance = 0
        n = len(self.distances)
        for i in range(n-1):
            distance += self.distances[path[i+1]][path[i]]
        distance += self.distances[path[n-1][0]]
        return distance

    def generate_one_path(self):
        path = [random.randint(0, len(self.distances))-1]

        while len(path) < len(self.distances):
            proba = self.compute_move_probabilities(path)
            city = self.choose_next_city(proba)
            path.append(city)
        return(path, self.compute_path_distance(path))


    def generate_all_paths(self):

        return [self.generate_one_path() for i in range(self.n_ants)]


    def compute_move_probabilities(self, path):
        proba = []
        last_city = path[-1]
        for city in self.all_cities:
            if city in path:
                proba.append(0)
            else:
                p = (self.pheromones[city]**self.alpha)/(self.distances[city][last_city]**self.beta)
                proba.append(p)
        total = sum(proba)
        if total>0:
            return [p/total for p in proba]
        else:
            return [0 for i in range(len(proba))]


    def choose_next_city(self, proba):
        niveau = random.random()
        total = 0

        for i in range(len(proba)):
            total += proba[i]
            if total >= niveau:
                return i
        return len(proba)-1


    def deposit_pheromones(self, all_paths):
        triee = sorted(all_paths)
        best = [triee[i] for i in range(self.n_best)]
        Q = 100
        for chemin in best:
            distance = self.compute_path_distance(chemin)
            for index, node in enumerate(chemin):
                dst = path[(index+1)%n]
                self.pheromones[node][dst] += Q/distance
                self.pheromones[dst][node] += Q/distance


    def evaporate_pheromones(self):
        m = len(self.pheromones)
        for i in range(m):
            for j in range(m):
                self.pheromones[i][j] *= self.decay


    def run(self, update_callback, stop_event):
        





def main(page: ft.Page):
    page.title = "Ant Colony Algorithm"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.padding = 20

    # Global variables to store the data
    nodes = []  # List of node positions (x, y)

    # Input fields
    nodes_field = ft.TextField(label="Number of nodes", value="20", width=150)
    ants_field = ft.TextField(label="Number of ants", value="15", width=150)
    iterations_field = ft.TextField(label="Iterations", value="100", width=150)

    # Graph area
    graph_container = ft.Container(
        width=600,
        height=500,
        bgcolor="white",
        border=ft.Border.all(2, "black")
    )

    status_text = ft.Text("Ready", size=16, color="green")

    def generate_nodes():
        """Generate random positions for the nodes"""
        nonlocal nodes
        try:
            num_nodes = int(nodes_field.value)
        except ValueError:
            num_nodes = 20

        nodes = []
        for _ in range(num_nodes):
            x = random.uniform(50, 550)  # 50px margins
            y = random.uniform(50, 450)
            nodes.append((x, y))

        distances = compute_distances()

        print(f"{len(nodes)} nodes generated")
        print(f"Distance between nodes 0 and 1: {distances[0][1]:.2f}")
        draw_graph()

    def draw_graph():
        """Draw the nodes on the graph"""
        shapes = []

        # Draw each node as a green circle
        for i, (x, y) in enumerate(nodes):
            circle = ft.Container(
                width=20,
                height=20,
                bgcolor="green",
                border_radius=10,
                left=x - 10,  # Center the circle
                top=y - 10,
                content=ft.Text(str(i), size=10, color="white"),
                alignment=ft.alignment.Alignment(0, 0)
            )
            shapes.append(circle)

        # Update the container with a Stack (layered controls)
        graph_container.content = ft.Stack(
            controls=shapes,
            width=600,
            height=500
        )
        page.update()

    # Button to generate the graph
    generate_btn = ft.Button(
        "Generate Graph",
        on_click=lambda e: generate_nodes()
    )

    page.add(
        ft.Column([
            ft.Text("Algorithm parameters", size=20),
            ft.Row([nodes_field, ants_field, iterations_field]),
            generate_btn,
            ft.Divider(),
            status_text,
            graph_container
        ])
    )

    
    def compute_distances():
        matrice = []
        for i in range(len(nodes)):
            row = []
            for j in range(len(nodes)):
                if j ==i :
                    row.append(0)
                else:
                    dx = nodes[i][0] - nodes[j][0]
                    dy = nodes[i][1] - nodes[j][1]
                    row.append(math.sqrt(dx*dx + dy*dy))
            matrice.append(row)
        return matrice

    # Generate an initial graph
    generate_nodes()
    

if __name__ == "__main__":
    ft.run(main)

