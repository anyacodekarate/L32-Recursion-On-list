scores=[340,120,410,85,270,190,55]

print("===Part 1 : Head-Tail Pattern===")
print("Full leaderboard: ",scores)
print("Head (scores[0]): ",scores[0])
print("Tail (scores[1:]): ",scores[1:])
print("Head of tail: ",scores[1:][0])
print("Tail of tail: ",scores[1:][1:])

def show_shrink(a,depth=0):
    indent=" "*depth
    print(f"{indent}List: {a}--> length={len(a)}")
    if len(a)==1:
        print(f"{indent}Base case reached ! Only one score left {a[0]}")
        return
    show_shrink(a[1:],depth+1)
print("\n=== Part 2 : Base case for lists===")

show_shrink([410,270,190,55])
def is_sorted(a):
    if len(a)<= 1:
        return True
    return a[0]<= a[1]and is_sorted(a[1:])
print("\n=== Part 3 Sorted check===")
print("Scores   :",scores)
print("Is sorted:",is_sorted)

ranked=[55,85,120,190,270,340,410]
print("Ranked scores   :",ranked)
print("Is ranked sorted:",is_sorted(ranked))

def total_scores(a):
    if len(a)==1:
        return a[0]
    return a[0]+ total_scores(a[1:])

print("\n ===Part 4 : Sum with recursion===")
print("Scores    :",scores)
print("Total team scores :",total_scores(scores))

def top_score(a):
    if len(a)==1:
        return a[0]
    return max (a[0], top_score(a[1:]))

print("\n ===Part 5 : Largest element===")
print("Scores    :",scores)
champion=top_score(scores)
print("Champion score    :",champion)
print("Champion is player:",scores.index(champion)+1)
