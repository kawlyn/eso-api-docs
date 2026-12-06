+++
title = "HasAnyEditingPermissionsForCurrentHouse"
api_version = "101051"
category = "General"
+++

# HasAnyEditingPermissionsForCurrentHouse

Checks if the player has permission to edit the current house.

## Signature

```lua
HasAnyEditingPermissionsForCurrentHouse()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canEdit | bool | True if the player has permission to edit the current house, otherwise false. |

## Example

```lua
local currentHasEditPermission = HasAnyEditingPermissionsForCurrentHouse()
self.hasEditPermission = currentHasEditPermission
