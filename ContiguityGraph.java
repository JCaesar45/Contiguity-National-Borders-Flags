import java.util.*;

public final class ContiguityGraph {
    public static final class Country { … }
    public static final class Border { … }

    private final Map<String, Country> nodes = new LinkedHashMap<>();
    private final List<Border> links = new ArrayList<>();
    private final Map<String, Set<String>> adjacency = new HashMap<>();

    public void addCountry(String id, String code) { … }
    public void addBorder(String sourceId, String targetId) { … }
    public Collection<Country> countries() { … }
    public List<Border> borders() { … }
    public Set<String> neighbors(String countryId) { … }
    public int degree(String countryId) { … }
    public int nodeCount() { … }
    public int edgeCount() { … }
}
