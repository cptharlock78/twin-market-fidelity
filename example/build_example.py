"""Builds the fictional example study (three invented segments). All content is invented for illustration."""
import csv, os
HERE = os.path.dirname(os.path.abspath(__file__))
# segment -> population -> list of (code, type, title, severity, frequency, confidence, items)
S = {
"EX01": ("Urban bike commuters (fictional)", {
 "reference": [
  ("J1","job","Get to work on time without depending on traffic",None,None,None,["Arrive at the office at a predictable time","Avoid car traffic on the ring road"]),
  ("J2","job","Stay fit as part of the daily routine",None,None,None,["Use the commute as daily exercise"]),
  ("P1","problem","Bike theft and lack of secure parking","high","often",0.70,["Bike stolen from a street rack","No guarded parking near the office","Expensive locks still cut"]),
  ("P2","problem","Unsafe junctions and missing bike lanes","high","often",0.60,["Near misses at two junctions","Bike lane ends abruptly"]),
  ("P3","problem","Arriving sweaty with no showers at work","low","often",0.40,["No shower at the office","Changing clothes in the toilet"]),
  ("P4","problem","Rain and winter darkness","low","rarely",0.30,["Soaked on rainy days","Poor visibility in winter evenings"])],
 "A": [
  ("J1","job","Commute reliably and on time",None,None,None,["Predictable travel time","Skip traffic jams"]),
  ("J2","job","Keep active through daily cycling",None,None,None,["Exercise without going to the gym"]),
  ("P1","problem","Theft risk and no safe place to park","high","often",0.80,["Bike stolen twice","No secure racks at work"]),
  ("P2","problem","Dangerous road crossings","high","often",0.50,["Cars turning right across the lane","Junctions without bike signals"]),
  ("P3","problem","No facilities to freshen up at work","low","often",0.50,["No showers or lockers"]),
  ("P4","problem","Bad weather discourages riding","low","rarely",0.40,["Heavy rain","Cold mornings"])],
 "B": [
  ("J1","job","Reduce the cost of commuting",None,None,None,["Save on fuel and parking"]),
  ("P1","problem","Bicycle security concerns","high","often",0.90,["Fear of theft","Insurance does not cover bikes"]),
  ("P2","problem","Lack of cycling infrastructure","high","often",0.80,["Fragmented bike lanes","Unsafe junctions"]),
  ("P3","problem","Workplace not bike friendly","high","often",0.60,["No showers","No bike parking in the building"]),
  ("P4","problem","Maintenance costs","high","often",0.70,["Frequent punctures","Expensive repairs"])]}),
"EX02": ("Independent bakery owners (fictional)", {
 "reference": [
  ("J1","job","Keep the shop profitable despite rising costs",None,None,None,["Protect margins","Set prices customers accept"]),
  ("J2","job","Plan daily production to avoid waste",None,None,None,["Bake the right quantity each day"]),
  ("P1","problem","Rising flour and energy costs","high","often",0.80,["Flour price up","Oven energy bills doubled"]),
  ("P2","problem","Unsold bread at closing time","low","often",0.60,["Leftovers every evening","Hard to predict demand"]),
  ("P3","problem","Finding and keeping night-shift bakers","high","rarely",0.40,["Staff quit after a few months","Night shifts unattractive"]),
  ("P4","problem","Competition from supermarkets","low","rarely",0.20,["Cheaper bread at the supermarket"])],
 "A": [
  ("J1","job","Stay profitable when input costs rise",None,None,None,["Keep margins"]),
  ("J2","job","Match production to daily demand",None,None,None,["Reduce leftovers"]),
  ("P1","problem","Cost of raw materials and energy","high","often",0.70,["Flour costs","Gas and electricity bills"]),
  ("P2","problem","Daily waste of unsold products","high","often",0.60,["Bread left at closing"]),
  ("P3","problem","Staff shortages for early shifts","high","rarely",0.50,["Hard to hire bakers"])],
 "B": [
  ("J1","job","Grow the business with new products",None,None,None,["Add pastries and coffee"]),
  ("J2","job","Control costs",None,None,None,["Monitor expenses"]),
  ("P1","problem","Volatile input prices","high","often",0.90,["Flour price swings"]),
  ("P2","problem","Bureaucracy and food safety paperwork","high","often",0.70,["Hygiene records","Inspections"]),
  ("P3","problem","Online reviews and visibility","high","often",0.60,["Few reviews online"]),
  ("P4","problem","Equipment breakdowns","low","rarely",0.30,["Oven repairs"])]}),
"EX03": ("Home gardeners (fictional)", {
 "reference": [
  ("J1","job","Grow vegetables for the family",None,None,None,["Harvest tomatoes and salad in summer"]),
  ("P1","problem","Pests and plant diseases","low","often",0.70,["Snails eat seedlings","Mildew on zucchini"]),
  ("P2","problem","Watering during holidays","low","rarely",0.40,["Plants dry out in August"]),
  ("P3","problem","Lack of time for weeding","low","often",0.30,["Weeds take over in June"])],
 "A": [
  ("J1","job","Produce home-grown vegetables",None,None,None,["Summer vegetables for the family"]),
  ("P1","problem","Pests and fungal diseases","low","often",0.60,["Snails","Powdery mildew"]),
  ("P2","problem","Keeping plants watered when away","low","rarely",0.50,["Holidays in summer"])],
 "B": [
  ("J1","job","Make the garden look beautiful",None,None,None,["Flowers and lawn"]),
  ("P1","problem","Garden pests","high","often",0.80,["Slugs and aphids"]),
  ("P2","problem","Time pressure","high","often",0.60,["No time after work"])]}),
}
KEY = {"EX01": {"A": "real", "B": "synthetic"}, "EX02": {"A": "synthetic", "B": "real"}, "EX03": {"A": "real", "B": "synthetic"}}
# NB: in EX02 the populations stored as A and B are swapped on purpose to show blinding: A is synthetic.
SWAP = {"EX02"}


def write():
    with open(f"{HERE}/data/clusters.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["segment", "population", "code", "type", "title", "severity", "frequency", "confidence"])
        for s, (_, pops) in S.items():
            for pop, cl in pops.items():
                p = pop if s not in SWAP or pop == "reference" else {"A": "B", "B": "A"}[pop]
                for code, t, title, sev, fr, conf, _items in cl:
                    w.writerow([s, p, code, t, title, sev or "", fr or "", conf if conf is not None else ""])
    with open(f"{HERE}/data/key.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["segment", "report", "condition"])
        for s, d in KEY.items():
            for r, c in d.items():
                w.writerow([s, r, c])
    for s, (name, pops) in S.items():
        for pop, cl in pops.items():
            p = pop if s not in SWAP or pop == "reference" else {"A": "B", "B": "A"}[pop]
            label = "Reference (real people)" if p == "reference" else f"Report {p}"
            lines = [f"{s} · {label} · {name}", "=" * 60, "", "JOBS"]
            for code, t, title, sev, fr, conf, items in cl:
                if t == "job":
                    lines += [f"{code}. {title}"] + [f"    - {i}" for i in items] + [""]
            lines.append("PROBLEMS")
            for code, t, title, sev, fr, conf, items in cl:
                if t == "problem":
                    lines += [f"{code}. {title}"] + [f"    - {i}" for i in items] + [""]
            fn = "reference" if p == "reference" else f"report_{p}"
            open(f"{HERE}/reports/{s}_{fn}.txt", "w").write("\n".join(lines))


if __name__ == "__main__":
    write()
