import re


def read_input():
    with open(0, "r") as file:
        content = file.read()
    workflows = {}
    workflows_definition = content.split("\n\n")[0]
    print(workflows_definition)
    for line in workflows_definition.split("\n"):
        print(line)
        print(line.split("{")[0])
        workflows[line.split("{")[0]] = line.split("{")[1].replace("}", "")
    parts_definition = content.split("\n\n")[1]
    parts = []
    for line in parts_definition.split("\n"):
        part = {}
        for part_definition in line[1:-1].split(","):
            part[part_definition[0]] = int(part_definition[2:])
        parts.append(part)
    return workflows, parts


def process(workflow, part):
    # pattern = r"[xmsa][<>]"
    # num_rules = workflow.count("<") + workflow.count(">")
    print("part", part)
    print("rules:", workflow.split(","))

    for rule in workflow.split(","):
        print("rule:", rule)
        if rule.find(":") > 0:
            part_id = rule[0]
            test = rule[1]
            num = int(rule[2 : rule.index(":")])
            next_rule = rule.split(":")[1]
            print(part_id, test, num)
            print("part[part_id]:", part[part_id])
            if test == "<":
                if part[part_id] < num:
                    return next_rule
            elif test == ">":
                if part[part_id] > num:
                    return next_rule

        else:
            return rule
        # rules.append(workflow[workflow.index("<") + 1 : workflow.index(">")])
        # workflow = workflow[workflow.index(">") + 1 :]
    return "A"


def part_one(workflows, parts):
    print(workflows)
    print(parts)
    accepted, rejected = [], []
    for part in parts:
        current_workflow = "in"
        while current_workflow != "A" and current_workflow != "R":
            workflow_definition = workflows[current_workflow]
            current_workflow = process(workflow_definition, part)
        if current_workflow == "A":
            accepted.append(part)
        else:
            rejected.append(part)
    print("accepted:", accepted)
    print("rejected:", rejected)
    sum = 0
    part_ids = ["x", "m", "s", "a"]
    for part in accepted:
        for part_id in part_ids:
            sum += part[part_id]
    print(sum)


workflows, parts = read_input()
part_one(workflows, parts)
