+++
title = "GetTributePatronLargeIcon"
api_version = "101051"
category = "General"
+++

# GetTributePatronLargeIcon

Returns the large icon texture name for a specific Tribute patron ID.

## Signature

```lua
GetTributePatronLargeIcon(integer patronId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| patronId | integer | The ID of the Tribute patron. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| largeIcon | textureName | The large icon texture name for the patron. |

## Example

```lua
local icon = GetTributePatronLargeIcon(12345)
