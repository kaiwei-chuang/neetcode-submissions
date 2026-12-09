class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        sorted_index = sorted(range(len(position)), key=position.__getitem__)

        sorted_pos = [position[i] for i in sorted_index]
        sorted_speed = [speed[i] for i in sorted_index]

        i = len(position) - 1   # the first car
        fleet_count = 1
        fleet_arrive_time = (target - sorted_pos[i]) / sorted_speed[i] # the arrive time of the first car
        i -= 1

        while (i >= 0):
            if ((target - sorted_pos[i]) / sorted_speed[i] > fleet_arrive_time):
                fleet_arrive_time = (target - sorted_pos[i]) / sorted_speed[i]
                fleet_count += 1
            i -= 1

        return fleet_count



        