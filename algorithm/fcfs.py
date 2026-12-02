class Process:
    def __init__(self,pid,arivalTime,burstTime):
        self.pid = pid
        self.arivalTime = arivalTime
        self.burstTime = burstTime
        self.completionTime = 0
        self.turnaroundTime = 0
        self.responseTime = -1
        self.waitingTime = 0


p =[
    Process(1,0,8),
    Process(2,1,4),
    Process(3,2,9),
    Process(4,3,5),
]

n=len(p)

p.sort(key=lambda x: x.arivalTime)

time = 0

for process in p :
    if time<process.arivalTime:
        time = process.arivalTime
    
    process.responseTime= time -process.arivalTime
    time+= process.burstTime
    process.completionTime=time
    process.turnaroundTime= (process.completionTime - process.arivalTime)
    process.waitingTime = (process.turnaroundTime - process.burstTime)

print("PID\tAT\tBT\tCT\tTAT\tWT\tRT")

totaltat = totalwt = totalrt = 0

for x in p :
    print(
        f"p{x.pid}\t{x.arivalTime}\t{x.burstTime}\t{x.completionTime}\t{x.turnaroundTime}\t{x.waitingTime}\t{x.responseTime}"
    )

    totaltat += x.turnaroundTime
    totalwt += x.waitingTime
    totalrt  += x.responseTime

print(f"\n Average TAT : {totaltat/n}")
print(f"\n Average WT : {totalwt/n}")
print(f"\n Average Rt : {totalrt/n}")
