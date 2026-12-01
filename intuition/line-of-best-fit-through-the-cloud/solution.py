def best_slope(xs, ys):
    # xs, ys: the points, point i is (xs[i], ys[i])
    # return the slope of the line y = slope * x that fits them best
    n=len(ys)
    # xb=sum(xs)/n
    # yb=sum(ys)/n

    # sig=sum((xs[i]-xb)*(ys[i]-yb) for i in range(n))
    # den=sum((xs[i]-xb)**2 for i in range(n))

    # if den==0:
    #     return 0
    
    # return sig/den

    tot=sum(y*x for x,y in zip(xs,ys))
    x=sum(x*x for x in xs)

    return tot/x
    pass
