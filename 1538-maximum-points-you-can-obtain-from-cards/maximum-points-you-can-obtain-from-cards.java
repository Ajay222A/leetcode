class Solution {
    public int maxScore(int[] cardPoints, int k) {
        int n = cardPoints.length;
        int total = 0;
        for (int i = 0; i < n; i++) total += cardPoints[i];
        int w = n - k;
        int sum = 0;
        for (int i = 0; i < w; i++) sum += cardPoints[i];
        int low = sum;
        for (int right = w; right < n; right++) {
            sum += cardPoints[right] - cardPoints[right - w];
            low = Math.min(low, sum);
        }
        return total - low;
    }
}
