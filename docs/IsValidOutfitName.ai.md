+++
title = "IsValidOutfitName"
api_version = "101051"
category = "General"
+++

# IsValidOutfitName

Checks if a provided string is a valid outfit name and returns a table of violation codes if it is not.

## Signature

```lua
IsValidOutfitName(*string* _outfitName_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| outfitName | string | The name of the outfit to validate. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| violationCode | [NamingError|#NamingError] | A table of naming violation codes. |

## Example

```lua
local violations = { IsValidOutfitName("My Outfit") }
if #violations == 0 then
    -- Name is valid
end
