import sys
if len(sys.argv)==4:
    principal=float(sys.argv[1])
    rate=float(sys.argv[2])
    time=float(sys.argv[3])
else:
    principal=float(input("enter the principal amount:"))
    rate=float(input("enter the rate of interest:"))
    time=float(input("enter the time period (in years):"))
    
simple_interest=(principal*rate*time)/100

print(f"simple Interest ={simple_interest}")