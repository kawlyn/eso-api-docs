+++
title = "GetOutfitStyleItemStyleId"
api_version = "101051"
category = "General"
+++

# GetOutfitStyleItemStyleId

Returns the item style ID for a given outfit style ID.

## Signature

```lua
GetOutfitStyleItemStyleId(integer outfitStyleId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| outfitStyleId | integer | The ID of the outfit style. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| itemStyleId | integer | The ID of the item style. |

## Example

```lua
local styleId = GetOutfitStyleItemStyleId(12345)
