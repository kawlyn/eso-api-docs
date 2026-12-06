+++
title = "GetTributePatronFamily"
api_version = "101051"
category = "General"
+++

# GetTributePatronFamily

Returns the family of the specified patron.

## Signature

```lua
GetTributePatronFamily(integer patronId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| patronId | integer | The ID of the patron. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| family | integer | The family of the patron. |

## Example

```lua
local family = GetTributePatronFamily(patronId)
