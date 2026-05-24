print("--- EMERGENCY TRIAGE SYSTEM ---")
heart_rate = int(input("Enter patient's heart rate (bpm): "))

# He thong phan loai uu tien 
if heart_rate > 120 :
    print("Priority: RED - Critical condition! Immediate Action required.")
elif heart_rate > 100: 
    print("Priority: Yellow - Abnormal. Monitor closely.") 
elif heart_rate > 60:
    print("Priority: Green - Stable. Please wait in the lobby.")
else:   
    print("Priority: Blue - Bradycardia. Require ultrasound.")

print("Triage process completed") 