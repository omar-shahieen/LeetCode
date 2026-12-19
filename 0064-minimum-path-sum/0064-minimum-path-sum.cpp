class Solution {
public:
    int minPathSum(vector<vector<int>>& grid) {
      // min (left , up ) if left > 0 , up > 0 
      // 2d dp 
    int n = grid.size();
    int m = grid[0].size();
    vector<vector<int>> dp(n, vector<int>(m, 0));

    for(int i = 0 ; i < n ; i ++ ){
        for(int j =0 ; j < m ; j++){
            int minimum = min(i-1 >= 0 ? dp[i-1][j] : INT_MAX , 
                             j-1 >= 0 ? dp[i][j-1] : INT_MAX);
            if(minimum == INT_MAX){
                minimum = 0;
            }
            dp[i][j] = grid[i][j] + minimum;
                
        }       
    }
    return  dp[n-1][m-1];
    }
};