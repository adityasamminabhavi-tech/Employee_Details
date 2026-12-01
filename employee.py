print("Employee Deatils");
name=input("Employee name:");
N_attended =int(input("Total number of days he attended:"));
working_days=30;
parcentage=(N_attended/working_days)*100;

print("Employee name:",name);
print("Total number of days he come :",N_attended);
print("Total number of working days:",working_days);
print("Parcentage:",parcentage);

if(parcentage>=75):
    print("attendence is maximun");
else:
    print("attendence is minimum");