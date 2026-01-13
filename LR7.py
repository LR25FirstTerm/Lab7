class graf:
    def __init__(self, name):
        self.name = name
        self.children = []

    def add_child(self, child_node):
        self.children.append(child_node)


def create_adjacency_list(node):
    for child in node.children:
        Adjacency_List.append([node.name, child.name])
        create_adjacency_list(child)

def create_materialized_path(node, parent_path=''):
    current_path = node.name if parent_path == '' else parent_path + ';' + node.name
    Materialized_Path.append([node.name, current_path])

    for child in node.children:
        create_materialized_path(child, current_path)

def path_and_child(node, path, tree, result):
    result.append([node, path])
    for child in tree.get(node, []):
        path_and_child(child, path + ";" + child, tree, result)

def adjacency_to_materialized(adjacency_list):
    tree = {}
    children = set()
    for parent, child in adjacency_list:
        tree.setdefault(parent, []).append(child)
        children.add(child)
    root = None
    for parent in tree:
        if parent not in children:
            root = parent
            break
    result = []
    path_and_child(root, root, tree, result)
    return result

def materialized_to_adjacency(materialized_path):
    adjacency = set()
    for node, path in materialized_path:
        parts = path.split(";")
        for i in range(len(parts) - 1):
            adjacency.add((parts[i], parts[i + 1]))
    return list(adjacency)

start = graf('Food')
b = graf('Drinks')
c = graf('Fish')
d = graf('Sweets')
e = graf('Juice')
f = graf('Water')
g = graf('Candies')
h = graf('Cookies')
i = graf('Chocolate')
start.add_child(b)
start.add_child(c)
start.add_child(d)
b.add_child(e)
b.add_child(f)
d.add_child(g)
d.add_child(h)
d.add_child(i)

Adjacency_List = []
Materialized_Path = []
create_adjacency_list(start)
create_materialized_path(start)

print('Adjacency List:')
for parent, child in Adjacency_List:
    print(f"{parent} - {child}")
print('\n')

print('Materialized Path:')
for node, path in Materialized_Path:
    print(path)
print('\n')

print("Adjacency List to Materialized Path:")
converted_mp = adjacency_to_materialized(Adjacency_List)
for node, path in converted_mp:
    print(path)
print('\n')

print("Materialized Path to Adjacency List:")
converted_adj = materialized_to_adjacency(Materialized_Path)
for parent, child in converted_adj:
    print(f"{parent} - {child}")