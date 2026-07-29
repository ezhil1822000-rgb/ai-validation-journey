
def summarize(values):
    y=0
    rdict={"val":0,"nullcount" :0,"avg_val" :0}
    for i in values:
        if i==None:
            rdict["nullcount"]+=1
        elif i!=None and (i>=0 or i<=0):
            rdict["val"]+=1
            y+=i
    
    if rdict["val"]>0:
        rdict["avg_val"]=y/rdict["val"]
    
    return rdict



values=[]
print(summarize(values))







def dedupe(items):
    new_items=[]
    for i in items:
        if not i in new_items:
            new_items.append(i)
    return new_items

print(dedupe([1,1,2,44,3,55,5,6,55,43,45,43]))


#rules1:18–99
#rules2:q1 in {"A","B"}
#rule3: id unique

def validate(responses):
    invalidage=0 
    not_AB_in_q1=0
    notunique=0
    uni=[]
    notuni=[]
    for i in responses:
        if i["age"] is None or i["age"]<18 or i["age"]>99 :
            invalidage+=1
        if i["q1"]!="A" and i["q1"]!="B":
            not_AB_in_q1+=1
        if not i["id"] in uni:
            uni.append(i["id"]) 
        elif i["id"] in uni:
            notunique+=1
            notuni.append(i["id"])
    summary=(f" there are {invalidage} invalid age ID's, {not_AB_in_q1} ID's with no A,B in Q1 and there are {notunique} ID's having duplicates")
    return summary, notuni


responses = [
{"id": "R1", "age": 34, "q1": "A"},
{"id": "R2", "age": None, "q1": "B"},
{"id": "R3", "age": 15, "q1": "A"},
{"id": "R1", "age": 34, "q1": "A"},
{"id": "R4", "age": 40, "q1": "Z"},
]
print(validate(responses))
