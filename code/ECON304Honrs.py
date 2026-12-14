
#Libraries
import matplotlib.pyplot as plt

#Real Sector Parameters
alpha = 3
beta = 3
gamma = 0.9
sigma = 0.07

#Financial Sector Parameters
theta = 1
epsilon = 1.63
omega = 0.3

#Initial Conditions
T = 500    #Number of periods
Y0 = 101   #Initial condition for real market
P0 = 101   #Initial condition for financial market
r0 = 0     #Initial condition for asset price return rate

#Initialize Variables
Y = [0] * (T + 1)   #Creates a list of T+1 values of 0
P = [0] * (T + 1)   #501 total spaces, for periods 0-500
r = [0] * (T + 1)

Y[0] = Y0   #Sets first value in list to initial condition
P[0] = P0
r[0] = r0

for t in range(0, T):   #Range: 0-499 (500 iterations)
    Y[t+1] = Y[t] + alpha * (beta + gamma*Y[t] + sigma*P[t] - Y[t])
    P[t+1] = P[t] + theta * (epsilon*(P[t]-Y[t]) + omega*(Y[t]-P[t])**3)
    r[t+1] = P[t+1]/P[t] - 1

time = range(0, T + 1)

#Plot Time Series

#Figure 1 
plt.figure(1)

plt.subplot(2,1,1)   #2 rows, 1 column, position 1 (top)
plt.plot(time, Y, color="blue", linewidth=1.5)
plt.ylim(93, 107)   #sets y-axis range
plt.xlabel("$t$")
plt.ylabel("$Y_t$")
plt.title("Real Market Dynamics")
plt.grid(True)

plt.subplot(2,1,2)   #2 rows, 1 column, position 2 (bottom)
plt.plot(time, P, color="red", linewidth=1.5)
plt.ylim(93, 107)   #sets y-axis range
plt.xlabel("$t$")
plt.ylabel("$P_t$")
plt.title("Financial Market Dynamics")
plt.grid(True)
plt.tight_layout() #corrects spacing

#Figure 2 
plt.figure(2)

#plt.subplot(2,1,2)
plt.plot(time, r, color="green", linewidth=1.5)
plt.ylim(-0.1, 0.1)   #sets y-axis range
plt.xlabel("$t$")
plt.ylabel("$r$")
plt.title("Asset Price Return Rate")
plt.grid(True)

plt.show() #calls both figures 