"""
Assignment 4: I/O Resource Manager and Deadlock Detection Simulator
"""

# --- Graph ---

class RAGraph:
    def __init__(self):
        # edges[node] = list of nodes this node points to
        self.edges = {}

    def add_node(self, node):
        if node not in self.edges:
            self.edges[node] = []

    def add_edge(self, src, dst):
        self.add_node(src)
        self.add_node(dst)
        if dst not in self.edges[src]:
            self.edges[src].append(dst)

    def remove_edge(self, src, dst):
        if src in self.edges and dst in self.edges[src]:
            self.edges[src].remove(dst)

    def get_neighbors(self, node):
        return list(self.edges.get(node, []))


# --- Deadlock Detection ---

def detect_cycle(graph):
    """
    Runs the cycle detection algorithm
    Returns (True, cycle_list) if a cycle is found, else (False, []).
    """
    all_nodes = list(graph.edges.keys())

    for start in all_nodes:
        # Step 2: fresh state per starting node
        L = []
        marked = set()

        found, cycle = _dfs(graph, start, start, L, marked)
        if found:
            return True, cycle

    return False, []


def _dfs(graph, start, current, L, marked):
    # Step 3
    L.append(current)
    if L.count(current) == 2:
        cycle_start = L.index(current)
        return True, L[cycle_start:]

    # Step 4 & 5: pick an unmarked outgoing arc
    for neighbor in graph.get_neighbors(current):
        arc = (current, neighbor)
        if arc not in marked:
            marked.add(arc)  # mark it
            found, cycle = _dfs(graph, start, neighbor, L, marked)
            if found:
                return True, cycle

    # Step 6
    L.pop()
    return False, []


# --- Resource Manager ---

class ResourceManager:
    def __init__(self):
        self.graph = RAGraph()
        # held[resource] = process currently holding it (or None)
        self.held = {}
        # waiting[resource] = list of processes waiting
        self.waiting = {}

    def add_resource(self, resource):
        self.held[resource] = None
        self.waiting[resource] = []
        self.graph.add_node(resource)
        print(f"  [setup] resource '{resource}' added")

    def request(self, process, resource):
        print(f"\n[REQUEST] {process} -> {resource}")
        self.graph.add_node(process)

        if resource not in self.held:
            print(f"  ERROR: unknown resource '{resource}'")
            return

        if self.held[resource] is None:
            # grant immediately
            self.held[resource] = process
            self.graph.add_edge(resource, process)  # resource -> process (held)
            print(f"  GRANTED: {process} now holds {resource}")
        else:
            # block: process waits for resource
            self.waiting[resource].append(process)
            self.graph.add_edge(process, resource)  # process -> resource (waiting)
            print(f"  BLOCKED: {process} is waiting for {resource}")

            # run deadlock detection
            deadlocked, cycle = detect_cycle(self.graph)
            if deadlocked:
                print(f"  *** DEADLOCK DETECTED *** Cycle: {' -> '.join(cycle)}")
            else:
                print(f"  No deadlock detected.")

    def release(self, process, resource):
        print(f"\n[RELEASE] {process} releases {resource}")

        if resource not in self.held:
            print(f"  ERROR: unknown resource '{resource}'")
            return

        if self.held[resource] != process:
            print(f"  ERROR: {process} does not hold {resource}")
            return

        # remove held edge
        self.graph.remove_edge(resource, process)
        self.held[resource] = None

        if self.waiting[resource]:
            # give resource to next waiting process
            next_proc = self.waiting[resource].pop(0)
            self.graph.remove_edge(next_proc, resource)  # no longer waiting
            self.held[resource] = next_proc
            self.graph.add_edge(resource, next_proc)     # now held
            print(f"  {resource} granted to waiting process {next_proc}")
        else:
            print(f"  {resource} is now free")

    def status(self):
        print("\n--- Current State ---")
        for res, holder in self.held.items():
            waiting_list = self.waiting.get(res, [])
            print(f"  {res}: held by {holder or 'nobody'}, waiting: {waiting_list}")
        print("---------------------")


# --- Simulation ---

def run_simulation():
    manager = ResourceManager()

    print("=== Setting up resources ===")
    # block devices
    manager.add_resource("bluray")
    manager.add_resource("usb")
    # character devices
    manager.add_resource("printer")
    manager.add_resource("scanner")

    print("\n=== Simulation Start ===")

    # Normal allocation
    manager.request("P1", "bluray")
    manager.request("P2", "printer")
    manager.request("P3", "scanner")

    manager.status()

    # P1 requests printer (held by P2) -> blocked, no deadlock yet
    manager.request("P1", "printer")

    # P2 requests scanner (held by P3) -> blocked, no deadlock yet
    manager.request("P2", "scanner")

    # P3 requests bluray (held by P1) -> blocked, DEADLOCK: P1->P2->P3->P1
    manager.request("P3", "bluray")

    manager.status()

    # Release to resolve deadlock manually
    print("\n=== Resolving deadlock: P1 releases bluray ===")
    manager.release("P1", "bluray")

    manager.status()


if __name__ == "__main__":
    run_simulation()
