+++
title = "GetTributePatronSmallIcon"
api_version = "101051"
category = "General"
+++

# GetTributePatronSmallIcon

Returns the texture name for the small icon of a specific Tribute patron.

## Signature

```lua
GetTributePatronSmallIcon(integer patronId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| patronId | integer | The ID of the patron. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| smallIcon | textureName | The texture name for the small icon. |

## Example

```lua
local icon = GetTributePatronSmallIcon(patronId)
