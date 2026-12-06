+++
title = "SetTrackedAntiquityId"
api_version = "101051"
category = "General"
+++

# SetTrackedAntiquityId

Sets the currently tracked antiquity ID and updates the map display.

## Signature

```lua
SetTrackedAntiquityId(integer antiquityId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| antiquityId | integer | The ID of the antiquity to track. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local antiquityId = self:GetAntiquityId()
SetTrackedAntiquityId(antiquityId)
WORLD_MAP_MANAGER:ShowAntiquityOnMap(antiquityId)
