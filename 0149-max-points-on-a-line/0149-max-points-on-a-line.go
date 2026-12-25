func slope(first[]int , second[]int ) float64  {
    dx := (second[0] - first[0])
    dy := (second[1] - first[1])
    if dx == 0 {
        return math.Inf(1)
    }
    return float64(dy) / float64(dx)
}

func maxPoints(points [][]int) int {
    n := len(points)
    result := 0 
    // run on every two pairs 
    for i := 0 ; i < n ; i++ {
        slopes := make(map[float64]int)

        for j := i+1 ; j < n ; j++ {
            // find slope 
            slope := slope(points[i] , points[j])
            slopes[slope]++
            result = max(slopes[slope],result )
        }
    }

    
    return result + 1
   // return maxmum number of pairs has the same slope  
}