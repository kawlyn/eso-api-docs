+++
title = "CopyHousePermissions"
api_version = "101051"
category = "General"
+++

# CopyHousePermissions

Copies the permission settings from one house to another.

## Signature

```lua
CopyHousePermissions(*integer* _sourceHouseId_, *integer* _destinationHouseId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| sourceHouseId | integer | The ID of the house from which permissions are copied. |
| destinationHouseId | integer | The ID of the house to which permissions are copied. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
CopyHousePermissions(sourceHouseId, destinationHouseId)
