+++
title = "IsUnitWorldMapPositionBreadcrumbed"
api_version = "101051"
category = "General"
+++

# IsUnitWorldMapPositionBreadcrumbed

Checks whether a specific unit's world map position has a breadcrumb indicator.

## Signature

```lua
IsUnitWorldMapPositionBreadcrumbed(string unitTag)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isBreadcrumb | bool | True if the unit's position is breadcrumbed, false otherwise. |

## Example

```lua
local groupTag = "player"
local isBreadcrumbed = IsUnitWorldMapPositionBreadcrumbed(groupTag)
