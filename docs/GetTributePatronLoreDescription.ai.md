+++
title = "GetTributePatronLoreDescription"
api_version = "101051"
category = "General"
+++

# GetTributePatronLoreDescription

Retrieves the lore description text for a specific Tribute patron.

## Signature

```lua
GetTributePatronLoreDescription(patronId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| patronId | integer | The unique identifier of the Tribute patron. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| loreDescription | string | The lore description text for the patron. |

## Example

```lua
local description = GetTributePatronLoreDescription(patronId)
