BOT_NAME = "Сүхболд"

def bot_s22c055b(my_history, opp_history, rnd):
    recent = opp_history[-3:]
    if len(recent) == 3 and recent.count("D") >= 2:
        return "D"
    if len(opp_history) >= 12 and "D" not in opp_history[-12:]:
        if my_history[-1] == "C":
            return "D"
    return "C"
