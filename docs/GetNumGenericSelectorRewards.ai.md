+++
title = "GetNumGenericSelectorRewards"
api_version = "101051"
category = "General"
+++

# GetNumGenericSelectorRewards

Returns the number of rewards associated with the generic selector.

## Signature

```lua
GetNumGenericSelectorRewards()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numRewards | integer | The number of rewards associated with the generic selector. |

## Example

```lua
local numRewards = GetNumGenericSelectorRewards()
for index = 1, numRewards do
    local rewardText = GetGenericSelectorRewardDescriptionAtIndex(index)
end
