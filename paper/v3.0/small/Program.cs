using System.Numerics;
using System.Text.Json;

foreach (string arg in args)
    Search.Run(int.Parse(arg));

sealed class Search(int n)
{
    readonly int[] blocks = new int[n * 3 / 2];
    readonly int[] adjacency = new int[n * 3 / 2];
    readonly int[] degree = new int[n];
    readonly int[] usedNeighbors = new int[n];
    readonly Dictionary<string, List<Pattern>> patterns = new();
    readonly List<List<List<int>>> results = new();
    int count, firstSignature;
    long tested, minimallyBad, uncolourable;

    public static void Run(int n)
    {
        if (n is < 3 or > 12)
            throw new ArgumentOutOfRangeException(nameof(n));

        var sizes = new List<int[]>();
        var lengths = new List<int>();
        void Roots(int available, int minimum)
        {
            if (lengths.Count >= 2)
                sizes.Add(lengths.ToArray());
            if (lengths.Count == 3)
                return;
            for (int length = minimum; length <= available; length++)
            {
                lengths.Add(length);
                Roots(available - length, length);
                lengths.RemoveAt(lengths.Count - 1);
            }
        }
        Roots(n - 1, 1);

        var searches = new Search[sizes.Count];
        Parallel.For(0, sizes.Count, new ParallelOptions { MaxDegreeOfParallelism = 8 }, index =>
        {
            var search = new Search(n);
            searches[index] = search;
            int next = 1;
            foreach (int length in sizes[index])
            {
                search.Push(1 | (((1 << length) - 1) << next));
                next += length;
            }
            search.firstSignature = search.Signature(0);
            search.Visit(1, next);
            Console.WriteLine($"{n}: root={search.firstSignature:x}, tested={search.tested}, classes={search.results.Count}");
        });

        // Each signature specifies the multiset of lengths at row zero.
        // Isomorphic patterns therefore never occur in different searches.
        var results = searches.SelectMany(search => search.results).ToList();
        results.Sort((a, b) => string.CompareOrdinal(JsonSerializer.Serialize(a), JsonSerializer.Serialize(b)));
        File.WriteAllText($"small{n}.json", JsonSerializer.Serialize(results));
        Console.WriteLine($"{n}: tested={searches.Sum(s => s.tested)}, bad={searches.Sum(s => s.uncolourable)}, labelled minimal={searches.Sum(s => s.minimallyBad)}, classes={results.Count}");
    }

    int Signature(int row)
    {
        int signature = degree[row];
        for (int i = 0; i < count; i++)
            if ((blocks[i] & (1 << row)) != 0)
                signature += 1 << (2 * BitOperations.PopCount((uint)blocks[i]));
        return signature;
    }

    void Visit(int row, int frontier)
    {
        if (row == n)
        {
            Test();
            return;
        }
        // A minimal obstruction is connected. If this row was not yet
        // discovered, no later row can connect it to the finished rows.
        if (row < frontier)
            AddForRow(row, frontier, row);
    }

    void AddForRow(int row, int frontier, int previousNeighbor)
    {
        if (degree[row] >= 2 && Signature(row) >= firstSignature)
            Visit(row + 1, frontier);
        if (degree[row] == 3)
            return;

        int earlier = ((1 << frontier) - 1) & ~((1 << (previousNeighbor + 1)) - 1);
        earlier &= ~usedNeighbors[row];
        for (int known = earlier; ; known = (known - 1) & earlier)
        {
            int minNew = known == 0 ? 1 : 0;
            for (int length = minNew; frontier + length <= n; length++)
            {
                // In the connected traversal, newly discovered labels always
                // form the next interval. Order the blocks by their smallest
                // member other than the row. Distinct blocks in this row have
                // disjoint sets of other members, so no smallest-member ties.
                int mask = (1 << row) | known | (((1 << length) - 1) << frontier);
                if (!Fits(mask))
                    continue;
                Push(mask);
                if (n <= 6 || !NewClique())
                    AddForRow(row, frontier + length, BitOperations.TrailingZeroCount(mask ^ (1 << row)));
                Pop(mask);
            }
            if (known == 0)
                break;
        }
    }
    bool Fits(int mask)
    {
        // The current row is the first triangle in every new block. Two blocks
        // sharing this row already must be disjoint outside it. Check all other
        // pairs as well, since these may have occurred in an earlier row.
        for (int rest = mask; rest != 0; rest &= rest - 1)
        {
            int row = BitOperations.TrailingZeroCount(rest);
            if (degree[row] == 3 || (usedNeighbors[row] & (rest & (rest - 1))) != 0)
                return false;
        }
        return true;
    }

    void Push(int mask)
    {
        int neighbors = 0;
        for (int i = 0; i < count; i++)
        {
            if ((blocks[i] & mask) != 0)
            {
                neighbors |= 1 << i;
                adjacency[i] |= 1 << count;
            }
        }
        adjacency[count] = neighbors;
        blocks[count++] = mask;
        for (int rest = mask; rest != 0; rest &= rest - 1)
        {
            int row = BitOperations.TrailingZeroCount(rest);
            degree[row]++;
            usedNeighbors[row] |= mask ^ (1 << row);
        }
    }

    void Pop(int mask)
    {
        count--;
        for (int remaining = adjacency[count]; remaining != 0; remaining &= remaining - 1)
            adjacency[BitOperations.TrailingZeroCount(remaining)] ^= 1 << count;
        for (int rest = mask; rest != 0; rest &= rest - 1)
        {
            int row = BitOperations.TrailingZeroCount(rest);
            degree[row]--;
            usedNeighbors[row] ^= mask ^ (1 << row);
        }
    }

    // Four pairwise intersecting blocks give six edges in the graph of
    // shared vertices. These edges use at most six triangles. With more
    // than six triangles, such a candidate cannot be minimal.
    bool NewClique()
    {
        int nearby = adjacency[count - 1];
        for (int rest = nearby; rest != 0; rest &= rest - 1)
        {
            int i = BitOperations.TrailingZeroCount(rest);
            int laterNeighbors = adjacency[i] & (rest & (rest - 1));
            for (int other = laterNeighbors; other != 0; other &= other - 1)
            {
                int j = BitOperations.TrailingZeroCount(other);
                if ((adjacency[j] & (other & (other - 1))) != 0)
                    return true;
            }
        }
        return false;
    }

    void Test()
    {
        tested++;
        // A shared vertex of graph degree at most two cannot be essential.
        for (int i = 0; i < count; i++)
            if (BitOperations.PopCount((uint)adjacency[i]) < 3)
                return;
        if (Colourable((1 << count) - 1, 0, 0, 0))
            return;
        uncolourable++;

        // Splitting one occurrence of shared vertex i removes precisely the
        // graph edges to its neighbours in the affected triangle.
        for (int i = 0; i < count; i++)
        {
            for (int rest = blocks[i]; rest != 0; rest &= rest - 1)
            {
                int rowBit = rest & -rest;
                int removed = 0;
                for (int neighbors = adjacency[i]; neighbors != 0; neighbors &= neighbors - 1)
                {
                    int j = BitOperations.TrailingZeroCount(neighbors);
                    if ((blocks[j] & rowBit) != 0)
                    {
                        removed |= 1 << j;
                        adjacency[j] ^= 1 << i;
                    }
                }
                adjacency[i] ^= removed;
                bool ok = Colourable((1 << count) - 1, 0, 0, 0);
                adjacency[i] ^= removed;
                for (int restore = removed; restore != 0; restore &= restore - 1)
                    adjacency[BitOperations.TrailingZeroCount(restore)] ^= 1 << i;
                if (!ok)
                    return;
            }
        }

        minimallyBad++;
        var pattern = new Pattern(n, blocks[..count]);
        string key = string.Join(",", pattern.Signatures.Order());
        if (!patterns.TryGetValue(key, out var bucket))
            patterns.Add(key, bucket = new List<Pattern>());
        if (bucket.Any(pattern.Isomorphic))
            return;
        bucket.Add(pattern);

        int nextPrivate = count;
        var triangles = new List<List<int>>();
        for (int i = 0; i < n; i++)
        {
            var triangle = Enumerable.Range(0, count).Where(j => (blocks[j] & (1 << i)) != 0).ToList();
            while (triangle.Count < 3)
                triangle.Add(nextPrivate++);
            triangles.Add(triangle);
        }
        results.Add(triangles);
    }

    // Exact 3-colouring, branching on the vertex with fewest available colours.
    bool Colourable(int todo, int a, int b, int c)
    {
        if (todo == 0)
            return true;
        int target = -1, available = 0, bestScore = -1;
        for (int rest = todo; rest != 0; rest &= rest - 1)
        {
            int i = BitOperations.TrailingZeroCount(rest);
            int adj = adjacency[i];
            int allowed = ((adj & a) == 0 ? 1 : 0) | ((adj & b) == 0 ? 2 : 0) | ((adj & c) == 0 ? 4 : 0);
            if (allowed == 0)
                return false;
            int score = (3 - BitOperations.PopCount((uint)allowed)) * 32 + BitOperations.PopCount((uint)(adj & todo));
            if (score > bestScore)
            {
                bestScore = score;
                target = i;
                available = allowed;
            }
        }
        int bit = 1 << target;
        todo ^= bit;
        if ((available & 1) != 0 && Colourable(todo, a | bit, b, c))
            return true;
        if (a == 0)
            return false;
        if ((available & 2) != 0 && Colourable(todo, a, b | bit, c))
            return true;
        return b != 0 && (available & 4) != 0 && Colourable(todo, a, b, c | bit);
    }
}

sealed class Pattern
{
    readonly int[] blocks;
    readonly int[,] pairs;
    public int[] Signatures { get; }

    public Pattern(int n, int[] blocks)
    {
        this.blocks = blocks.Order().ToArray();
        pairs = new int[n,n];
        Signatures = new int[n];
        foreach (int block in blocks)
        {
            int length = BitOperations.PopCount((uint)block);
            for (int i = 0; i < n; i++)
            {
                if ((block & (1 << i)) == 0)
                    continue;
                Signatures[i] += 1 + (1 << (2 * length));
                for (int j = 0; j < i; j++)
                    if ((block & (1 << j)) != 0)
                        pairs[i,j] = pairs[j,i] = length;
            }
        }
    }

    public bool Isomorphic(Pattern other)
    {
        int n = Signatures.Length;
        var map = new int[n];

        bool Match(int i, int used)
        {
            if (i == n)
            {
                foreach (int block in blocks)
                {
                    int translated = 0;
                    for (int rest = block; rest != 0; rest &= rest - 1)
                        translated |= 1 << map[BitOperations.TrailingZeroCount(rest)];
                    if (Array.BinarySearch(other.blocks, translated) < 0)
                        return false;
                }
                return true;
            }
            for (int j = 0; j < n; j++)
            {
                if ((used & (1 << j)) != 0 || Signatures[i] != other.Signatures[j])
                    continue;
                int k = 0;
                while (k < i && pairs[i,k] == other.pairs[j,map[k]])
                    k++;
                if (k == i)
                {
                    map[i] = j;
                    if (Match(i + 1, used | (1 << j)))
                        return true;
                }
            }
            return false;
        }
        return Match(0, 0);
    }
}
