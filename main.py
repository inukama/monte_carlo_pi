import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
import math

MAX_SAMPLES = 4_000

class Sampler:
    def __init__(self):
        self.sampleNumber = 0
        self.samples = 2*np.random.rand(2*MAX_SAMPLES) - 1

    def sample(self) -> bool:
        x = self.samples[2*self.sampleNumber]
        y = self.samples[2*self.sampleNumber + 1]
        self.sampleNumber += 1
        return (x*x + y*y) < 1

def main():
    sampleRate = 10 # Samples per second

    X = np.array([])
    Y = np.array([])

    X = np.arange(0,MAX_SAMPLES)
    Y = np.zeros(X.size)

    samplesTotal = 0
    samplesValid = 0 
    
    sampler = Sampler()
    
    plt.ion()
    graph = plt.plot(X, Y, color="red", label="Monte-Carlo")[0]
    plt.ylim([0, 6])
    plt.axhline(np.pi, color="black", linestyle="--", label="Optimal")
    plt.legend()
    plt.title(r"Monte-Carlo simulation of $\pi$")
    plt.xlabel("Samples Number")
    plt.ylabel("Estimated value of pi")


    while (samplesTotal < MAX_SAMPLES-1):
        samplesTotal += 1
        samplesValid += sampler.sample()
        
        Y[samplesTotal] = 4 * samplesValid/samplesTotal


        if ((samplesTotal % sampleRate) == 0):
            graph.set_ydata(Y)
            graph.set_xdata(X)
            print(f"Error at sample #{samplesTotal}: {100*np.abs((Y[samplesTotal] - np.pi)/np.pi):.5f}%")

            plt.draw() 
            plt.pause(0.01)

        plt.draw()

    input("Press enter to continue...")
            
        


if __name__ == "__main__":
    main()