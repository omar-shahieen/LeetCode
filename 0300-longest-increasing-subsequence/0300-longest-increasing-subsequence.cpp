class Solution {
public:
    int lengthOfLIS(vector<int>& nums) {
        // new seq 
        // Extend 
        // last subsequence
        int n= nums.size(); 
        vector<int> dp(n , 1);
        int ans = 1;
        for(int i = 0 ; i < n  ; i++){
            // dp[i] = 1 + max(dp[j])  0 < j < i , nums[j] < nums[i]
            for(int j = 0 ; j < i ; j++){
                if(nums[j] < nums[i]){
                    dp[i] = max(dp[j] + 1,dp[i]);
                }
            }
            ans = max(ans , dp[i]);
        }
        return ans;
    }
};