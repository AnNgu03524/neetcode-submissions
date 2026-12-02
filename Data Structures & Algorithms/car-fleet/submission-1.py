class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        x_v = list(zip(position, speed))
        x_v.sort()

        last_T = 0 # min possible time
        fleet_continuing = False
        fleet_counter = 0

        while x_v:
            curr_x, curr_v = x_v.pop() # pop off the shortest dist and vel
            curr_T = ( target - curr_x )/curr_v

            # if a car arrives in same or less than the one before it, it continues a fleet
            if curr_T <= last_T:
                fleet_continuing = True
            # cars arriving after end a fleet and start a new one
            elif curr_T > last_T:
                fleet_continuing = False
                last_T = curr_T
            
            if not fleet_continuing:
                fleet_counter += 1
            
        
        return fleet_counter