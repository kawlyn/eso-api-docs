+++
title = "GetItemLinkFurnitureDataId"
api_version = "101051"
category = "General"
+++

# GetItemLinkFurnitureDataId

Returns the furniture data ID associated with the provided item link.

## Signature

```lua
GetItemLinkFurnitureDataId(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link string. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| furnitureDataId | integer | The furniture data ID. |

## Example

```lua
local furnitureDataId = GetItemLinkFurnitureDataId(itemLink)
