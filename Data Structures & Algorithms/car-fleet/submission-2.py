class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # pair speed and position
        pairs = list( zip( position, speed ) )
        # sort by position in descending order (closest to target first)
        pairs.sort(reverse=True)
        fleet_times = []

        for x, v in pairs:
            # compute time to reach target
            T = (target - x)/v
            # push onto the stack
            fleet_times.append(T)
            # compare the new time with the prev time: pop or leave
            if ( len(fleet_times) >= 2 ) and T <= fleet_times[-2]:
                fleet_times.pop()

            # why not just place the if statement earlier, and only push if T beats fleet_times[-1]

        return len(fleet_times)