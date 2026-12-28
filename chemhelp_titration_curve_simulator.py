import math
def ph_at(acid_ml,acid_m,base_ml,base_m):
    moles_h=acid_ml/1000*acid_m; moles_oh=base_ml/1000*base_m
    total=(acid_ml+base_ml)/1000; diff=moles_h-moles_oh
    if abs(diff)<1e-12: return 7.0
    if diff>0: return -math.log10(diff/total)
    return 14+math.log10(-diff/total)
def main():
    print("25 mL 0.1 M HCl titrated with 0.1 M NaOH")
    prev=None
    for base in range(0,51,5):
        ph=ph_at(25,0.1,base,0.1)
        print(f" NaOH {base:2d} mL -> pH {ph:5.2f} {'#'*int(ph*3)}")
    print("Equivalence at 25 mL (pH 7). Steep jump suits phenolphthalein or methyl orange.")
if __name__=="__main__": main()
