+++
title = "IsInOutlawZone"
api_version = "101051"
category = "General"
+++

# IsInOutlawZone

Checks if the player is currently located within an outlaw refuge zone.

## Signature

```lua
IsInOutlawZone()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isInOutlawZone | bool | Returns true if the player is in an outlaw refuge zone, otherwise false. |

## Example

```lua
local cantLeaveStringId
if IsInOutlawZone() then
    cantLeaveStringId = SI_TOOLTIP_WAYSHRINE_CANT_RECALL_OUTLAW_REFUGE
else
    cantLeaveStringId = SI_TOOLTIP_WAYSHRINE_CANT_RECALL_FROM_LOCATION
end
