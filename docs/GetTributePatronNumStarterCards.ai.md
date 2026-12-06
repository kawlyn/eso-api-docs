+++
title = "GetTributePatronNumStarterCards"
api_version = "101051"
category = "General"
+++

# GetTributePatronNumStarterCards

Returns the number of starter cards associated with a specific patron ID.

## Signature

```lua
GetTributePatronNumStarterCards(patronId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| patronId | integer | The ID of the patron. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numStarterCards | integer | The number of starter cards for the patron. |

## Example

```lua
local count = GetTributePatronNumStarterCards(patronId)
