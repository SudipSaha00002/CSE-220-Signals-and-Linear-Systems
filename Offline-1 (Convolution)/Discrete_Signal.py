import numpy as np
import matplotlib.pyplot as plt
import os
import random

discrete_folder = "discrete_plots"
class DiscreteSignal:
    def __init__(self, INF):
        self.INF = INF
        self.values = np.zeros(2*INF+1)

    def set_value_at_time(self, time, value):
        self.values[time + self.INF] = value

    def shift_signal(self, shift):
       
        shifted_signal = DiscreteSignal(self.INF)
        shifted_signal.values = np.roll(self.values, shift)

        if shift > 0:
            shifted_signal.values[:shift] = 0 
        elif shift < 0:
            shifted_signal.values[shift:] = 0  

        return shifted_signal

    def add(self, other):
        result = DiscreteSignal(self.INF)
        result.values = self.values + other.values
        return result

    def multiply(self, other):
        result = DiscreteSignal(self.INF)
        result.values = self.values * other.values
        return result

    def multiply_const_factor(self, scalar):
        result = DiscreteSignal(self.INF)
        result.values = self.values * scalar
        return result

    def plot(self, title="Discrete Signal", save_path=None):
        plt.stem(range(-self.INF, self.INF + 1), self.values)
        plt.title(title)
        plt.xlabel("n (Time Index)")
        plt.ylabel("x(n)")
        plt.ylim(-1,4)
        plt.xticks(np.arange(-5,6))
        plt.yticks(np.arange(-1,5))
        plt.grid(True)
        if save_path:
            plt.savefig(save_path)
        plt.show()

class LTIDiscrete:
    def __init__(self, impulse_response):
        self.impulse_response = impulse_response

    def linear_combination_of_impulses(self, input_signal):
        Values = []
        for index in range(-input_signal.INF, input_signal.INF + 1):
            impulse = DiscreteSignal(input_signal.INF)
            impulse.set_value_at_time(0, 1)
            shifted_impulse = impulse.shift_signal(index)
            Values.append((shifted_impulse, input_signal.values[index + input_signal.INF], index))

        return Values


    def Output(self, input_signal):
        output_values = []

        for index, input in enumerate(input_signal.values):
            shift_value =index - input_signal.INF
            shifted_impulse = self.impulse_response.shift_signal(shift_value)
            output_values.append((shifted_impulse, input, shift_value))

        return output_values


def Sum1(array):
    
    sum = DiscreteSignal(array[0][0].INF)
    for shifted_signal, input, shift_value in array:
        signal = shifted_signal.multiply_const_factor(input)
        plot_1(signal, shift_value)
        sum =sum.add(signal)

    sum.plot(save_path=f"{discrete_folder}/input/final_output.png", title="Sum")
    
    return sum

def plot_1(signal, shift_value):
   
    path = f"{discrete_folder}/input/subplots/output_subplot_{shift_value}.png"
    title = f"δ[n-({shift_value})]*x[{shift_value}]"
    signal.plot(save_path=path, title=title)

def Sum2(array):

    sum = DiscreteSignal(array[0][0].INF)

    for shifted_signal, input, shift_value in array:
        scaled_signal = shifted_signal.multiply_const_factor(input)
        plot_2(scaled_signal, shift_value)
        sum = sum.add(scaled_signal)

    sum.plot(save_path=f"{discrete_folder}/output/final_output.png", title="Output= Sum")
    
    return sum

def plot_2(signal, shift_value):
    path = f"{discrete_folder}/output/subplots/output_subplot_{shift_value}.png"
    title = f"h[n-({shift_value})]*x[{shift_value}]"
    signal.plot(save_path=path, title=title)

def folders():
    directories = [
        f"{discrete_folder}/input",
        f"{discrete_folder}/output",
        f"{discrete_folder}/input/subplots",
        f"{discrete_folder}/output/subplots"
    ]
    for directory in directories:
        os.makedirs(directory, exist_ok=True)

def main():
    folders()
    INF = 5
    discrete_signal_values = {0: 0.5, 1: 2}
    impulse_response_values = {0: 1, 1: 1, 2: 1}

    discrete_signal = DiscreteSignal(INF)
    for time, value in discrete_signal_values.items():
        discrete_signal.set_value_at_time(time, value)

    impulse_response = DiscreteSignal(INF)
    for time, value in impulse_response_values.items():
        impulse_response.set_value_at_time(time, value)


    lti_discrete = LTIDiscrete(impulse_response)
    lti=LTIDiscrete(impulse_response)
    Values=lti.linear_combination_of_impulses(discrete_signal)
    Output=lti.Output(discrete_signal)
    discrete_signal.plot("Input Discrete Signal, INF = 5", save_path=f"{discrete_folder}/input_signal.png")
    Sum1(Values)
    impulse_response.plot("Impulse Response, INF = 5", save_path=f"{discrete_folder}/impulse_response.png")
    Sum2(Output)

if __name__ == "__main__":
    main()