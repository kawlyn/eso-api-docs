+++
title = "GetTributePatronLargeRingIcon"
api_version = "101051"
category = "General"
+++

# GetTributePatronLargeRingIcon

Returns the texture name for the large ring icon of a specific patron.

## Signature

```lua
GetTributePatronLargeRingIcon(integer patronId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| patronId | integer | The ID of the patron. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| largeRingIcon | textureName | The texture name for the large ring icon. |

## Example

```lua
local patronId = 12345
local icon = GetTributePatronLargeRingIcon(patronId)
