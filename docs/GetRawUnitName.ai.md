+++
title = "GetRawUnitName"
api_version = "101051"
category = "General"
+++

# GetRawUnitName

Retrieves the raw character name string for the specified unit tag.

## Signature

```lua
GetRawUnitName(string unitTag)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag identifying the character. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rawName | string | The raw character name string. |

## Example

```lua
local rawCharacterName = GetRawUnitName(unitTag)
