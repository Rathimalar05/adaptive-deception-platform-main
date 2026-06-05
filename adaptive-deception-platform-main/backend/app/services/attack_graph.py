def generate_attack_graph(commands):

    graph = []

    seen = set()

    for command in commands:

        tactic = command.tactic

        if (
            tactic
            and tactic != "Unknown"
            and tactic not in seen
        ):
            graph.append(tactic)
            seen.add(tactic)

    return {
    "nodes": graph,
    "edges": [
        {
            "from": graph[i],
            "to": graph[i + 1]
        }
        for i in range(
            len(graph) - 1
        )
    ]
}