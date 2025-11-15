import numpy as np
import matplotlib.pyplot as plt
from control import lqr

#(inverted pendulum)
A = np.array([[0, 1],
              [0, 0]])
B = np.array([[0],
              [1]])

#FSF
p1, p2 = -2, -3
K_fsf = np.array([-(p1+p2), p1*p2])

#LQR
Q = np.array([[10, 0],
              [0, 1]])
R = np.array([[1]])
K_lqr, _, _ = lqr(A, B, Q, R)

#PID
Kp, Ki, Kd = 20, 3, 2

dt = 0.01
t = np.arange(0, 5, dt)
x_fsf = np.array([[0.1],[0]])
x_lqr = np.array([[0.1],[0]])
x_pid = np.array([[0.1],[0]])
e_int = 0

data_fsf = []
data_lqr = []
data_pid = []

for _ in t:
    #FSF
    u_fsf = -K_fsf @ x_fsf
    x_fsf = x_fsf + (A @ x_fsf + B * u_fsf) * dt
    data_fsf.append(x_fsf[0,0])

    #LQR
    u_lqr = -K_lqr @ x_lqr
    x_lqr = x_lqr + (A @ x_lqr + B * u_lqr) * dt
    data_lqr.append(x_lqr[0,0])

    #PID
    e = x_pid[0,0]
    e_int += e*dt
    e_der = x_pid[1,0]
    u_pid = -(Kp*e + Ki*e_int + Kd*e_der)
    x_pid = x_pid + (A @ x_pid + B * u_pid) * dt
    data_pid.append(x_pid[0,0])

plt.plot(t, data_pid, label="PID")
plt.plot(t, data_fsf, label="FSF")
plt.plot(t, data_lqr, label="LQR")
plt.xlabel("Time (s)")
plt.ylabel("Angle (rad)")
plt.title("PID vs FSF vs LQR")
plt.legend()
plt.grid(True)
plt.show()