def order(tasks, dependencies):
    incoming={task:0 for task in tasks};children={task:[] for task in tasks}
    for before,after in dependencies:
        if before not in incoming or after not in incoming:raise ValueError("unknown task")
        incoming[after]+=1;children[before].append(after)
    ready=sorted(k for k,v in incoming.items() if v==0);result=[]
    while ready:
        task=ready.pop(0);result.append(task)
        for child in sorted(children[task]):
            incoming[child]-=1
            if incoming[child]==0:ready.append(child);ready.sort()
    if len(result)!=len(tasks):raise ValueError("cycle")
    return result
