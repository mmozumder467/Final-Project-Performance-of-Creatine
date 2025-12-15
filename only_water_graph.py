import pandas as pd
import matplotlib.pyplot as plt

filename = "c:/Users/mmozu/OneDrive/Desktop/only_water_data.csv"


try:
    df = pd.read_csv(filename, header=None, names=['AnalogReading', 'Voltage'])
except FileNotFoundError:
    print(f"Error: The file '{filename}' was not found. Please ensure it is uploaded correctly.")
    exit()


plt.figure(figsize=(10, 6))


plt.plot(df.index, df['AnalogReading'], 
         marker='o',              
         linestyle='-',           
         markersize=4)            


plt.title('Stability of Light Intensity for Pure Water (Blank)')
plt.xlabel('Measurement Sequence Index')
plt.ylabel('Analog Reading (0-1023)')


plt.grid(True)


plt.show()