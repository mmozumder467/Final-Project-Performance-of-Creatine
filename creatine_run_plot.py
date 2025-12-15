import pandas as pd
import matplotlib.pyplot as plt

def plot_intensity_runs_from_files(file_sources):
    """
    Plots the Analog Reading (Column 0) vs. Measurement Sequence Index (Row Index) 
    for multiple experimental runs loaded from CSV files.
    """
    plt.figure(figsize=(12, 7))

    for run in file_sources:
        label = run['label']
        source = run['source']
        
        
        try:
            
            df = pd.read_csv(source, header=None, names=['Analog Reading', 'Vout'])
        except FileNotFoundError:
            print(f"ERROR: File not found for run '{label}'. Check file name: '{source}'")
            continue
        except Exception as e:
            print(f"ERROR loading file for run '{label}': {e}")
            continue

       
        df['Vout'] = df['Vout'].astype(str).str.replace(',', '.', regex=False)
        
        
        df['Analog Reading'] = pd.to_numeric(df['Analog Reading'], errors='coerce')
        df['Vout'] = pd.to_numeric(df['Vout'], errors='coerce')
        df.dropna(inplace=True)


        plt.plot(df.index, df['Analog Reading'], label=label)

   
    if not plt.gca().has_data():
        print("No data was successfully plotted after trying all files. Check console output for errors.")
        plt.close()
        return

    plt.title('Intensity vs. Measurement Sequence Index for All Runs', fontsize=14)
    plt.xlabel('Measurement Sequence Index (Data Point Index)', fontsize=12)
    plt.ylabel('Intensity (AU)', fontsize=12)
    plt.legend(title='Run Temperature', loc='best')
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.tight_layout()
    plt.show()


file_list = [
     {'label': '37.8 °C', 'source': 'c:/Users/mmozu/OneDrive/Desktop/creatine_run_1.csv'},
     {'label': 'Pure Water', 'source': 'c:/Users/mmozu/OneDrive/Desktop/only_water_data.csv'},
     {'label': '85.3 °C', 'source': 'c:/Users/mmozu/OneDrive/Desktop/creatine_run_2.csv'},
     {'label': '64.6 °C', 'source': 'c:/Users/mmozu/OneDrive/Desktop/creatine_run_3.csv'},
     {'label': '150 °C', 'source': 'c:/Users/mmozu/OneDrive/Desktop/creatine_run_4.csv'},
]

plot_intensity_runs_from_files(file_list)