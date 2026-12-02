from collections import deque

class Process:
    def __init__(self, pid, arivalTime, burstTime):
        self.pid = pid
        self.arivalTime = arivalTime
        self.burstTime = burstTime
        self.completionTime = 0
        self.turnaroundTime = 0
        self.waitingTime = 0
        self.responseTime = -1
        self.remainingTime = burstTime

p =[
    Process(1,0,8),
    Process(2,1,4),
    Process(3,2,9),
    Process(4,3,5),
]
n = len(p)
quantum = 3

queue =deque()
added = [False] *n 
completed =0
time =0
while completed < n:
    for i in range (n):
        if not added[i] and p[i].arivalTime <= time:
            queue.append(p[i])
            added[i] = True 

    if not queue :
        time +=1
        continue

    current=queue.popleft()

    if current.responseTime == -1:
        current.responseTime = time - current.arivalTime

    run = min(quantum,current.remainingTime)
    time+= run
    current.remainingTime -=run

    for i in range (n):
        if not added[i] and p[i].arivalTime <= time:
            queue.append(p[i])
            added[i] = True 

    if current.remainingTime > 0 :
        queue.append(current)

    else:
        current.completionTime = time 
        current.turnaroundTime = (current.completionTime - current.arivalTime)
        current.waitingTime = (current.turnaroundTime - current.burstTime)
        completed +=1

print("PID\tAT\tBT\tCT\tTAT\tWT\tRT")

totaltat = totalwt= totalrt =0
for x in p :
    print(
        f"p{x.pid}\t{x.arivalTime}\t{x.burstTime}\t{x.completionTime}\t{x.turnaroundTime}\t{x.waitingTime}\t{x.responseTime}"
    )
    totaltat += x.turnaroundTime
    totalwt += x.waitingTime
    totalrt += x.responseTime

print(f"\n Average TAT : {totaltat/n}")
print(f"\n Average WT : {totalwt/n}")
print(f"\n Average RT : {totalrt/n}")
                        
