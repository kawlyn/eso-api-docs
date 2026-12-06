+++
title = "IsActivityEligibleForDailyReward"
api_version = "101051"
category = "General"
+++

# IsActivityEligibleForDailyReward

Checks if a specific LFG activity qualifies for a daily reward.

## Signature

```lua
IsActivityEligibleForDailyReward(*[LFGActivity|#LFGActivity]* _activity_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| activity | [LFGActivity|#LFGActivity] | The LFG activity type to check for daily reward eligibility. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isEligible | bool | True if the activity is eligible for a daily reward, otherwise false. |

## Example

```lua
if IsActivityEligibleForDailyReward(LFG_ACTIVITY_DUNGEON) then
    print("Dungeon qualifies for daily reward.")
end
