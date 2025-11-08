###############################################################
#  User manual Data Ingestion 
###############################################################
# import numpy as np
# import pandas as pd
# natural_nubmers = np.array([1,2,3,3,4,5,5,5,6])
# df = pd.DataFrame(natural_nubmers,columns=['AI_Data']) 
# print(natural_nubmers)
# print(df)



#####################################################################################
#  User manual Data Ingestion and save to csv file -- Manually Create Data CSV File
#####################################################################################

# import pandas as pd
# ashok_user_questions = {'username' : 'ashok', 'password' : 'ashok@123456789', 'payment_mode' : 'Gpay'}
# df = pd.DataFrame([ashok_user_questions])
# print(df)
# df.to_csv('hr_ais_credentials.csv', index=False)
# df = pd.read_csv('hr_ais_credentials.csv', index_col=False)


##################################################################################################
#  User manual Data Ingestion and save to csv file -- Manually Create Data CSV File for user_data
# ##################################################################################################
# import pandas as pd
# user_data  = {'usernames' : ['ashok','Gowtham','anil','pramod'],
# 'passowrd' : ['ashok123','Gowtham54321','anil@96969','pramod@321'],
# }
# df = pd.DataFrame(user_data)
# print(df)
# df.to_csv('hr_ais_credentials.csv', index=False)

##################################################################################################
#  User manual Data Ingestion and save to csv file -- Manually Create Data CSV File for sales_data
##################################################################################################
# import pandas as pd
# sales_data  = {'monthly_car_sale' : ['Kia Sonet','Kia Seltos','Kia Carens','Kia EV6'],
# 'car_cost_based_on_model' : ['14Lakhs','18Lakhs','20Lakhs','12Lakhs',],
# }
# df = pd.DataFrame(sales_data)
# print(df)
# df.to_csv('hr_ais_credentials.csv', index=False)


############################ 
# numbers = str(input("Enter your desire number : "))

# for i in numbers:
#     print(i)


##############################

# numbers = int(input("Enter your desire number : "))

# for i in range(numbers):
#     print(i*"Jai Sree Ram")

###################

# number = int(input("Enter your number : "))

# if number > 10:
#     print(" Your number is greater than 10 ")
#     if number / 2 == 0:
#         print("The number is even number : ")
#     else:
#         print("The number is odd number , so number is not divided by number ")
# elif number > 8:
#     print(" Your nubmer is greaterthan 8 ")
#     if number == 8:
#         AI_Stack = str(input("You've been learning AI-Stack-list i.e [ML, DL, NN, Agent AI]"))
#     else:
#         print("You're interested in AI")
# else:
#     print("Your number is less than 5")

  #################################  Amount for Purchase Car ###############


print("!!!!!!!!!..........I want to purchase KIA Seltos car.............!!!!!!!!!!!!!")
print()
print()

Amount = int(input("Enter your Amount  / Your Down Payment : "))

if Amount < 500000:
    print(" Your CAR Budget is Below 5Lacks", "SO, You can purchase Only Small Car", Amount)
# elif Amount <= 500000:
#     print(" Your CAR Budget is 5Lacks", "or", "Below 5 Lacks - You can purchase Small Car", Amount)

# elif Amount == 500000:
#     print(" Your CAR Budget is Greaterthan 5Lacks", "You can purchase Big CAR", Amount)
    
elif Amount >= 500000:
    print(" Your CAR Budget is Greaterthan 5Lacks", "You can purchase Big CAR", Amount)
    
# elif Amount >= 500000 and Amount <= 1000000:
#     print(" Your CAR Budget is between 5Lacks to 10Lacks", "You can purchase Big & Best - CAR", Amount)
    
else:
    print("Your Amount is less than 5")
####################

