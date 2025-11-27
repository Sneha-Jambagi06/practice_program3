import sys
if len(sys.argv)==2:
  script_name=sys.argv[0]
  temp=float(sys.argv[1])
else:
  script_name=sys.argv[0]
  temp=30
if(temp<15):
  alert="Cold"
elif(temp<=30):
  alert="Normal"
elif(temp<30):
  alert="Hot"
  
print("Temperature:",temp)
print("Alert:",alert)
