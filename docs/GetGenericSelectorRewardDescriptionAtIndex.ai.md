+++
title = "GetGenericSelectorRewardDescriptionAtIndex"
api_version = "101051"
category = "General"
+++

# GetGenericSelectorRewardDescriptionAtIndex

Retrieves the description text for a specific reward at a given index in a generic selector.

## Signature

```lua
GetGenericSelectorRewardDescriptionAtIndex(*luaindex* _index_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the reward description to retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardDescription | string | The description text for the reward at the specified index. |

## Example

```lua
local numRewards = GetNumGenericSelectorRewards()
for index = 1, numRewards do
    local rewardText = GetGenericSelectorRewardDescriptionAtIndex(index)
    print(rewardText)
end
