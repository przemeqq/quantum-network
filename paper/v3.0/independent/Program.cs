using System.IO.Compression;
using System.Numerics;
using System.Text.Json;

var baseDir = args[0];
foreach (var value in args.Skip(1))
{
    var t = int.Parse(value);
    var fileName = $"graph{t}c.g6" + (t == 10 ? ".gz" : "");
    using var file = File.OpenRead(fileName);
    using var input = t == 10 ? (Stream)new GZipStream(file, CompressionMode.Decompress) : file;
    using var reader = new StreamReader(input);
    var enumeration = new Enumeration(t);
    long graphs = 0;
    for (string? row; (row = reader.ReadLine()) != null;)
    {
        if (row.StartsWith(">>graph6<<")) row = row.Substring(10);
        if (row.Length == 0) continue;
        enumeration.Read(row);
        graphs++;
        if (graphs % 1_000_000 == 0)
            Console.WriteLine($"{t}: {graphs:N0} graphs, {enumeration.Partitions:N0} partitions");
    }
    int expectedGraphs = t switch {4=>6,5=>21,6=>112,7=>853,8=>11117,9=>261080,10=>11716571,_=>throw new ArgumentException()};
    if (graphs != expectedGraphs) throw new Exception($"Unexpected input size: {graphs}");
    var cases = JsonSerializer.Deserialize<int[][][]>(File.ReadAllText(Path.Combine(baseDir, $"small{t}.json")))!;
    var keys = cases.Select(enumeration.KeyFromTriangles).ToList();
    var reference = keys.ToHashSet();
    var missing = reference.Except(enumeration.Results).Count();
    var extra = enumeration.Results.Except(reference).Count();
    Console.WriteLine($"{t}: {graphs:N0} graphs, {enumeration.Partitions:N0} partitions, {enumeration.Results.Count:N0} minimal classes, reference={keys.Count}, missing={missing}, extra={extra}");
    if (missing != 0 || extra != 0 || keys.Count != reference.Count)
        throw new Exception("Class sets differ or reference contains duplicates");
}

class Enumeration(int t)
{
    readonly uint[] neighbors = new uint[10];
    readonly uint[] cliques = new uint[15];
    readonly int[] adjacency = new int[15];
    readonly byte[] used = new byte[10];
    public readonly HashSet<string> Results = [];
    public long Partitions;
    static uint Bit(int i) => 1u << i;
    static int First(uint value) => BitOperations.TrailingZeroCount(value);

    // Graph6 stores entries of the upper triangle in column order.
    public void Read(string graph)
    {
        if (graph.Length != 1 + (t * (t - 1) / 2 + 5) / 6 || graph[0] != t + 63)
            throw new Exception("Invalid graph6 row");
        Array.Clear(neighbors);
        int pair = 0;
        for (int j = 1; j < t; j++)
            for (int i = 0; i < j; i++, pair++)
                if (((graph[1 + pair / 6] - 63) & (32 >> (pair % 6))) != 0)
                {
                    neighbors[i] |= Bit(j);
                    neighbors[j] |= Bit(i);
                }
        for (int i = 0; i < t; i++)
            if (BitOperations.PopCount(neighbors[i]) < 2)
                return;
        Partition(0);
    }

    // Remove one clique of the residual graph at a time, starting with a fixed residual edge.
    void Partition(int count)
    {
        int pivot = -1;
        int best = 100;
        for (int i = 0; i < t; i++)
        {
            uint adjacent = neighbors[i];
            int degree = BitOperations.PopCount(adjacent);
            if (degree == 0)
            {
                if (used[i] < 2) return;
                continue;
            }
            int capacity = 3 - used[i];
            if (capacity == 0 || degree + used[i] < 2) return;
            int score = capacity == 1 ? 0 : degree;
            if (score < best)
            {
                best = score;
                pivot = i;
            }
        }
        if (pivot == -1)
        {
            Inspect(count);
            return;
        }

        uint anchor = neighbors[pivot] & (0u - neighbors[pivot]);
        uint fixedPair = Bit(pivot) | anchor;
        if (used[pivot] == 2)
        {
            uint clique = Bit(pivot) | neighbors[pivot];
            for (uint left = clique; left != 0; left &= left - 1)
            {
                int i = First(left);
                if ((neighbors[i] & (clique ^ Bit(i))) != (clique ^ Bit(i))) return;
            }
            Take(clique, count);
        }
        else
        {
            Extend(fixedPair, neighbors[pivot] & neighbors[First(anchor)], count);
        }
    }

    void Extend(uint clique, uint candidates, int count)
    {
        Take(clique, count);
        while (candidates != 0)
        {
            int v = First(candidates);
            candidates &= candidates - 1;
            Extend(clique | Bit(v), candidates & neighbors[v], count);
        }
    }

    void Take(uint clique, int count)
    {
        int touches = 0;
        for (int i = 0; i < count; i++)
            if ((clique & cliques[i]) != 0)
                touches |= 1 << i;

        for (uint left = clique; left != 0; left &= left - 1)
        {
            int i = First(left);
            used[i]++;
            neighbors[i] ^= clique ^ Bit(i);
        }
        cliques[count] = clique;
        adjacency[count] = touches;
        Partition(count + 1);
        for (uint left = clique; left != 0; left &= left - 1)
        {
            int i = First(left);
            used[i]--;
            neighbors[i] ^= clique ^ Bit(i);
        }
    }

    void Inspect(int count)
    {
        Partitions++;
        Span<uint> conflict = stackalloc uint[count];
        for (int j = 0; j < count; j++)
        {
            conflict[j] = (uint)adjacency[j];
            for (uint left = (uint)adjacency[j]; left != 0; left &= left - 1)
                conflict[First(left)] |= Bit(j);
        }
        for (int i = 0; i < count; i++)
            if (BitOperations.PopCount(conflict[i]) < 3)
                return;
        if (Colorable(conflict)) return;
        // Deleting a triangle removes at least the restrictions removed by any one split.
        for (int i = 0; i < count; i++)
        {
            for (uint left = cliques[i]; left != 0; left &= left - 1)
            {
                uint triangle = left & (0u - left);
                uint removed = 0;
                for (uint j = conflict[i]; j != 0; j &= j - 1)
                    if ((cliques[First(j)] & triangle) != 0)
                        removed |= Bit(First(j));
                conflict[i] ^= removed;
                for (uint j = removed; j != 0; j &= j - 1)
                    conflict[First(j)] ^= Bit(i);
                bool splitColorable = Colorable(conflict);
                conflict[i] ^= removed;
                for (uint j = removed; j != 0; j &= j - 1)
                    conflict[First(j)] ^= Bit(i);
                if (!splitColorable) return;
            }
        }
        Results.Add(Key(cliques.AsSpan(0, count)));
    }

    static bool Colorable(ReadOnlySpan<uint> graph)
    {
        uint all = (1u << graph.Length) - 1;
        return Assign(graph, all ^ 1, 1, 0, 0);
    }
    static bool Assign(ReadOnlySpan<uint> graph, uint rest, uint red, uint green, uint blue)
    {
        if (rest == 0) return true;
        int best = -1;
        int bestScore = -1;
        int allowed = 0;
        for (uint left = rest; left != 0; left &= left - 1)
        {
            int i = First(left);
            uint adjacent = graph[i];
            int mask = ((adjacent & red) == 0 ? 1 : 0)
                | ((adjacent & green) == 0 ? 2 : 0)
                | ((adjacent & blue) == 0 ? 4 : 0);
            if (mask == 0) return false;
            int score = (3 - BitOperations.PopCount((uint)mask)) * 16
                + BitOperations.PopCount(adjacent & rest);
            if (score > bestScore)
            {
                best = i;
                bestScore = score;
                allowed = mask;
            }
        }
        uint bit = Bit(best);
        return (allowed & 1) != 0 && Assign(graph, rest ^ bit, red | bit, green, blue)
            || (allowed & 2) != 0 && Assign(graph, rest ^ bit, red, green | bit, blue)
            || green != 0 && (allowed & 4) != 0 && Assign(graph, rest ^ bit, red, green, blue | bit);
    }

    public string KeyFromTriangles(int[][] triangles)
    {
        var labels = new Dictionary<int,uint>();
        for (int i = 0; i < triangles.Length; i++)
            foreach (int point in triangles[i])
                labels[point] = labels.GetValueOrDefault(point) | Bit(i);
        return Key(labels.Values.Where(p => BitOperations.PopCount(p) > 1).ToArray());
    }

    // Refine vertices by the colors and sizes of all incident cliques, then enumerate ties.
    string Key(ReadOnlySpan<uint> family)
    {
        var blocks = family.ToArray();
        int[] colors = new int[t];
        for (int round = 0; round < t; round++)
        {
            string[] signatures = new string[t];
            for (int i = 0; i < t; i++)
            {
                var incidence = blocks.Where(b => (b & Bit(i)) != 0).Select(b =>
                    string.Concat(Enumerable.Range(0,t).Where(j => (b & Bit(j)) != 0)
                       .Select(j => (char)('a' + colors[j])).Order())).Order();
                signatures[i] = (char)('a' + colors[i]) + ":" + string.Join(",", incidence);
            }
            var palette = signatures.Distinct().Order(StringComparer.Ordinal).ToArray();
            int[] next = signatures.Select(s => Array.IndexOf(palette, s)).ToArray();
            if (next.SequenceEqual(colors)) break;
            colors = next;
        }
        var sortedColors = colors.Order().ToArray();
        var image = new uint[t];
        var transformed = new char[blocks.Length];
        string? best = null;
        Explore(0, 0);
        return best!;

        void Explore(int position, uint seen)
        {
            if (position == t)
            {
                for (int i = 0; i < blocks.Length; i++)
                {
                    uint mapped = 0;
                    for (uint left = blocks[i]; left != 0; left &= left - 1)
                        mapped |= image[First(left)];
                    transformed[i] = (char)mapped;
                }
                Array.Sort(transformed);
                var key = new string(transformed);
                if (best == null || string.CompareOrdinal(key, best) < 0) best = key;
                return;
            }
            for (int i = 0; i < t; i++)
                if ((seen & Bit(i)) == 0 && colors[i] == sortedColors[position])
                {
                    image[i] = Bit(position);
                    Explore(position + 1, seen | Bit(i));
                }
        }
    }
}
