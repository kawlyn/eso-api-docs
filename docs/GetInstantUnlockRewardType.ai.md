+++
title = "GetInstantUnlockRewardType"
api_version = "101051"
category = "General"
+++

# GetInstantUnlockRewardType

Returns the type of reward associated with a specific instant unlock ID.

## Signature

```lua
GetInstantUnlockRewardType(instantUnlockId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| instantUnlockId | integer | The ID of the instant unlock to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| instantUnlockType | InstantUnlockRewardType | The type of reward associated with the instant unlock. |

## Example

```lua
local instantUnlockType = GetInstantUnlockRewardType(instantUnlockId)
if instantUnlockType == INSTANT_UNLOCK_PLAYER_BACKPACK then
    -- Handle backpack upgrade
end
