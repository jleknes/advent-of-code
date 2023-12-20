import re, time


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
    # print("part", part)
    # print("rules:", workflow.split(","))

    for rule in workflow.split(","):
        # print("rule:", rule)
        if rule.find(":") > 0:
            part_id = rule[0]
            test = rule[1]
            num = int(rule[2 : rule.index(":")])
            next_rule = rule.split(":")[1]
            # print(part_id, test, num)
            # print("part[part_id]:", part[part_id])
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


def part_two(workflows):
    # en variant er å bygge opp en graf av alle workflows
    # hvert innslag har en condition og neste workflow
    # Må skaffe en oversikt over hvilke workflows som slår ut på ulike verdier
    # Hvis vi klarer å generere en liste med:
    # x: [min, max], m: [min, max], s: [min, max], a: [min, max]: A eller R
    # så kan vi sjekke hvor mange som vil få utslag
    # kan vi basere oss på å sjekke alle mulige intervaller?
    # 1: segmenter opp alle mulige intervaller for x, n, s, og a.
    # 2: send produktet av alle intervaller og sjekk om de blir R eller A
    # 3: Hvis det blir A: legg til produktet av lengden på intervallene.
    # Altså, hvis vi har 100<x<250, 50<m<100, 50<s<100, 50<a<100, så blir det 150*50*50*50 = 18750000
    num_rules = 0
    segments = {
        "x": [1, 4000],
        "m": [1, 4000],
        "s": [1, 4000],
        "a": [1, 4000],
    }
    for workflow in workflows.values():
        for rule in workflow.split(","):
            if rule.find("<") > 0 or rule.find(">") > 0:
                part_id = rule[0]
                test = rule[1]
                num = int(rule[2 : rule.index(":")])
                segments[part_id].append(num)
        num_rules += workflow.count("<") + workflow.count(">")
    for part_id, values in segments.items():
        segments[part_id] = sorted(values)
    print(segments)
    print(num_rules)
    part_ids = ["x", "m", "s", "a"]
    # for part_id in part_ids:
    sum = 0
    print(
        len(segments["x"])
        * len(segments["m"])
        * len(segments["s"])
        * len(segments["a"])
    )

    operations = 0
    start_time = time.time()
    for x in range(len(segments["x"]) - 1):
        x_len = segments["x"][x + 1] - segments["x"][x]
        for m in range(len(segments["m"]) - 1):
            print(operations)
            print(f"--- {(time.time() - start_time)} seconds ---")
            m_len = segments["m"][m + 1] - segments["m"][m]
            for s in range(len(segments["s"]) - 1):
                s_len = segments["s"][s + 1] - segments["s"][s]
                for a in range(len(segments["a"]) - 1):
                    operations += 1
                    a_len = segments["a"][a + 1] - segments["a"][a]
                    part = {
                        "x": round((segments["x"][x + 1] + segments["x"][x]) / 2),
                        "m": round((segments["m"][m + 1] + segments["m"][m]) / 2),
                        "s": round((segments["s"][s + 1] + segments["s"][s]) / 2),
                        "a": round((segments["a"][a + 1] + segments["a"][a]) / 2),
                    }
                    # print(part)
                    current_workflow = "in"
                    while current_workflow != "A" and current_workflow != "R":
                        workflow_definition = workflows[current_workflow]
                        current_workflow = process(workflow_definition, part)
                    if current_workflow == "A":
                        # print("accepted:", part, x_len, m_len, s_len, a_len)
                        sum += x_len * m_len * s_len * a_len
                        # print("rejected:", part, x_len, m_len, s_len, a_len)

    print(sum)
    return 0


workflows, parts = read_input()
part_one(workflows, parts)

part_two(workflows)
