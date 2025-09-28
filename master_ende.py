
from enum import Enum
class Course(Enum):
    ___________ = 0
    FINISHED___ = 1
    INSCRIBED__ = 2
    MAYBE______ = 3
    ABORTED____ = 4
    

class Pick(Enum):
    _____ = 0
    MAJOR = 1
    MINOR = 2
    WAHL_ = 3
    FREI_ = 4
 
data_curriculum = [
    {'pick': Pick.MAJOR, 'status': Course.FINISHED___, 'sem': 'S', 'art':'PF', 'katalog': 'robotic', 'institute': '716', 'name': 'Advanced Robotics', 'type': 'VO', 'ects': 3.0},
    {'pick': Pick.MAJOR, 'status': Course.FINISHED___, 'sem': 'S', 'art':'PF', 'katalog': 'robotic', 'institute': '716', 'name': 'Advanced Robotics', 'type': 'LU', 'ects': 2.0},
    {'pick': Pick._____, 'status': Course.___________, 'sem': '_', 'art':'__', 'katalog': 'robotic', 'institute': '716', 'name': 'Advanced Topics in Artificial Intelligence', 'type': 'VO', 'ects': 3.0},
    {'pick': Pick._____, 'status': Course.___________, 'sem': '_', 'art':'__', 'katalog': 'robotic', 'institute': '716', 'name': 'Advanced Topics in Artificial Intelligence', 'type': 'UE', 'ects': 2.0},
    {'pick': Pick._____, 'status': Course.ABORTED____, 'sem': 'W', 'art':'__', 'katalog': 'robotic', 'institute': '442', 'name': 'Automatic Speech Recognition', 'type': 'VO', 'ects': 3.0},
    {'pick': Pick._____, 'status': Course.___________, 'sem': '_', 'art':'__', 'katalog': 'robotic', 'institute': '710', 'name': 'Camera Drones', 'type': 'VU', 'ects': 5.0},
    {'pick': Pick._____, 'status': Course.ABORTED____, 'sem': '_', 'art':'WF', 'katalog': 'robotic', 'institute': '716', 'name': 'Construction of Mobile Robots', 'type': 'PT', 'ects': 5.0},
    {'pick': Pick.WAHL_, 'status': Course.FINISHED___, 'sem': 'W', 'art':'__', 'katalog': 'robotic', 'institute': '448', 'name': 'Context-Aware Computing', 'type': 'VO', 'ects': 3.0},
    {'pick': Pick.WAHL_, 'status': Course.FINISHED___, 'sem': 'W', 'art':'__', 'katalog': 'robotic', 'institute': '448', 'name': 'Context-Aware Computing', 'type': 'UE', 'ects': 1.5},
    {'pick': Pick._____, 'status': Course.ABORTED____, 'sem': '_', 'art':'__', 'katalog': 'robotic', 'institute': '431', 'name': 'Control of Electric Drives and Machines', 'type': 'VO', 'ects': 3.0},
    {'pick': Pick._____, 'status': Course.ABORTED____, 'sem': '_', 'art':'__', 'katalog': 'robotic', 'institute': '431', 'name': 'Control of Electric Drives and Machines, Laboratory', 'type': 'LU', 'ects': 3.0},
    {'pick': Pick.MAJOR, 'status': Course.FINISHED___, 'sem': 'W', 'art':'__', 'katalog': 'robotic', 'institute': '708', 'name': 'Deep Learning', 'type': 'VO', 'ects': 3.0},
    {'pick': Pick.MAJOR, 'status': Course.FINISHED___, 'sem': 'W', 'art':'__', 'katalog': 'robotic', 'institute': '708', 'name': 'Deep Learning', 'type': 'KU', 'ects': 2.0},
    {'pick': Pick._____, 'status': Course.___________, 'sem': '_', 'art':'__', 'katalog': 'robotic', 'institute': '706', 'name': 'Designing Interactive Systems', 'type': 'VU', 'ects': 3.0},
    {'pick': Pick.MAJOR, 'status': Course.FINISHED___, 'sem': 'S', 'art':'__', 'katalog': 'robotic', 'institute': '716', 'name': 'Grundlagen der Artificial Intelligence und LogikDE', 'type': 'VU', 'ects': 3.0},
    {'pick': Pick._____, 'status': Course.___________, 'sem': '_', 'art':'__', 'katalog': 'robotic', 'institute': '438', 'name': 'Image Based Measurement', 'type': 'VO', 'ects': 3.0},
    {'pick': Pick._____, 'status': Course.___________, 'sem': '_', 'art':'__', 'katalog': 'robotic', 'institute': '438', 'name': 'Image Based Measurement, Laboratory', 'type': 'LU', 'ects': 1.5},
    {'pick': Pick._____, 'status': Course.___________, 'sem': '_', 'art':'__', 'katalog': 'robotic', 'institute': '301', 'name': 'IndustrieroboterDE', 'type': 'VO', 'ects': 3.0},
    {'pick': Pick._____, 'status': Course.___________, 'sem': '_', 'art':'__', 'katalog': 'robotic', 'institute': '301', 'name': 'Laborübung IndustrieroboterDE', 'type': 'LU', 'ects': 3.0},
    {'pick': Pick._____, 'status': Course.ABORTED____, 'sem': 'W', 'art':'__', 'katalog': 'robotic', 'institute': '522', 'name': 'Inertiale Navigation', 'type': 'VO', 'ects': 3.0},
    {'pick': Pick._____, 'status': Course.ABORTED____, 'sem': 'W', 'art':'__', 'katalog': 'robotic', 'institute': '522', 'name': 'Inertiale Navigation', 'type': 'UE', 'ects': 1.5},
    {'pick': Pick.MAJOR, 'status': Course.FINISHED___, 'sem': 'S', 'art':'WF', 'katalog': 'robotic', 'institute': '716', 'name': 'Intelligent Systems', 'type': 'VO', 'ects': 3.0},
    {'pick': Pick.MAJOR, 'status': Course.FINISHED___, 'sem': 'S', 'art':'WF', 'katalog': 'robotic', 'institute': '716', 'name': 'Intelligent Systems', 'type': 'KU', 'ects': 2.0},
    {'pick': Pick._____, 'status': Course.___________, 'sem': '_', 'art':'__', 'katalog': 'robotic', 'institute': '507', 'name': 'Kinematics and Robotics', 'type': 'VO', 'ects': 3.0},
    {'pick': Pick._____, 'status': Course.___________, 'sem': '_', 'art':'__', 'katalog': 'robotic', 'institute': '507', 'name': 'Kinematics and Robotics', 'type': 'KU', 'ects': 2.0},
    {'pick': Pick.WAHL_, 'status': Course.FINISHED___, 'sem': 'S', 'art':'__', 'katalog': 'robotic', 'institute': '706', 'name': 'Knowledge Discovery & Data Mining 1', 'type': 'VO', 'ects': 3.0},
    {'pick': Pick.MAJOR, 'status': Course.FINISHED___, 'sem': 'S', 'art':'__', 'katalog': 'robotic', 'institute': '706', 'name': 'Knowledge Discovery & Data Mining 1', 'type': 'KU', 'ects': 1.5},
    {'pick': Pick._____, 'status': Course.___________, 'sem': 'S', 'art':'WF', 'katalog': 'robotic', 'institute': '442', 'name': 'Computational Intelligence', 'type': 'VO', 'ects': 3.0},
    {'pick': Pick._____, 'status': Course.___________, 'sem': 'S', 'art':'WF', 'katalog': 'robotic', 'institute': '442', 'name': 'Computational Intelligence', 'type': 'UE', 'ects': 1.5},
    {'pick': Pick.MAJOR, 'status': Course.FINISHED___, 'sem': 'W', 'art':'WF', 'katalog': 'robotic', 'institute': '507', 'name': 'Mobile Robots', 'type': 'VO', 'ects': 3.0},
    {'pick': Pick.MAJOR, 'status': Course.FINISHED___, 'sem': 'W', 'art':'WF', 'katalog': 'robotic', 'institute': '716', 'name': 'Mobile Robots', 'type': 'UE', 'ects': 2.0},
    {'pick': Pick._____, 'status': Course.___________, 'sem': '_', 'art':'__', 'katalog': 'robotic', 'institute': '716', 'name': 'Modelling Technical Systems', 'type': 'VO', 'ects': 3.0},
    {'pick': Pick._____, 'status': Course.___________, 'sem': '_', 'art':'__', 'katalog': 'robotic', 'institute': '716', 'name': 'Modelling Technical Systems', 'type': 'KU', 'ects': 2.0},
    {'pick': Pick.MAJOR, 'status': Course.FINISHED___, 'sem': 'W', 'art':'__', 'katalog': 'robotic', 'institute': '522', 'name': 'Navigation Systems', 'type': 'VU', 'ects': 3.0},
    {'pick': Pick._____, 'status': Course.___________, 'sem': 'W', 'art':'__', 'katalog': 'robotic', 'institute': '710', 'name': 'Numerical Optimization', 'type': 'VO', 'ects': 4.5},
    {'pick': Pick._____, 'status': Course.___________, 'sem': 'W', 'art':'__', 'katalog': 'robotic', 'institute': '710', 'name': 'Numerical Optimization', 'type': 'UE', 'ects': 2.5},
    {'pick': Pick._____, 'status': Course.ABORTED____, 'sem': '_', 'art':'__', 'katalog': 'robotic', 'institute': '443', 'name': 'Optimization and Control', 'type': 'VO', 'ects': 3.0},
    {'pick': Pick.MAJOR, 'status': Course.FINISHED___, 'sem': 'W', 'art':'__', 'katalog': 'robotic', 'institute': '443', 'name': 'Optimization and Control, Laboratory', 'type': 'LU', 'ects': 1.5},
    {'pick': Pick._____, 'status': Course.ABORTED____, 'sem': '_', 'art':'__', 'katalog': 'robotic', 'institute': '442', 'name': 'Nonlinear Signal Processing', 'type': 'VO', 'ects': 3.0},
    {'pick': Pick.MAJOR, 'status': Course.FINISHED___, 'sem': 'W', 'art':'__', 'katalog': 'robotic', 'institute': '442', 'name': 'Nonlinear Signal Processing', 'type': 'UE', 'ects': 1.5},
    {'pick': Pick.MAJOR, 'status': Course.FINISHED___, 'sem': 'S', 'art':'PF', 'katalog': 'robotic', 'institute': '710', 'name': 'Robot Vision', 'type': 'VO', 'ects': 3.0},
    {'pick': Pick.MAJOR, 'status': Course.FINISHED___, 'sem': 'S', 'art':'PF', 'katalog': 'robotic', 'institute': '710', 'name': 'Robot Vision', 'type': 'KU', 'ects': 2.0},
    {'pick': Pick.MAJOR, 'status': Course.FINISHED___, 'sem': 'W', 'art':'__', 'katalog': 'robotic', 'institute': '716', 'name': 'Software Engineering for Autonomous Robots', 'type': 'VU', 'ects': 3.0},
    {'pick': Pick._____, 'status': Course.ABORTED____, 'sem': '_', 'art':'__', 'katalog': 'robotic', 'institute': '443', 'name': 'State Estimation and Filtering', 'type': 'VO', 'ects': 3.0},
    {'pick': Pick.MAJOR, 'status': Course.FINISHED___, 'sem': 'W', 'art':'__', 'katalog': 'robotic', 'institute': '443', 'name': 'State Estimation and Filtering', 'type': 'UE', 'ects': 1.5},
    {'pick': Pick._____, 'status': Course.___________, 'sem': '_', 'art':'__', 'katalog': 'visual', 'institute': '711', 'name': '3D Computer Graphics and Realism', 'type': 'VU', 'ects': 5.0},
    {'pick': Pick._____, 'status': Course.___________, 'sem': '_', 'art':'__', 'katalog': 'visual', 'institute': '711', 'name': '3D Object Retrieval', 'type': 'VU', 'ects': 5.0},
    {'pick': Pick._____, 'status': Course.___________, 'sem': 'W', 'art':'WF', 'katalog': 'visual', 'institute': '710', 'name': 'Augmented Reality', 'type': 'VU', 'ects': 5.0},
    {'pick': Pick._____, 'status': Course.___________, 'sem': '_', 'art':'__', 'katalog': 'visual', 'institute': '710', 'name': 'Camera Drones', 'type': 'VU', 'ects': 5.0},
    {'pick': Pick.MINOR, 'status': Course.FINISHED___, 'sem': 'S', 'art':'PF', 'katalog': 'visual', 'institute': '710', 'name': 'Computer Vision 2DE', 'type': 'VU', 'ects': 2.5},
    {'pick': Pick.MINOR, 'status': Course.FINISHED___, 'sem': 'W', 'art':'__', 'katalog': 'visual', 'institute': '711', 'name': 'Computer-Aided Geometric Design', 'type': 'VU', 'ects': 5.0},
    {'pick': Pick.MINOR, 'status': Course.FINISHED___, 'sem': 'S', 'art':'PF', 'katalog': 'visual', 'institute': '710', 'name': 'Computergrafik 2DE', 'type': 'VU', 'ects': 2.5},
    {'pick': Pick._____, 'status': Course.___________, 'sem': '_', 'art':'__', 'katalog': 'visual', 'institute': '710', 'name': 'Convex Optimization', 'type': 'VU', 'ects': 5.0},
    {'pick': Pick._____, 'status': Course.___________, 'sem': '_', 'art':'__', 'katalog': 'visual', 'institute': '507', 'name': 'Discrete Differential Geometry', 'type': 'VO', 'ects': 3.0},
    {'pick': Pick.WAHL_, 'status': Course.FINISHED___, 'sem': 'S', 'art':'__', 'katalog': 'visual', 'institute': '711', 'name': 'Fundamentals of geometry processing', 'type': 'VU', 'ects': 4.5},
    {'pick': Pick._____, 'status': Course.___________, 'sem': '_', 'art':'__', 'katalog': 'visual', 'institute': '711', 'name': 'Geometric 3D-Modeling in Computer Graphics', 'type': 'VU', 'ects': 5.0},
    {'pick': Pick.MINOR, 'status': Course.FINISHED___, 'sem': 'S', 'art':'__', 'katalog': 'visual', 'institute': '710', 'name': 'GPU Programming', 'type': 'VU', 'ects': 5.0},
    {'pick': Pick._____, 'status': Course.___________, 'sem': '_', 'art':'__', 'katalog': 'visual', 'institute': '710', 'name': 'Image and Video Understanding', 'type': 'VO', 'ects': 3.0},
    {'pick': Pick._____, 'status': Course.___________, 'sem': '_', 'art':'__', 'katalog': 'visual', 'institute': '710', 'name': 'Image and Video Understanding', 'type': 'KU', 'ects': 2.0},
    {'pick': Pick._____, 'status': Course.___________, 'sem': '_', 'art':'__', 'katalog': 'visual', 'institute': '438', 'name': 'Image Based Measurement', 'type': 'VO', 'ects': 3.0},
    {'pick': Pick._____, 'status': Course.___________, 'sem': '_', 'art':'__', 'katalog': 'visual', 'institute': '438', 'name': 'Image Based Measurement, Laboratory', 'type': 'LU', 'ects': 1.5},
    {'pick': Pick._____, 'status': Course.___________, 'sem': '_', 'art':'WF', 'katalog': 'visual', 'institute': '710', 'name': 'Image Processing and Pattern Recognition', 'type': 'VO', 'ects': 3.0},
    {'pick': Pick._____, 'status': Course.___________, 'sem': '_', 'art':'WF', 'katalog': 'visual', 'institute': '710', 'name': 'Image Processing and Pattern Recognition', 'type': 'KU', 'ects': 2.0},
    {'pick': Pick._____, 'status': Course.___________, 'sem': '_', 'art':'__', 'katalog': 'visual', 'institute': '706', 'name': 'Information Visualization', 'type': 'VU', 'ects': 5.0},
    {'pick': Pick._____, 'status': Course.___________, 'sem': '_', 'art':'__', 'katalog': 'visual', 'institute': '710', 'name': 'Mathematical Principles in Visual Computing', 'type': 'VU', 'ects': 5.0},
    {'pick': Pick._____, 'status': Course.___________, 'sem': 'W', 'art':'__', 'katalog': 'visual', 'institute': '710', 'name': 'Medical Image Analysis', 'type': 'VO', 'ects': 3.0},
    {'pick': Pick._____, 'status': Course.___________, 'sem': 'W', 'art':'__', 'katalog': 'visual', 'institute': '710', 'name': 'Medical Image Analysis', 'type': 'KU', 'ects': 2.0},
    {'pick': Pick._____, 'status': Course.___________, 'sem': 'W', 'art':'__', 'katalog': 'visual', 'institute': '710', 'name': 'Numerical Optimization', 'type': 'VO', 'ects': 4.5},
    {'pick': Pick._____, 'status': Course.___________, 'sem': 'W', 'art':'__', 'katalog': 'visual', 'institute': '710', 'name': 'Numerical Optimization', 'type': 'UE', 'ects': 2.5},
    {'pick': Pick.MINOR, 'status': Course.FINISHED___, 'sem': 'W', 'art':'WF', 'katalog': 'visual', 'institute': '710', 'name': 'Real-Time Graphics', 'type': 'VO', 'ects': 3.0},
    {'pick': Pick.MINOR, 'status': Course.FINISHED___, 'sem': 'W', 'art':'WF', 'katalog': 'visual', 'institute': '710', 'name': 'Real-Time Graphics', 'type': 'KU', 'ects': 2.0},
#  duplicate  {'pick': Pick._____, 'status': Course.FINISHED___, 'sem': '_', 'art':'WF', 'katalog': 'visual', 'institute': '710', 'name': 'Robot Vision', 'type': 'VO', 'ects': 3.0},
#  duplicate  {'pick': Pick._____, 'status': Course.FINISHED___, 'sem': '_', 'art':'WF', 'katalog': 'visual', 'institute': '710', 'name': 'Robot Vision', 'type': 'KU', 'ects': 2.0},
    {'pick': Pick._____, 'status': Course.___________, 'sem': '_', 'art':'__', 'katalog': 'visual', 'institute': '710', 'name': 'Seminar Pattern Recognition', 'type': 'SE', 'ects': 5.0},
    {'pick': Pick._____, 'status': Course.___________, 'sem': '_', 'art':'__', 'katalog': 'visual', 'institute': '711', 'name': 'Simulation and Animation', 'type': 'VU', 'ects': 5.0},
    {'pick': Pick._____, 'status': Course.___________, 'sem': '_', 'art':'__', 'katalog': 'visual', 'institute': '710', 'name': 'Virtual Reality', 'type': 'VU', 'ects': 7.0},
    {'pick': Pick.FREI_, 'status': Course.FINISHED___, 'sem': 'S', 'art':'__', 'katalog': 'other_katalog', 'institute': '438', 'name': 'Automotive Sensors and Actuators', 'type': 'VO', 'ects': 3.0},
    {'pick': Pick.WAHL_, 'status': Course.FINISHED___, 'sem': 'S', 'art':'__', 'katalog': 'other_katalog', 'institute': '432', 'name': 'Kernenergie und Umwelt DE', 'type': 'VO', 'ects': 3.0},
    {'pick': Pick.FREI_, 'status': Course.FINISHED___, 'sem': 'S', 'art':'__', 'katalog': 'no_katalog', 'institute': '434', 'name': 'Erneuerbare Energien', 'type': 'VO', 'ects': 3.0},
]


from collections import defaultdict

# 1. Filter by pick and sum ECTS
def ects_by_pick(data):
    result = defaultdict(lambda: {"courses": [], "ects_sum": 0.0})
    for course in data:
        pick = course['pick']
        result[pick]["courses"].append(course)
        result[pick]["ects_sum"] += course['ects']
    return result

# 2. Filter by art = PF / WF for each pick
def filter_art_pf_wf(data):
    result = defaultdict(lambda: {"PF": [], "WF": []})
    for course in data:
        pick = course['pick']
        if course['art'] in ("PF", "WF"):
            result[pick][course['art']].append(course)
    return result

# 3. Filter by institute starting with "4" and sum ECTS
def ects_by_institute_4xx(data):
    total = 0.0
    filtered = []
    for course in data:
        if course['pick'] == Pick._____:
            continue
        if course['institute'].startswith("4"):
            total += course['ects']
            filtered.append(course)
    return {"courses": filtered, "ects_sum": total}


# assert all MAJOR are from katalog "robotic"
for course in data_curriculum:
    if course['pick'] == Pick.MAJOR and course['katalog'] != "robotic":
        raise ValueError(f"MAJOR course {course['name']} is not from katalog 'robotic'")

# assert all MINOR are from katalog "visual"
for course in data_curriculum:
    if course['pick'] == Pick.MINOR and course['katalog'] != "visual":
        raise ValueError(f"MINOR course {course['name']} is not from katalog 'visual'")

# assert all WAHL_ are from katalog "robotic", "visual" or "other_katalog"
for course in data_curriculum:
    if course['pick'] == Pick.WAHL_ and course['katalog'] not in ("robotic", "visual", "other_katalog"):
        raise ValueError(f"WAHL_ course {course['name']} is not from katalog 'robotic', 'visual' or 'other_katalog'")


def print_log(msg):
    print(msg)
    with open("curriculum_aufstellung.txt", "a", encoding="utf-8") as f:
        f.write(str(msg) + "\n")

with open("curriculum_aufstellung.txt", "w", encoding="utf-8") as f:
    f.write("")

pick_result = ects_by_pick(data_curriculum)
art_result = filter_art_pf_wf(data_curriculum)
institute_4xx = ects_by_institute_4xx(data_curriculum)

required_ects = {
    Pick.MAJOR: 40.0,
    Pick.MINOR: 20.0,
    Pick.WAHL_: 14.0,
    Pick.FREI_: 6.0,
    "insitute_4xx": 18.0,
}

def print_ects_status(label, ects, required):
    check = "✅" if ects >= required else "❌"
    print_log(f"{label}: {ects} of {required} required {check}")

# Print example
for pick in (Pick.MAJOR, Pick.MINOR, Pick.WAHL_, Pick.FREI_):
    values = pick_result[pick]
    print_ects_status(f"\n{pick.name}", values['ects_sum'], required_ects[pick])
    for c in values["courses"]:
        print_log(f"   {c['name']} ({c['ects']} ECTS)")

print_ects_status("\nInstitute 4xx ECTS", institute_4xx['ects_sum'], required_ects['insitute_4xx'])
for course in institute_4xx["courses"]:
    print_log(f"  Institute: {course['institute']}, {course['name']} ({course['ects']} ECTS)")

print_log("\n--- Pflich- & Wahlfach ---")
for pick, arts in art_result.items():
    if pick in (Pick._____, Pick.FREI_, Pick.WAHL_):
        continue
    print_log(f"\n{pick.name}")
    for art, courses in arts.items():
        print_log(f"  {art}: {[c['name'] for c in courses]}")

print_log("\n--- OVERVIEW ---")
for pick in (Pick.MAJOR, Pick.MINOR, Pick.WAHL_, Pick.FREI_):
    values = pick_result[pick]
    print_ects_status(f"{pick.name}", values['ects_sum'], required_ects[pick])

# sum of major, minor, wahl
total_ects = sum(values['ects_sum'] for pick, values in pick_result.items() if pick != Pick._____ and pick != Pick.FREI_)
check_total = "✅" if total_ects >= (required_ects[Pick.MAJOR] + required_ects[Pick.MINOR] + required_ects[Pick.WAHL_]) else "❌"
print_log(f"MAJOR + MINOR + WAHL: {total_ects} of {required_ects[Pick.MAJOR] + required_ects[Pick.MINOR] + required_ects[Pick.WAHL_]} required {check_total}")

check_4xx = "✅" if institute_4xx['ects_sum'] >= required_ects['insitute_4xx'] else "❌"
print_log(f"Institut 4xx: {institute_4xx['ects_sum']} of {required_ects['insitute_4xx']} required {check_4xx}")
