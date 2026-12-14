class Solution:
    def threeWayPartition(self, arr: list[int], a: int, b: int) -> None:
        ans1 = []
        ans2 = []
        ans3 = []

        for i in range(len(arr)):
            if arr[i] < a:
                ans1.append(arr[i])
            elif a <= arr[i] and arr[i] <= b:
                ans2.append(arr[i])
            elif arr[i] > b:
                ans3.append(arr[i])

        arr[:] = ans1 + ans2 + ans3