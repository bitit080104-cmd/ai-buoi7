facts = {"sot", "ho", "dau_hong"}
rules = [
    ({"sot", "ho", "dau_hong"}, "nghi_cum"),
    ({"nghi_cum", "met_moi"},   "nen_nghi_ngoi"),
    ({"sot", "phat_ban"},       "nghi_soi"),
]
facts.add("met_moi")
changed = True
while changed:                       # suy luận tiến
    changed = False
    for cond, concl in rules:
        if cond <= facts and concl not in facts:
            facts.add(concl); changed = True
            print("Áp dụng luật ->", concl)
