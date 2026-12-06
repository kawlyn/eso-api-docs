+++
title = "GetLFGReadyCheckActivityType"
api_version = "101051"
category = "General"
+++

# GetLFGReadyCheckActivityType

Returns the activity type of the current LFG ready check.

## Signature

```lua
GetLFGReadyCheckActivityType()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| activityType | LFGActivity | Returns the activity type of the current LFG ready check. |

## Example

```lua
local activityType = GetLFGReadyCheckActivityType()
if ZO_IsActivityTypeDungeon(activityType) then
    -- Logic to handle dungeon ready check
end
