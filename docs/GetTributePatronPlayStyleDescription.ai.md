+++
title = "GetTributePatronPlayStyleDescription"
api_version = "101051"
category = "General"
+++

# GetTributePatronPlayStyleDescription

Returns the play style description for a specific tribute patron.

## Signature

```lua
GetTributePatronPlayStyleDescription(patronId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| patronId | integer | The ID of the tribute patron. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| playStyleDescription | string | The play style description for the patron. |

## Example

```lua
local description = GetTributePatronPlayStyleDescription(12345)
