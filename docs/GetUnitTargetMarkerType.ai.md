+++
title = "GetUnitTargetMarkerType"
api_version = "101051"
category = "General"
+++

# GetUnitTargetMarkerType

Retrieves the target marker type assigned to a specific unit.

## Signature

```lua
GetUnitTargetMarkerType(*string* _unitTag_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag to check for a target marker. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| targetMarkerType | [TargetMarkerType|#TargetMarkerType] | The target marker type assigned to the unit. |

## Example

```lua
local targetMarkerType = GetUnitTargetMarkerType("player")
if targetMarkerType ~= TARGET_MARKER_TYPE_NONE then
    local iconPath = ZO_GetPlatformTargetMarkerIcon(targetMarkerType)
end
