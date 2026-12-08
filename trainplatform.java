import java.util.*;


class trainplatform {

    public static int minPlatforms(int arr[], int dep[], int n) {
        Arrays.sort(arr);
        Arrays.sort(dep);

        int platform_needed = 1, result = 1;
        int i = 1, j = 0;

        while (i < n && j < n) {
            if (arr[i] <= dep[j]) {
                platform_needed++;
                i++;
            } else {
                platform_needed--;
                j++;
            }
            
            result = Math.max(result, platform_needed);
        }

        return result;
    }
    public static void main(String[] args) {
        int arr[] = { 1, 8, 3, 9, 6, 5, 7 };
        int dep[] = { 7, 9, 6, 14, 7, 8, 10 };
        int n = arr.length;
        System.out.println("Minimum Number of Platforms Required = " + minPlatforms(arr, dep, n));
    }

}