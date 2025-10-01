def fib(n, memo = {}):
    if n<=1: return n

    if n in memo:
        return memo[n]
    
    memo[n] = fib(n-1, memo) + fib(n-2, memo)
    return memo[n]



def stair(n, memo = {}):
    if n<=1: return n

    if n in memo:
        return memo[n]
    
    memo[n] = stair(n-1, memo) + stair(n-2, memo)
    return memo[n]

def fac(n, memo={}):
    if n<=1: return n

    if n in memo:
        return memo[n]
    
    memo[n] = n * fac(n-1, memo)
    return memo[n] 

if __name__ == "__main__":
    print(fib(3))
    print(stair(10))
    print(fac(4))
    