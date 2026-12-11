def fmt(vec): 
    return "[" + ", ".join(str(x) for x in vec) + "]" #convert a vector to string for printing

# Max - Allocation
def CalculateNeed(Allocation, Max): 
    Need = []
    for i in range(len(Allocation)):
        row = []
        for j in range(len(Max[i])):
            row.append(Max[i][j] - Allocation[i][j])
        Need.append(row)
    return Need

#adding all the Allocation elements
def TotalAllocated(Allocation):
    total = [0] * len(Allocation[0]) #creates a list of zeros
    for i in range(len(Allocation)): 
        for j in range(len(Allocation[i])):
            total[j] += Allocation[i][j]
    return total

#Available = Total - TotalAllocated
def AvailableResources(TotalInstances, Allocation):
    total_allocated = TotalAllocated(Allocation)
    available = []
    for i in range(len(TotalInstances)):
        available.append(TotalInstances[i] - total_allocated[i])
    return available

#Determines if the system is in a safe state and returns a boolean value and the safe sequence if it exists.
def isSafeState(Need, Available, Allocation, log=None):
    if log is None:
        log = []
    n = len(Need)
    m = len(Available)
    work = Available.copy()
    finish = [False] * n
    safe_sequence = []

    log.append(f"Work = Available = {fmt(work)}")
    log.append(f"Finish = {fmt(finish)}")
    
    progress = True
    while len(safe_sequence) < n and progress: #Checks if all processes are finished or if there is no progress in the last iteration
        progress = False
        for i in range(n):
            if finish[i]:
                continue
            fits = all(Need[i][j] <= work[j] for j in range(m))
            if fits: #condition to check if the need of the process is less than or equal to the available resources
                log.append(f"Check P{i}: Need {fmt(Need[i])} <= Work {fmt(work)}") #this means that the process can be completed with the available resources
                old_work = work.copy()
                for j in range(m):
                    work[j] += Allocation[i][j]
                finish[i] = True
                safe_sequence.append(i)
                progress = True
                log.append(
                    f"  Work = {fmt(old_work)} + Allocation[P{i}] "
                    f"{fmt(Allocation[i])} = {fmt(work)}"
                )
                log.append(f"  Finish = {fmt(finish)}")
            else:
                j = next(j for j in range(m) if Need[i][j] > work[j]) #this means that the process cannot be completed with the available resources, so we find the first resource that is insufficient
                log.append(
                    f"Check P{i}: Need {fmt(Need[i])} <= Work {fmt(work)}"

                )
    #checks if all processes are finished and if so, it returns True and the safe sequence. If not, it returns False and the safe sequence.
    log.append(f"Final Finish = {fmt(finish)}")
    if len(safe_sequence) == n:
        log.append("Safe sequence: " + " -> ".join(f"P{i}" for i in safe_sequence))
        return True, safe_sequence
    log.append("UNSAFE STATE")
    return False, safe_sequence
#End of Banker's Algorithm implementation 
#No Request needed for this Project as per sir. Joseph
