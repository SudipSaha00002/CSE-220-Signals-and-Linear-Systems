import math
import numpy as np
import matplotlib.pyplot as plt
from typing import Callable
import os
import re
def sanitize_filename(title: str) -> str:
    return re.sub(r'[<>:"/\\|?*]', '_', title)

continuous_folder = "continuous_folder"

class ContinuousSignal:
    def __init__(self, func):
        self.func = func
        self.sampling_rate = 1000

    def shift_signal(self, shift: float):
        def f(x): return self.func(x - shift)
        return ContinuousSignal(f)

    def add(self, other: 'ContinuousSignal'):
        def f(x): return self.func(x) + other.func(x)
        return ContinuousSignal(f)

    def multiply(self, other: 'ContinuousSignal'):
        return ContinuousSignal(lambda x: self.func(x) * other.func(x))

    def multiply_constant_factor(self, scalar: float):
        def f(x): return self.func(x) * scalar
        return ContinuousSignal(f)

    def plot(self, title, t_start, t_end, save_path=None, showOriginal=False, originalSignal = None, num_points=None, y_limits=(0, 1.1)):
  
        plt.figure(figsize=(8, 3))
        plt.grid(True)
        plt.xlabel(self.xlabel)
        plt.ylabel(self.ylabel)
        plt.title(title)
        plt.xlim(t_start, t_end)
        plt.ylim(y_limits)
    
        if num_points is None:
            num_points = int(self.sampling_rate * (t_end - t_start))
        t = np.linspace(t_start, t_end, num_points)
        y = self.func(t)
    
        plt.plot(t, y, label='Reconstructed', color='blue')

        if showOriginal and originalSignal is not None:
            t2 = np.linspace(t_start, t_end, num_points)
            y2 = originalSignal.func(t2)
            plt.plot(t2, y2, label='x(t)', color='red', linestyle='--')

        if showOriginal:
            plt.legend()

        if save_path:
            plt.savefig(save_path, bbox_inches='tight')
        plt.show()
    def plot2(self, title, t_start, t_end, save_path=None, showOriginal=False, originalSignal = None, num_points=None, y_limits=(0, 1.1)):
  
        plt.figure(figsize=(8, 3))
        plt.grid(True)
        plt.xlabel(self.xlabel)
        plt.ylabel(self.ylabel)
        plt.title(title)
        plt.xlim(t_start, t_end)
        plt.ylim(y_limits)
    
        if num_points is None:
            num_points = int(self.sampling_rate * (t_end - t_start))
        t = np.linspace(t_start, t_end, num_points)
        y = self.func(t)
    
        plt.plot(t, y, label='y_approx(t)', color='blue')

        if showOriginal and originalSignal is not None:
            t2 = np.linspace(t_start, t_end, num_points)
            y2 = originalSignal.func(t2)
            plt.plot(t2, y2, label='y(t)=1-e^(-t)u(t)', color='red', linestyle='--')

        if showOriginal:
            plt.legend() 

        if save_path:
            plt.savefig(save_path, bbox_inches='tight')
        plt.show()

class LTI_Continuous:
    def __init__(self, response: ContinuousSignal):
        self.impluse_response = response

    def linear_combination_of_impulse(self, input_signal: ContinuousSignal, delta=0.5, t_start=-3, t_end=3):
    
        unit_impulse_func = lambda x: 1/delta * ((0 <= x) & (x <= delta))
        unit_impulse = ContinuousSignal(unit_impulse_func)

        lower_bound = int(t_start/delta)
        upper_bound = int (t_end/delta)
        decomposed_values = [
            (
            unit_impulse.shift_signal(i * delta).multiply_constant_factor(delta),
            input_signal.func(i * delta)
            )
            for i in range(lower_bound, upper_bound) 
        ]
        for i, (shifted_impulse, coef) in enumerate(decomposed_values):
            shifted_impulse.title = f'δ(t-({i + lower_bound}))_x({i + lower_bound}\Delta)'
            shifted_impulse.file_title =f'$δ(t-({i+lower_bound}\Delta))x({i+lower_bound}\Delta)\Delta$'

        return decomposed_values

    def output_approx(self, input_signal: ContinuousSignal, delta=0.5, t_start=-3, t_end=3):
        lower_bound = int(t_start/delta)
        upper_bound = int (t_end/delta)

        time_indices = np.arange(lower_bound, upper_bound) 
        coefficients = input_signal.func(time_indices * delta)
        decomposed_values = [
            (
                self.impluse_response.shift_signal(i * delta).multiply_constant_factor(delta),
                coef
            )
            for i, coef in zip(time_indices, coefficients)
        ]
        for i, (shifted_impulse, coef) in enumerate(decomposed_values):
            shifted_impulse.title = f'h(t-({i + lower_bound}\Delta))x({i + lower_bound}\Delta)\Delta'
            shifted_impulse.file_title = f'$h(t-({i+lower_bound}\Delta))x({i+lower_bound}\Delta)\Delta$'

        return decomposed_values
# def sanitize_filename(title: str):
#     return re.sub(r'[<>:"/\\|?*]', '_', title)

def plot_input(decomposed_values, t_start, t_end, originalSignal=None, subPlotBool=True):
    
    sum_signal = ContinuousSignal(lambda t: 0)
    index = t_start

    for signal, coef in decomposed_values:
        
        scaled_signal = signal.multiply_constant_factor(coef)
        if subPlotBool:
            scaled_signal.xlabel = 't (Time)'
            scaled_signal.ylabel = 'x(t)'
            scaled_signal.title = signal.title
            sanitized_title = sanitize_filename(signal.title)
            save_path = f"{continuous_folder}/input/subplots/{sanitized_title}_{index}.png"
            scaled_signal.plot(signal.file_title, t_start, t_end, save_path=save_path)

            index += 1

        sum_signal = sum_signal.add(scaled_signal)
    sum_signal.xlabel = 't (Time)'
    sum_signal.ylabel = 'x(t)'
    sum_signal.title = 'Reconstructed Signal'
    sum_signal.plot('Reconstructed Signal',t_start,t_end,save_path=f"{continuous_folder}/input/input.png",showOriginal=not subPlotBool,originalSignal=originalSignal)
def plot_output(decomposed_values, t_start, t_end, originalSignal=None, subPlotBool=True):

    sum_signal = ContinuousSignal(lambda t: 0)
    index = t_start
    for signal, coef in decomposed_values:

        scaled_signal = signal.multiply_constant_factor(coef)
        if subPlotBool:
            scaled_signal.xlabel = 't (Time)'
            scaled_signal.ylabel = 'x(t)'
            scaled_signal.title = signal.title
            sanitized_title = sanitize_filename(signal.title)
            save_path = f"{continuous_folder}/output/subplots/{sanitized_title}_{index}.png"
            scaled_signal.plot2(signal.file_title, t_start, t_end, save_path=save_path)

            index += 1

        sum_signal = sum_signal.add(scaled_signal)

    sum_signal.xlabel = 't (Time)'
    sum_signal.ylabel = 'x(t)'
    sum_signal.title = 'Reconstructed Signal'
    sum_signal.plot2('Output=Sum',t_start,t_end,save_path=f"{continuous_folder}/output/input.png",showOriginal=not subPlotBool,originalSignal=originalSignal)


def folders():
    directories = [
        f"{continuous_folder}/input",
        f"{continuous_folder}/output",
        f"{continuous_folder}/input/subplots",
        f"{continuous_folder}/output/subplots"
    ]
    for directory in directories:
        os.makedirs(directory, exist_ok=True)

def main():
    folders()
    x = ContinuousSignal(lambda t: np.exp(-t) * (t >= 0))
    x.xlabel = 't (Time)'
    x.ylabel = 'x(t)'
    input_save_path = f"{continuous_folder}/input/input_signal.png"
    x.plot('Input Signal', -3, 3, save_path=input_save_path)


    impulse_response = ContinuousSignal(lambda t: 1 * (t >= 0))
    ltiContinuous = LTI_Continuous(impulse_response)

    Value_decomposed = ltiContinuous.linear_combination_of_impulse(x, delta=0.5, t_start=-3, t_end=3)
    plot_input(Value_decomposed, -3, 3)

    array = [0.5, 0.1, 0.05, 0.01]
    y = ContinuousSignal(lambda t: np.where(t >= 0, 1 - np.exp(-t), 0))

    for delta in array:
        Value_decomposed = ltiContinuous.linear_combination_of_impulse(x, delta, -3, 3)
        plot_input(Value_decomposed, -3, 3, originalSignal=x, subPlotBool=False)

    Output = ltiContinuous.output_approx(x, delta=0.5, t_start=-3, t_end=3)
    plot_output(Output, -3, 3)

    for delta in array:
        output_decomposed = ltiContinuous.output_approx(x, delta, -3, 3)
        plot_output(output_decomposed, -3, 3, originalSignal=y, subPlotBool=False)

if __name__ == "__main__":
    main()
