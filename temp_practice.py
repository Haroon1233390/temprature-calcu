 import streamlit as st


#title
st.title("Temprature converter")

#Radio to select input unit
unit=st.radio("select the input unit:",("Kelvin","celcius","forenheit"))

#input section
temp_input=st.number_input("Enter Temprature:",value=0.0)

#convert button
if st.button ("Convert"):
      Celsius=Kelvin=Forenheit=None

      #conversion logic
      if unit == "Celcius":
        celsius = temp_input
        forenheit = (celsius * 9/5)+32
        kelvin = celsius + 273.15
      elif unit =="Farenheit":
          farenheit = temp_input
          celsius =(farenheit - 32) * 5/9
          kelvin = celsius + 275.15
      elif unit == "Kelvin":
          kelvin = temp_input
          celsius = kelvin -273.15
          farenheit = (celsius * 9/5)+32
        # output results
      st.write("### Converted Tempratures:")
      st.write(f"celsius: '{celsius:.2f} C'")
      st.write(f"Farenheit: '{farenheit: .2f} F'")
      st.write(f"Kelvin: '{kelvin: .2f} k'")



