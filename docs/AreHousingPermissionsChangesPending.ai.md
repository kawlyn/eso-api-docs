+++
title = "AreHousingPermissionsChangesPending"
api_version = "101051"
category = "General"
+++

# AreHousingPermissionsChangesPending

Returns whether there are pending changes to housing permissions.

## Signature

```lua
AreHousingPermissionsChangesPending()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None |  |  |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| changesPending | bool | True if there are pending housing permission changes, false otherwise. |

## Example

```lua
local hasPendingChanges = AreHousingPermissionsChangesPending()
