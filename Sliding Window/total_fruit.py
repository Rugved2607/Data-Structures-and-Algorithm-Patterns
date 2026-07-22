def totalFruit(fruits: list[int]):
        seen = {}
        left = 0
        max_fruits = 0

        for right in range(len(fruits)):
            seen[fruits[right]] = seen.get(fruits[right], 0) + 1

            while len(seen) > 2:
                seen[fruits[left]] -= 1
                if seen[fruits[left]] == 0:
                    del seen[fruits[left]]
                left += 1

            max_fruits = max(max_fruits, right - left + 1)

        return max_fruits
    
print(totalFruit([1,2,2,3,3]))