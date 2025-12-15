import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

def plot_absorbance_comparison():
   
    data = {
        'Temperature': [37.8, 64.6, 85.3, 150.0],
        'Absorbance': [0.180, 0.133, 0.092, 0.056]
    }
    df_abs_temp = pd.DataFrame(data)

    T = df_abs_temp['Temperature'].values
    A = df_abs_temp['Absorbance'].values

    
    slope_lin, intercept_lin = np.polyfit(T, A, 1)

    
    A_pred_lin = slope_lin * T + intercept_lin
    A_mean = np.mean(A)
    ss_total = np.sum((A - A_mean)**2)
    ss_residual_lin = np.sum((A - A_pred_lin)**2)
    r_squared_lin = 1 - (ss_residual_lin / ss_total)

    
    def exponential_decay(T, a, b, c):
        """A = a * exp(-b * T) + c"""
        return a * np.exp(-b * T) + c

    
    p0 = [0.2, 0.01, 0.05]
    
    try:
        params, pcov = curve_fit(exponential_decay, T, A, p0=p0)
        a, b, c = params
        
        
        A_pred_exp = exponential_decay(T, a, b, c)
        ss_residual_exp = np.sum((A - A_pred_exp)**2)
        r_squared_exp = 1 - (ss_residual_exp / ss_total)
        
    except RuntimeError:
        
        print("Error: Optimal parameters not found for exponential fit.")
        a, b, c = np.nan, np.nan, np.nan
        r_squared_exp = np.nan

    plt.figure(figsize=(10, 6))

    
    T_fit = np.linspace(min(T) - 5, max(T) + 5, 100)

    
    plt.scatter(T, A, color='blue', zorder=3, label='Experimental Data')

    
    A_plot_lin = slope_lin * T_fit + intercept_lin
    plt.plot(T_fit, A_plot_lin, color='red', linestyle='--', 
             label=f'Linear Fit ($R^2 = {r_squared_lin:.4f}$)')

    
    if not np.isnan(a):
        A_plot_exp = exponential_decay(T_fit, a, b, c)
        plt.plot(T_fit, A_plot_exp, color='green', linestyle='-', 
                 label=f'Exponential Fit ($R^2 = {r_squared_exp:.4f}$)')

    
    plt.title('Absorbance vs. Temperature: Linear vs. Exponential Fit', fontsize=14)
    plt.xlabel(r'Temperature ($^\circ$C)', fontsize=12)
    plt.ylabel('Absorbance ($A$)', fontsize=12)
    plt.legend(loc='upper right', fontsize=10)
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.ylim(0, 0.25) 
    plt.xlim(min(T_fit), max(T_fit))
    plt.tight_layout()

    
    plt.show()


plot_absorbance_comparison()