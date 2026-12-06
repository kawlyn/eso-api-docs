+++
title = "GetHouseFlags"
api_version = "101051"
category = "General"
+++

# GetHouseFlags

Returns the flags associated with the specified house ID.

## Signature

```lua
GetHouseFlags(*integer* _houseId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| houseId | integer | The ID of the house to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| flags | integer | The flags associated with the house. |

## Example

```lua
local houseFlags = GetHouseFlags(houseId)
