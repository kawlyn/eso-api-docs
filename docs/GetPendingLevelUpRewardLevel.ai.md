+++
title = "GetPendingLevelUpRewardLevel"
api_version = "101051"
category = "General"
+++

# GetPendingLevelUpRewardLevel

Returns the level of the pending level-up reward, or nil if no reward is pending.

## Signature

```lua
GetPendingLevelUpRewardLevel()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| level | integer:nilable | The level of the pending level-up reward, or nil if no reward is pending. |

## Example

```lua
local level = GetPendingLevelUpRewardLevel()
if level then
    print("Level up rewards pending for level " .. level)
end
