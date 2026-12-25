class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        if sum(gas) < sum(cost):
            # Check if the total gas is less than the total cost
            return -1
            
        gas_balance = 0
        result = 0

        for i in range(len(gas)):
            # Add gas from thre station
            gas_balance += (gas[i] - cost[i])

            if gas_balance < 0:
                # reset gas balance and proceed
                gas_balance = 0
                result = i + 1

        return result
