import java.util.HashMap;
import java.util.Map;

public class SimpleURLShortener {

    // Base62 characters
    private static final String BASE62 = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789";

    // Maps to store URL mappings
    private static Map<String, String> shortToLong = new HashMap<>();
    private static Map<String, String> longToShort = new HashMap<>();

    // Counter (simulating auto-increment ID)
    private static long counter = 1;

    private static final String BASE_URL = "http://tiny.url/";

    // Encode long URL to short URL
    public static String encode(String longUrl) {

        // If already exists, return existing short URL
        if (longToShort.containsKey(longUrl)) {
            return BASE_URL + longToShort.get(longUrl);
        }

        // Generate short key using Base62
        String shortKey = convertToBase62(counter);
        counter++;

        // Store mapping
        shortToLong.put(shortKey, longUrl);
        longToShort.put(longUrl, shortKey);

        return BASE_URL + shortKey;
    }

    // Decode short URL to original long URL
    public static String decode(String shortUrl) {

        String shortKey = shortUrl.replace(BASE_URL, "");
        return shortToLong.getOrDefault(shortKey, "URL not found");
    }

    // Convert number to Base62
    private static String convertToBase62(long num) {

        StringBuilder sb = new StringBuilder();

        while (num > 0) {
            int remainder = (int)(num % 62);
            sb.append(BASE62.charAt(remainder));
            num = num / 62;
        }

        return sb.reverse().toString();
    }

    // Main method
    public static void main(String[] args) {

        String longUrl = "https://www.geeksforgeeks.org/dsa/count-sum-of-digits-in-numbers-from-1-to-n/";

        // Encode
        String shortUrl = encode(longUrl);
        System.out.println("Short URL: " + shortUrl);

        // Decode
        String originalUrl = decode(shortUrl);
        System.out.println("Original URL: " + originalUrl);
    }
}
