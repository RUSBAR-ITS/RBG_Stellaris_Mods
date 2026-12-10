"""Project expanded scripts to ordered JSON, preserving operators, spelling and origins."""
from .nodes import Assignment, Block, Formula, LogicalOperation, Scalar, TaggedBlock


def project(node, filename):
    def origin():
        source = node.origin or {}
        return [source.get("file", filename), source.get("span", {}).get("line", node.span.line)]

    if isinstance(node, Assignment):
        return ["=", node.key.raw, node.operator, project(node.value, filename), *origin()]
    if isinstance(node, LogicalOperation):
        return ["=", node.name.raw, node.assignment_operator, project(node.body, filename), *origin()]
    if isinstance(node, Block):
        return ["{}", [project(item, filename) for item in node.items]]
    if isinstance(node, (Scalar, Formula)):
        return node.raw
    if isinstance(node, TaggedBlock):
        return ["tag", node.tag.raw, project(node.block, filename)]
    raise ValueError(f"Unsupported expanded node {type(node).__name__} in {origin()}")
