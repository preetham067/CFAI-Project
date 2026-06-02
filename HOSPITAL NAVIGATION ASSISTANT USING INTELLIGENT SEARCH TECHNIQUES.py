import heapq

class HospitalNavigationAssistant:
    def __init__(self):

        self.graph = {
            'Entrance': [('Reception', 2), ('Emergency', 4)],
            'Reception': [('Lab', 3), ('Ward', 5)],
            'Emergency': [('ICU', 2)],
            'Lab': [('Pharmacy', 2)],
            'Ward': [('ICU', 3), ('Pharmacy', 2)],
            'ICU': [('OperationTheatre', 2)],
            'Pharmacy': [('Exit', 3)],
            'OperationTheatre': [('Exit', 4)],
            'Exit': []
        }

        self.heuristic = {
            'Entrance': 10,
            'Reception': 8,
            'Emergency': 7,
            'Lab': 6,
            'Ward': 5,
            'ICU': 4,
            'Pharmacy': 3,
            'OperationTheatre': 2,
            'Exit': 0
        }

        # Restricted Areas
        self.restricted_areas = ['ICU']

        # Blocked Corridors
        self.blocked_paths = [('Reception', 'Ward')]

    def is_valid_move(self, current, neighbor):

        if (current, neighbor) in self.blocked_paths:
            return False

        if neighbor in self.restricted_areas:
            return False

        return True

    def a_star_search(self, start, goal):

        pq = []
        heapq.heappush(pq, (0, start))

        g_cost = {start: 0}
        parent = {start: None}

        while pq:

            _, current = heapq.heappop(pq)

            if current == goal:

                path = []
                total_cost = g_cost[current]

                while current is not None:
                    path.append(current)
                    current = parent[current]

                return path[::-1], total_cost

            for neighbor, cost in self.graph[current]:

                if not self.is_valid_move(current, neighbor):
                    continue

                new_cost = g_cost[current] + cost

                if neighbor not in g_cost or new_cost < g_cost[neighbor]:

                    g_cost[neighbor] = new_cost

                    f_cost = new_cost + self.heuristic[neighbor]

                    heapq.heappush(pq, (f_cost, neighbor))
                    parent[neighbor] = current

        return None, None


# ---------------- MAIN PROGRAM ----------------

hospital = HospitalNavigationAssistant()

print("\n=== Hospital Navigation Assistant ===")

print("\nAvailable Locations:")
for location in hospital.graph.keys():
    print("-", location)

start = input("\nEnter Start Location: ").strip()
goal = input("Enter Destination: ").strip()

if start not in hospital.graph or goal not in hospital.graph:
    print("\nInvalid Location Entered!")
else:

    path, total_cost = hospital.a_star_search(start, goal)

    if path:
        print("\nOptimal Route:")
        print(" -> ".join(path))

        print("\nTotal Cost:", total_cost)

        print("\nRestricted Areas:", hospital.restricted_areas)
        print("Blocked Corridors:", hospital.blocked_paths)

    else:
        print("\nNo Valid Path Found!")