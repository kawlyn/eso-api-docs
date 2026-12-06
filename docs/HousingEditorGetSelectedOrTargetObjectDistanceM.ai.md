+++
title = "HousingEditorGetSelectedOrTargetObjectDistanceM"
api_version = "101051"
category = "General"
+++

# HousingEditorGetSelectedOrTargetObjectDistanceM

Returns the distance of the selected or target object in meters.

## Signature

```lua
HousingEditorGetSelectedOrTargetObjectDistanceM()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| worldDistanceM | number | The distance of the selected or target object in meters. |

## Example

```lua
local targetDistanceM = HousingEditorGetSelectedOrTargetObjectDistanceM()
self.targetDistanceLabel:SetText(zo_strformat(SI_HOUSING_BROWSER_DISTANCE_AWAY_FORMAT, targetDistanceM))
