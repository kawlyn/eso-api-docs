+++
title = "CanKeepBeFastTravelledTo"
api_version = "101051"
category = "General"
+++

# CanKeepBeFastTravelledTo

Checks if a specific keep can be fast traveled to based on the provided keep ID and battleground context.

## Signature

```lua
CanKeepBeFastTravelledTo(*integer* _keepId_, *[BattlegroundQueryContextType|#BattlegroundQueryContextType]* _battlegroundContext_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | The ID of the keep to check. |
| battlegroundContext | BattlegroundQueryContextType | The context type for the battleground query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canKeepBeFastTravelledTo | bool | True if the keep can be fast traveled to, otherwise false. |

## Example

```lua
local canTravel = CanKeepBeFastTravelledTo(keepId, battlegroundContext)
