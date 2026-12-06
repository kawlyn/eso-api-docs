+++
title = "GetTributePatronSuitIcon"
api_version = "101051"
category = "General"
+++

# GetTributePatronSuitIcon

Returns the texture name for the suit icon of a specific tribute patron.

## Signature

```lua
GetTributePatronSuitIcon(integer patronId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| patronId | integer | The ID of the tribute patron. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| suitIcon | textureName | The texture name for the patron's suit icon. |

## Example

```lua
local icon = GetTributePatronSuitIcon(12345)
