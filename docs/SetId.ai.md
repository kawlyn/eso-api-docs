+++
title = "SetId"
api_version = "101051"
category = "General"
+++

# SetId

Sets the ID for a data object and stores it internally.

## Signature

```lua
SetId(id)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| id | integer | The ID value to assign to the object. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local collectibleData = ZO_CollectibleData_Base()
collectibleData:SetId(12345)
