import streamlit as st #Importing the streamlit module

st.title("RetWet") #Title

# User will choose using a select box
option = st.selectbox("What do you want to calculate?", ["Price","Weight","Rate"])

# ******------HANDLING PRICE------****** | Inputs needed = rate and weight
# Taking user's input as numeric select boxes
if option == "Price":
    rate = st.number_input("Enter Rate per Kg",min_value=0.0) #Taking Input
    weight = st.number_input("Enter Weight in grams",min_value=0.0) #Taking Input
    if st.button("Calculate Price"):  # Button
        if rate <=0 or weight <= 0:
            st.write("Invalid Output")
        else:
            price = (rate / 1000) * weight #logic for calculating price
            st.success(f"Your Price is ₹ {price:.2f}") #Displaying Result

# ******------HANDLING WEIGHT------****** | Inputs needed = rate and price
elif option == "Weight":
    rate = st.number_input("Enter Rate per Kg",min_value=0.0) #Taking input rate
    price = st.number_input("Enter Total Price",min_value=0.0) #Taking input price
    if st.button("Calculate Weight"):  # Button
        if rate <= 0 or price <= 0:
            st.error("Invalid Input")
        else:
            weight = (price * 1000) / rate #logic for calculating weight
            st.success(f"Your Weight is {weight:.2f} grams")  # Displaying Result

# ******------HANDLING RATE------****** | Inputs needed = rate and price
elif option == "Rate":
    weight = st.number_input("Enter Weight in grams",min_value=0.0) #Taking input weight
    price = st.number_input("Enter Total Price",min_value=0.0) #Taking input price
    if st.button("Calculate Rate"):  # Button
        if weight <= 0 or price <= 0 :
            st.error("Invalid Input")
        else:
            rate = (price / weight) * 1000 #Logic for calculating Rate
            st.success(f"Your Rate is ₹{rate:.2f}/Kg")  # Displaying Result
