class UnionFind:
    def __init__(self, n):
        self.parent = [i for i in range(n)]
        self.rank = [1] * n

    def find(self, x):
        while x != self.parent[x]:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, x, y):
        p, q = self.find(x), self.find(y)
        if p == q:
            return False
        if self.rank[p] > self.rank[q]:
            self.parent[q] = p
            self.rank[p] += self.rank[q]
        else:
            self.parent[p] = q
            self.rank[q] += self.rank[p]
        return True

class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        n = len(accounts)
        uf = UnionFind(n)
        emailToAccount = {} # email -> index of accounts

        for i, a in enumerate(accounts):
            for e in a[1:]:
                if e in emailToAccount:
                    uf.union(i, emailToAccount[e])
                else:
                    emailToAccount[e] = i

        emailGroup = defaultdict(list) # index of account -> list of emails
        for e, i in emailToAccount.items():
            leader = uf.find(i)
            emailGroup[leader].append(e)

        result = []
        for i, emails in emailGroup.items():
            name = accounts[i][0]
            result.append([name] + sorted(emailGroup[i]))
        
        return result

        