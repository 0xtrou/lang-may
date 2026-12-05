"""M1 economy greedy-player simulation for Làng Mây (balance-check 2026-12-05). Values mirror design/gdd/danh-muc-cong-trinh.md, cap-va-mo-o.md F1/F2 and nang-cap-nha.md F1. Args: house policy `none|last|first|reserve` (last: buy house only when nothing else is affordable; first: buy house as soon as affordable after other purchases; reserve: from the cap gate onward stop other spending until the house is bought). Run: python3 -I design/balance/sim_m1_economy.py"""
import math, sys
HOUSE_POLICY=sys.argv[1] if len(sys.argv)>1 else 'last'
H0,GH=1200,2.5; HGATE={2:7,3:12}
def hcost(lv): return math.floor(H0*GH**(lv-2)+0.5)  # round half up (same as cap-va-mo-o.md)
S={ # id: cat, unlock_cap, cost, out_t, out_e, cycle, max_copies
'ruong_lua':('ruong',1,[0,240,384],[6,11,19],[4,7,13],20,4),
'ruong_mau':('ruong',3,[180,290,460],[20,34,60],[8,13,22],60,4),
'gian_muop':('cay_coi',2,[140,220,360],[12,20,34],[5,8,14],45,2),
'vuon_chuoi':('cay_coi',4,[240,380,610],[40,66,110],[14,22,36],90,2),
'may_tuot_dap_chan':('may_moc',2,[270,430,690],[30,50,84],[10,16,27],60,2),
'coi_xay_thoc':('may_moc',5,[290,460,740],[64,104,170],[20,32,52],120,2),
'chuong_ga':('chuong_trai',4,[260,420,670],[36,60,100],[12,19,32],75,2),
'ao_ca':('chuong_trai',6,[330,530,840],[110,180,290],[30,48,78],180,2)}
E0,ge,MAXC=12,1.55,15
def etn(n): return math.floor(E0*ge**(n-1)+0.5)
def pc(k): return 0 if k==1 else math.floor(60*1.45**(k-2)+0.5)
for k,v in S.items():
    pay=v[2][0]/(v[3][0]/v[5])/60; print(f"{k:20s} payback lv1 {pay:5.1f} min  rate_t {v[3][0]/v[5]:.2f}/s  rate_e {v[4][0]/v[5]:.2f}/s  lv2 up payback {(v[2][1])/((v[3][1]-v[3][0])/v[5])/60:5.1f}m")
def sim(cards_free=True, T=7200, log=True):
    plots=[['ruong_lua',1]]+[None]*0; opened=1; cap=1; exp=0; tien=0; t=0; acc={}
    plots=[['ruong_lua',1]]; empty=0
    marks={}; inc_t=0; house=1
    def count(i): return sum(1 for p in plots if p and p[0]==i)
    def best_build():
        c=[k for k,v in S.items() if v[1]<=cap and count(k)<v[6]]
        return max(c,key=lambda k:S[k][3][0]/S[k][5]+S[k][4][0]/S[k][5]) if c else None
    pend_cards=0
    while t<T:
        t+=1
        for p in plots:
            v=S[p[0]]; lv=p[1]
            if t%v[5]==0: tien+=v[3][lv-1]; exp+=v[4][lv-1]
        while cap<MAXC and exp>=etn(cap):
            exp-=etn(cap); cap+=1; marks[cap]=t; pend_cards+=1
            if cap==2 and opened<12: opened+=1; empty+=1  # L1 free at cap2
        # cards
        while pend_cards:
            pend_cards-=1
            b=best_build()
            if empty and b: plots.append([b,1]); empty-=1
            else:
                ups=[p for p in plots if p[1]<3]
                if ups: max(ups,key=lambda p:S[p[0]][3][p[1]]-S[p[0]][3][p[1]-1])[1]+=1
        saving = HOUSE_POLICY=='reserve' and house<3 and cap>=HGATE[house+1]
        if saving and tien>=hcost(house+1):
            tien-=hcost(house+1); house+=1; marks['house%d'%house]=t; saving=False
        # spend: next plot
        if saving: pass
        elif opened<12 and cap>=opened+1 and tien>=pc(opened+1) and empty==0:
            tien-=pc(opened+1); opened+=1; empty+=1; marks.setdefault('plot%d'%opened,t)
        # fill empty plot by buying build
        b=best_build()
        if not saving and empty and b and tien>=S[b][2][0]: tien-=S[b][2][0]; plots.append([b,1]); empty-=1
        # upgrade best payback
        ups=[p for p in plots if p[1]<3]
        if ups and not saving:
            p=min(ups,key=lambda p:S[p[0]][2][p[1]]/max(1e-9,(S[p[0]][3][p[1]]-S[p[0]][3][p[1]-1])/S[p[0]][5]))
            if tien>=S[p[0]][2][p[1]]*1.0 and (opened>=12 or cap<opened+1 or tien-S[p[0]][2][p[1]]>=pc(opened+1)): tien-=S[p[0]][2][p[1]]; p[1]+=1
        if HOUSE_POLICY!='none' and house<3 and cap>=HGATE[house+1] and tien>=hcost(house+1):
            nothing_else = not [p for p in plots if p[1]<3 and tien>=S[p[0]][2][p[1]]]
            if HOUSE_POLICY=='first' or nothing_else:
                tien-=hcost(house+1); house+=1; marks['house%d'%house]=t
        if t in (60,300,600,1800,3600,7200):
            r=sum(S[p[0]][3][p[1]-1]/S[p[0]][5] for p in plots)
            print(f"t={t//60:4d}m house={house} cap={cap:2d} plots_open={opened:2d} built={len(plots):2d} tien={tien:7.0f} income={r:5.2f}/s lvls={[p[1] for p in plots]}")
    return marks
m=sim()
print({k:round(v/60,1) for k,v in m.items() if isinstance(k,int)})
print({k:round(v/60,1) for k,v in m.items() if isinstance(k,str)})
tgt=0;print('target cum min:',[round(sum(1.2**(i-1) for i in range(1,n)),1) for n in range(2,16)])
print('total exp',sum(etn(n) for n in range(1,15)),'plots total',sum(pc(k) for k in range(1,12)))
