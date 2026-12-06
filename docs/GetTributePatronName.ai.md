+++
title = "GetTributePatronName"
api_version = "101051"
category = "General"
+++

# GetTributePatronName

Returns the name of the patron associated with the specified patron ID.

## Signature

```lua
GetTributePatronName(integer patronId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| patronId | integer | The ID of the patron. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| patronName | string | The name of the patron. |

## Example

```lua
local patronName = GetTributePatronName(patronId)
