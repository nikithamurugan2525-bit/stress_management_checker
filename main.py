from wsgiref.util import setup_testing_defaults
print("\nWelcome to the students stress level checker !!!!!\n")


import ip_of_students as ip
import stress_level
import stress_level as st
import advice as ad

data = ip.Input_of_students()

stress = st.stress_level(*data)

print("\n The predicted stress level :",stress)

suggestion = ad.counsellin(stress)

print("\nThe stress id predicted !!! The health is mainted !!!")


