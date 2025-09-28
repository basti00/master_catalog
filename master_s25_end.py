import webbrowser
import urllib.parse
import pandas as pd

from enum import Enum
class Course(Enum):
    ___________ = 0
    FINISHED___ = 1
    INSCRIBED__ = 2
    MAYBE______ = 3
    ABORTED____ = 4
    PFLICHT____ = 5

url = "https://online.tugraz.at/tug_online/ee/ui/ca2/app/desktop/#/slc.tm.cp/student/courses?$ctx=design=ca;lang=de&$skip=0&objTermId=149&orgId=37&q={query}"

data_robot = [
    {'status': Course.FINISHED___, 'sem': 'S', 'art':'PF', 'katalog': 'robotic', 'institute': '716', 'name': 'Advanced Robotics', 'type': 'VO', 'ects': 3.0}, # !!!!
    {'status': Course.FINISHED___, 'sem': 'S', 'art':'PF', 'katalog': 'robotic', 'institute': '716', 'name': 'Advanced Robotics', 'type': 'LU', 'ects': 2.0}, # !!!!
    {'status': Course.___________, 'sem': '_', 'art':'__', 'katalog': 'robotic', 'institute': '716', 'name': 'Advanced Topics in Artificial Intelligence', 'type': 'VO', 'ects': 3.0},
    {'status': Course.___________, 'sem': '_', 'art':'__', 'katalog': 'robotic', 'institute': '716', 'name': 'Advanced Topics in Artificial Intelligence', 'type': 'UE', 'ects': 2.0},
    {'status': Course.ABORTED____, 'sem': 'W', 'art':'__', 'katalog': 'robotic', 'institute': '442', 'name': 'Automatic Speech Recognition', 'type': 'VO', 'ects': 3.0},
    {'status': Course.___________, 'sem': '_', 'art':'__', 'katalog': 'robotic', 'institute': '710', 'name': 'Camera Drones', 'type': 'VU', 'ects': 5.0},
    {'status': Course.ABORTED____, 'sem': '_', 'art':'WP', 'katalog': 'robotic', 'institute': '716', 'name': 'Construction of Mobile Robots', 'type': 'PT', 'ects': 5.0},
    {'status': Course.FINISHED___, 'sem': 'W', 'art':'__', 'katalog': 'robotic', 'institute': '448', 'name': 'Context-Aware Computing', 'type': 'VO', 'ects': 3.0},
    {'status': Course.FINISHED___, 'sem': 'W', 'art':'__', 'katalog': 'robotic', 'institute': '448', 'name': 'Context-Aware Computing', 'type': 'UE', 'ects': 1.5},
    {'status': Course.___________, 'sem': '_', 'art':'__', 'katalog': 'robotic', 'institute': '431', 'name': 'Control of Electric Drives and Machines', 'type': 'VO', 'ects': 3.0},
    {'status': Course.___________, 'sem': '_', 'art':'__', 'katalog': 'robotic', 'institute': '431', 'name': 'Control of Electric Drives and Machines, Laboratory', 'type': 'LU', 'ects': 3.0},
    {'status': Course.FINISHED___, 'sem': 'W', 'art':'__', 'katalog': 'robotic', 'institute': '708', 'name': 'Deep Learning', 'type': 'VO', 'ects': 3.0},
    {'status': Course.FINISHED___, 'sem': 'W', 'art':'__', 'katalog': 'robotic', 'institute': '708', 'name': 'Deep Learning', 'type': 'KU', 'ects': 2.0},
    {'status': Course.___________, 'sem': '_', 'art':'__', 'katalog': 'robotic', 'institute': '706', 'name': 'Designing Interactive Systems', 'type': 'VU', 'ects': 3.0},
    {'status': Course.FINISHED___, 'sem': 'S', 'art':'__', 'katalog': 'robotic', 'institute': '716', 'name': 'Grundlagen der Artificial Intelligence und LogikDE', 'type': 'VU', 'ects': 3.0},
    {'status': Course.___________, 'sem': '_', 'art':'__', 'katalog': 'robotic', 'institute': '438', 'name': 'Image Based Measurement', 'type': 'VO', 'ects': 3.0},
    {'status': Course.___________, 'sem': '_', 'art':'__', 'katalog': 'robotic', 'institute': '438', 'name': 'Image Based Measurement, Laboratory', 'type': 'LU', 'ects': 1.5},
    {'status': Course.___________, 'sem': '_', 'art':'__', 'katalog': 'robotic', 'institute': '301', 'name': 'IndustrieroboterDE', 'type': 'VO', 'ects': 3.0},
    {'status': Course.___________, 'sem': '_', 'art':'__', 'katalog': 'robotic', 'institute': '301', 'name': 'Laborübung IndustrieroboterDE', 'type': 'LU', 'ects': 3.0},
    {'status': Course.ABORTED____, 'sem': 'W', 'art':'__', 'katalog': 'robotic', 'institute': '522', 'name': 'Inertiale Navigation', 'type': 'VO', 'ects': 3.0},
    {'status': Course.ABORTED____, 'sem': 'W', 'art':'__', 'katalog': 'robotic', 'institute': '522', 'name': 'Inertiale Navigation', 'type': 'UE', 'ects': 1.5},
    {'status': Course.FINISHED___, 'sem': 'S', 'art':'WP', 'katalog': 'robotic', 'institute': '716', 'name': 'Intelligent Systems', 'type': 'VO', 'ects': 3.0},
    {'status': Course.FINISHED___, 'sem': 'S', 'art':'WP', 'katalog': 'robotic', 'institute': '716', 'name': 'Intelligent Systems', 'type': 'KU', 'ects': 2.0},
    {'status': Course.___________, 'sem': '_', 'art':'__', 'katalog': 'robotic', 'institute': '507', 'name': 'Kinematics and Robotics', 'type': 'VO', 'ects': 3.0},
    {'status': Course.___________, 'sem': '_', 'art':'__', 'katalog': 'robotic', 'institute': '507', 'name': 'Kinematics and Robotics', 'type': 'KU', 'ects': 2.0},
    {'status': Course.FINISHED___, 'sem': 'S', 'art':'__', 'katalog': 'robotic', 'institute': '706', 'name': 'Knowledge Discovery & Data Mining 1', 'type': 'VO', 'ects': 3.0},
    {'status': Course.FINISHED___, 'sem': 'S', 'art':'__', 'katalog': 'robotic', 'institute': '706', 'name': 'Knowledge Discovery & Data Mining 1', 'type': 'KU', 'ects': 1.5},
    {'status': Course.___________, 'sem': 'S', 'art':'WP', 'katalog': 'robotic', 'institute': '442', 'name': 'Computational Intelligence', 'type': 'VO', 'ects': 3.0},
    {'status': Course.___________, 'sem': 'S', 'art':'WP', 'katalog': 'robotic', 'institute': '442', 'name': 'Computational Intelligence', 'type': 'UE', 'ects': 1.5},
    {'status': Course.FINISHED___, 'sem': 'W', 'art':'WP', 'katalog': 'robotic', 'institute': '507', 'name': 'Mobile Robots', 'type': 'VO', 'ects': 3.0}, # !!
    {'status': Course.FINISHED___, 'sem': 'W', 'art':'WP', 'katalog': 'robotic', 'institute': '716', 'name': 'Mobile Robots', 'type': 'UE', 'ects': 2.0},
    {'status': Course.___________, 'sem': '_', 'art':'__', 'katalog': 'robotic', 'institute': '716', 'name': 'Modelling Technical Systems', 'type': 'VO', 'ects': 3.0},
    {'status': Course.___________, 'sem': '_', 'art':'__', 'katalog': 'robotic', 'institute': '716', 'name': 'Modelling Technical Systems', 'type': 'KU', 'ects': 2.0},
    {'status': Course.FINISHED___, 'sem': 'W', 'art':'__', 'katalog': 'robotic', 'institute': '522', 'name': 'Navigation Systems', 'type': 'VU', 'ects': 3.0},
    {'status': Course.___________, 'sem': 'W', 'art':'__', 'katalog': 'robotic', 'institute': '710', 'name': 'Numerical Optimization', 'type': 'VO', 'ects': 4.5},
    {'status': Course.___________, 'sem': 'W', 'art':'__', 'katalog': 'robotic', 'institute': '710', 'name': 'Numerical Optimization', 'type': 'UE', 'ects': 2.5},
    {'status': Course.ABORTED____, 'sem': '_', 'art':'__', 'katalog': 'robotic', 'institute': '443', 'name': 'Optimization and Control', 'type': 'VO', 'ects': 3.0},
    {'status': Course.FINISHED___, 'sem': 'W', 'art':'__', 'katalog': 'robotic', 'institute': '443', 'name': 'Optimization and Control, Laboratory', 'type': 'LU', 'ects': 1.5},
    {'status': Course.ABORTED____, 'sem': '_', 'art':'__', 'katalog': 'robotic', 'institute': '442', 'name': 'Nonlinear Signal Processing', 'type': 'VO', 'ects': 3.0},
    {'status': Course.FINISHED___, 'sem': 'W', 'art':'__', 'katalog': 'robotic', 'institute': '442', 'name': 'Nonlinear Signal Processing', 'type': 'UE', 'ects': 1.5},
    {'status': Course.FINISHED___, 'sem': 'S', 'art':'PF', 'katalog': 'robotic', 'institute': '710', 'name': 'Robot Vision', 'type': 'VO', 'ects': 3.0},
    {'status': Course.FINISHED___, 'sem': 'S', 'art':'PF', 'katalog': 'robotic', 'institute': '710', 'name': 'Robot Vision', 'type': 'KU', 'ects': 2.0},
    {'status': Course.FINISHED___, 'sem': 'W', 'art':'__', 'katalog': 'robotic', 'institute': '716', 'name': 'Software Engineering for Autonomous Robots', 'type': 'VU', 'ects': 3.0},
    {'status': Course.ABORTED____, 'sem': '_', 'art':'__', 'katalog': 'robotic', 'institute': '443', 'name': 'State Estimation and Filtering', 'type': 'VO', 'ects': 3.0},
    {'status': Course.FINISHED___, 'sem': 'W', 'art':'__', 'katalog': 'robotic', 'institute': '443', 'name': 'State Estimation and Filtering', 'type': 'UE', 'ects': 1.5}]

data_visual = [
    {'status': Course.___________, 'sem': '_', 'art':'__', 'katalog': 'visual', 'institute': '711', 'name': '3D Computer Graphics and Realism', 'type': 'VU', 'ects': 5.0},
    {'status': Course.___________, 'sem': '_', 'art':'__', 'katalog': 'visual', 'institute': '711', 'name': '3D Object Retrieval', 'type': 'VU', 'ects': 5.0},
    {'status': Course.___________, 'sem': 'W', 'art':'WP', 'katalog': 'visual', 'institute': '710', 'name': 'Augmented Reality', 'type': 'VU', 'ects': 5.0},
    {'status': Course.___________, 'sem': '_', 'art':'__', 'katalog': 'visual', 'institute': '710', 'name': 'Camera Drones', 'type': 'VU', 'ects': 5.0},
    {'status': Course.FINISHED___, 'sem': 'S', 'art':'PF', 'katalog': 'visual', 'institute': '710', 'name': 'Computer Vision 2DE', 'type': 'VU', 'ects': 2.5},
    {'status': Course.FINISHED___, 'sem': 'W', 'art':'__', 'katalog': 'visual', 'institute': '711', 'name': 'Computer-Aided Geometric Design', 'type': 'VU', 'ects': 5.0},
    {'status': Course.FINISHED___, 'sem': 'S', 'art':'PF', 'katalog': 'visual', 'institute': '710', 'name': 'Computergrafik 2DE', 'type': 'VU', 'ects': 2.5},
    {'status': Course.___________, 'sem': '_', 'art':'__', 'katalog': 'visual', 'institute': '710', 'name': 'Convex Optimization', 'type': 'VU', 'ects': 5.0},
    {'status': Course.___________, 'sem': '_', 'art':'__', 'katalog': 'visual', 'institute': '507', 'name': 'Discrete Differential Geometry', 'type': 'VO', 'ects': 3.0},
    {'status': Course.FINISHED___, 'sem': 'S', 'art':'__', 'katalog': 'visual', 'institute': '711', 'name': 'Fundamentals of geometry processing', 'type': 'VU', 'ects': 4.5},
    {'status': Course.___________, 'sem': '_', 'art':'__', 'katalog': 'visual', 'institute': '711', 'name': 'Geometric 3D-Modeling in Computer Graphics', 'type': 'VU', 'ects': 5.0},
    {'status': Course.FINISHED___, 'sem': 'S', 'art':'__', 'katalog': 'visual', 'institute': '710', 'name': 'GPU Programming', 'type': 'VU', 'ects': 5.0},
    {'status': Course.___________, 'sem': '_', 'art':'__', 'katalog': 'visual', 'institute': '710', 'name': 'Image and Video Understanding', 'type': 'VO', 'ects': 3.0},
    {'status': Course.___________, 'sem': '_', 'art':'__', 'katalog': 'visual', 'institute': '710', 'name': 'Image and Video Understanding', 'type': 'KU', 'ects': 2.0},
    {'status': Course.___________, 'sem': '_', 'art':'__', 'katalog': 'visual', 'institute': '438', 'name': 'Image Based Measurement', 'type': 'VO', 'ects': 3.0},
    {'status': Course.___________, 'sem': '_', 'art':'__', 'katalog': 'visual', 'institute': '438', 'name': 'Image Based Measurement, Laboratory', 'type': 'LU', 'ects': 1.5},
    {'status': Course.___________, 'sem': '_', 'art':'WP', 'katalog': 'visual', 'institute': '710', 'name': 'Image Processing and Pattern Recognition', 'type': 'VO', 'ects': 3.0},
    {'status': Course.___________, 'sem': '_', 'art':'WP', 'katalog': 'visual', 'institute': '710', 'name': 'Image Processing and Pattern Recognition', 'type': 'KU', 'ects': 2.0},
    {'status': Course.___________, 'sem': '_', 'art':'__', 'katalog': 'visual', 'institute': '706', 'name': 'Information Visualization', 'type': 'VU', 'ects': 5.0},
    {'status': Course.___________, 'sem': '_', 'art':'__', 'katalog': 'visual', 'institute': '710', 'name': 'Mathematical Principles in Visual Computing', 'type': 'VU', 'ects': 5.0},
    {'status': Course.___________, 'sem': 'W', 'art':'__', 'katalog': 'visual', 'institute': '710', 'name': 'Medical Image Analysis', 'type': 'VO', 'ects': 3.0},
    {'status': Course.___________, 'sem': 'W', 'art':'__', 'katalog': 'visual', 'institute': '710', 'name': 'Medical Image Analysis', 'type': 'KU', 'ects': 2.0},
    {'status': Course.___________, 'sem': 'W', 'art':'__', 'katalog': 'visual', 'institute': '710', 'name': 'Numerical Optimization', 'type': 'VO', 'ects': 4.5},
    {'status': Course.___________, 'sem': 'W', 'art':'__', 'katalog': 'visual', 'institute': '710', 'name': 'Numerical Optimization', 'type': 'UE', 'ects': 2.5},
    {'status': Course.FINISHED___, 'sem': 'W', 'art':'WP', 'katalog': 'visual', 'institute': '710', 'name': 'Real-Time Graphics', 'type': 'VO', 'ects': 3.0},
    {'status': Course.FINISHED___, 'sem': 'W', 'art':'WP', 'katalog': 'visual', 'institute': '710', 'name': 'Real-Time Graphics', 'type': 'KU', 'ects': 2.0},
#  duplicate  {'status': Course.FINISHED___, 'sem': '_', 'art':'WP', 'katalog': 'visual', 'institute': '710', 'name': 'Robot Vision', 'type': 'VO', 'ects': 3.0},
#  duplicate  {'status': Course.FINISHED___, 'sem': '_', 'art':'WP', 'katalog': 'visual', 'institute': '710', 'name': 'Robot Vision', 'type': 'KU', 'ects': 2.0},
    {'status': Course.___________, 'sem': '_', 'art':'__', 'katalog': 'visual', 'institute': '710', 'name': 'Seminar Pattern Recognition', 'type': 'SE', 'ects': 5.0},
    {'status': Course.___________, 'sem': '_', 'art':'__', 'katalog': 'visual', 'institute': '711', 'name': 'Simulation and Animation', 'type': 'VU', 'ects': 5.0},
    {'status': Course.___________, 'sem': '_', 'art':'__', 'katalog': 'visual', 'institute': '710', 'name': 'Virtual Reality', 'type': 'VU', 'ects': 7.0}]


data_other = [
    {'status': Course.FINISHED___, 'sem': 'S', 'art':'__', 'katalog': 'other', 'institute': '438', 'name': 'Automotive Sensors and Actuators', 'type': 'VO', 'ects': 3.0},
    {'status': Course.FINISHED___, 'sem': 'S', 'art':'__', 'katalog': 'other', 'institute': '432', 'name': 'Kernenergie und Umwelt DE', 'type': 'VO', 'ects': 3.0},
    {'status': Course.FINISHED___, 'sem': 'S', 'art':'__', 'katalog': 'other', 'institute': '434', 'name': 'Erneuerbare Energien', 'type': 'VO', 'ects': 3.0},

]

# 3 Wahlpflichtblöcke für Major. 
# 1 Wahlpflichtblock für Minor. 1/4, erledigt. Augmented Reality, Image Processing and Pattern Recognition, Real-Time Graphics

import random
import webbrowser
import urllib.parse
url = "https://online.tugraz.at/tug_online/ee/ui/ca2/app/desktop/#/slc.tm.cp/student/courses?$ctx=design=ca;lang=de&$skip=0&objTermId=150&orgId=37&q={query}"

df_major = pd.DataFrame(data_robot)
df_minor = pd.DataFrame(data_visual)
df_other = pd.DataFrame(data_other)
#df_software = pd.DataFrame(data_software)






# sums the ects of all courses with a certain status, like 'finished', 'inscribed', etc.
def count_ects(df, typ, title, verbose=1):
    if verbose: print(f"\n------ {title} in catalog " + ', '.join(df['katalog'].unique()))
    sum_ects = 0
    for _, fach in df.iterrows():
        if typ is None or fach['status'] == typ:
            sum_ects += fach['ects']
            if verbose: print(f"{fach['name'] + ' ' + fach['type']:55} {fach['ects']:5}, {sum_ects = }")
    return sum_ects

sum_major_done = count_ects(df_major, Course.FINISHED___, 'Finished')
sum_minor_done = count_ects(df_minor, Course.FINISHED___, 'Finished')
sum_other_done = count_ects(df_other, Course.FINISHED___, 'Finished')
sum_done = sum_major_done + sum_minor_done + sum_other_done
print(f"\n-------- Sum of robotic courses (Major min. 40 ects) = {sum_major_done} ects")
print(f"-------- Sum of visual courses (Minor min. 20 ects) = {sum_minor_done} ects")
print(f"-------- Sum of other courses = {sum_other_done} ects")
print(f"-------- Sum of all finished courses = {sum_done}")


if 1:
    sum_major_inscribed = count_ects(df_major, Course.INSCRIBED__, 'Inscribed', verbose=0)
    sum_minor_inscribed = count_ects(df_minor, Course.INSCRIBED__, 'Inscribed', verbose=0)
    sum_other_inscribed = count_ects(df_other, Course.INSCRIBED__, 'Inscribed', verbose=0)

if 0:
    sum_planned = 0
    sum_planned += count_ects(df_minor, Course.MAYBE______, 'Planned')
    sum_planned += count_ects(df_major, Course.MAYBE______, 'Planned')
    print(f"{' ':55} {' ':3} {sum_planned = } ects\n")


sum_wahlfach_vis = max(sum_minor_done - 20, 0.0) # count ects over the limit for major or minor
sum_wahlfach_rob = max(sum_major_done - 40, 0.0)
sum_wahlfach = sum_wahlfach_rob + sum_wahlfach_vis + sum_other_done
sum_freifach = max(sum_wahlfach - 14, 0.0)
print(f"  Major        = need 40 ects, got {sum_major_done} ects, inscrib. {sum_major_inscribed} ects")
print(f"  Minor        = need 20 ects, got {sum_minor_done} ects, inscrib. {sum_minor_inscribed} ects")
print(f"  Wahlfach     = need 14 ects, got {sum_wahlfach_rob}(maj) + {sum_wahlfach_vis}(min)  + {sum_other_done}(other) ects = {sum_wahlfach} ects")
print(f"  Freifach     = need 6 ects, got {sum_freifach} ects")
print(f"  Seminar      = need 10 ects")
print(f"  Masterarbeit = need 30 ects")




print('\n\n------ Wahlpflicht Fächer ------')

def check_wahlplicht(df):
    df_p = df[df['art'] == 'WP']
    df_p = df_p[df_p['status'] == Course.FINISHED___]
    with pd.option_context('display.max_rows', None, 'display.max_columns', None, 'display.width', None):
        print(df_p)
    
print('Major needs 2 Blöcke WP (VU or VO+KU/UE), 2 / 2 Blöcke DONE')
check_wahlplicht(df_major)

print('\nMinor needs 1 Block WP (VU or VO+KU/UE:  1 / 1 Block. DONE)')
check_wahlplicht(df_minor)



print('\n\n------ Pflicht Fächer ------')

def check_plicht(df):
    df_p = df[df['art'] == 'PF']
    df_p = df_p[df_p['status'] == Course.FINISHED___]
    with pd.option_context('display.max_rows', None, 'display.max_columns', None, 'display.width', None):
        print(df_p)
    
print('Major needs 2 Blöcke PF (VU or VO+KU/UE), 2 / 2 Blöcke DONE')
check_plicht(df_major)

print('\nMinor needs 1 Block PF (VU or VO+KU/UE:  1 / 1 Block. DONE')
check_plicht(df_minor)




print('\n\n------ Ausgeglichenheit ------')


def get_institut(df, startswith):
    df_institut = df[df['institute'].str.startswith(str(startswith))]
    return df_institut

def count_institute(df, startswith, status):
    df_institut = get_institut(df, startswith)
    df_institut_complete = df_institut[df_institut['status'].apply(lambda x: x.value) == status.value]
    print(f"Sum of {status} courses from {startswith}: {df_institut_complete['ects'].sum()} ects (18 ects necessary)")

df_all = pd.concat([df_major, df_minor, df_other])
count_institute(df_all, 4, Course.FINISHED___)
count_institute(df_all, 4, Course.INSCRIBED__)

count_institute(df_all, 5, Course.FINISHED___)
count_institute(df_all, 7, Course.FINISHED___)
#get_institut(pd.concat([df_robot, df_visual], axis=0), 7) # and 5
print('\nInstitut 5 and 7 is DONE')



if 0:
    df_4_institute = get_institut(pd.concat([df_major, df_minor, df_other], axis=0), 4) #, Course.FINISHED___

    print(df_4_institute)


    # sums the ects of all courses of a certain institut, like '7xx', '4xx', etc.
    def count_institut(df, starts_with):
        print(f"\n------ Institut starts with {starts_with} in catalog {', '.join(df['katalog'].unique())}")
        sum_ects = 0
        for _, fach in df.iterrows():
            for number in starts_with:
                if fach['institute'].startswith(str(number)):
                    sum_ects += fach['ects']
                    print(f"{fach['name'] + ' ' + fach['type']:55} {fach['ects']:5}, {fach['institute']:5}, {sum_ects = }")
        return sum_ects

    sum_done = 0
    sum_done += count_institut(df_minor, [4])
    sum_done += count_institut(df_major, [4])
    sum_done += count_institut(df_minor, [5, 7])
    sum_done += count_institut(df_major, [5, 7])
    print(f"\n{' ':55} {' ':3}    {sum_done = }\n")







if 0:
    print("\n------ Find courses present in multiple katalogs")

    df_all = pd.concat([df_major, df_minor])
    df_all['name_type'] = df_all['name'] + " " + df_all['type']
    duped = df_all[df_all.duplicated(subset=['name_type'], keep=False)]

    def status_check(states):
        states = states.values
        if all(states[0] == el for el in states):
            return states[0]
        return ', '.join([str(el) for el in states])

    set_of_duplicates = set()
    # Print the values of the "katalog" column for the duplicate rows
    for index, row in duped.iterrows():
        if row['name_type'] not in set_of_duplicates:
            mask = df_all['name_type'] == row['name_type']
            katalogs = df_all['katalog'][mask]
            ects = df_all['ects'][mask]
            states = df_all['status'][mask]
            print(f"{', '.join(katalogs.values):30}  {ects.iloc[0]} ECTS  {row['name_type']:60}  {status_check(states):30}  ")
            set_of_duplicates.add(row['name_type'])

    # open search tab for all duplicates
    for fach_name in set_of_duplicates:
        #webbrowser.open(url.format(query=urllib.parse.quote(fach_name)))
        pass







if 0:
    print("\n------ Find courses in catalog")
    dun = set()
    for _, row in df_major.iterrows():
        print(f"{row['name'] + ' ' + row['type']:50} {row['ects']} ECTS")
        if row['name'] in dun:
            continue
        dun.add(row['name'])
        #webbrowser.open(url.format(query=urllib.parse.quote(row['name'])))






# open random set of all
if 0:
    combined = pd.concat([df_major, df_minor])
    combined.reset_index(inplace=True, drop=True)
    shuffled_combined = combined.sample(frac=1, random_state=42).reset_index(drop=True)
    name_set = set()
    cnt = 100 # amount of tabs to open
    i = 0    # set of courses index
    for index, fach in shuffled_combined[i*cnt:(i+1)*cnt].iterrows():
        if fach['status'] == Course.FINISHED___:
            continue
        if fach['sem'] == 'W': # wintersemester
            continue
        if fach['name'] in name_set:
            continue
        name_set.add(fach['name'])
        print(f"{fach['katalog']:7} {fach['ects']:3}  {fach['type']:2} {fach['name']:55}")
        webbrowser.open(url.format(query=urllib.parse.quote(fach['name'])))