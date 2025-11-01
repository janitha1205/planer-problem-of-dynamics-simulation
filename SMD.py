import matplotlib.pyplot as plt


class ele:
    m = 2
    bx = 0.4
    kx = 0.9
    by = 0.4
    ky = 0.9
    I = 0.01
    C = 0.4
    K = 0.7
    g = 9.81
    dt = 0.001
    ptx = []
    pty = []
    ptt = []
    ptthe = []

    def __init__(self, fx, fy, T):
        self.fx = fx
        self.fy = fy
        self.T = T
        self.vx = 0
        self.vy = 0
        self.w = 0
        self.theta = 0
        self.x = 0
        self.y = 0

    # self.ex=(1/(self.E*self.A))*(self.fx-self.v*(self.fy))
    # self.selfstance(self,vx,vy,w,x,y,theta):
    def changefx(self, fx):
        self.fx = fx

    def changefy(self, fy):
        self.fy = fy

    def changeT(self, T):
        self.T = T

    def instance(self):
        self.ax = (-self.kx * self.x - self.bx * self.vx + self.fx) / self.m
        self.ay = ((-self.ky * self.y - self.by * self.vy + self.fy) / self.m) - self.g
        self.alpha = (-self.K * self.theta - self.C * self.w + self.T) / self.I
        self.vx = self.ax * self.dt + self.vx
        self.vy = self.ay * self.dt + self.vy
        self.w = self.alpha * self.dt + self.w
        self.x = 0.5 * self.ax * self.dt * self.dt + self.vx * self.dt + self.x
        self.y = 0.5 * self.ay * self.dt * self.dt + self.vy * self.dt + self.y
        self.theta = (
            0.5 * self.alpha * self.dt * self.dt + self.w * self.dt + self.theta
        )

    def simulation(self, t):
        i = 0
        while i * self.dt < t:

            self.instance()
            self.changefx(0.0)
            self.changefy(100.0)
            self.ptx.append(self.x)
            self.pty.append(self.y)
            self.ptthe.append(self.theta)
            self.ptt.append(i * self.dt)
            i = i + 1


linear = ele(3.2, 1.4, 0.3)
linear.simulation(100)

plt.plot(linear.ptt, linear.pty)

plt.show()
