def stress_level(study,sleep,screen,happy):

    stress_lvl = 0
    if study > 6 :
        stress_lvl += 3
    if sleep <= 6 :
        stress_lvl += 2
    if screen > 4 :
        stress_lvl += 3
    if happy < 40 :
        stress_lvl += 2

    if stress_lvl >= 5:
        return "High"
    elif stress_lvl >= 4:
        return "Medium"
    else :
        return "Low"