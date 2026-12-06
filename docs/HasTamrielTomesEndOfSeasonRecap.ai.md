+++
title = "HasTamrielTomesEndOfSeasonRecap"
api_version = "101051"
category = "General"
+++

# HasTamrielTomesEndOfSeasonRecap

Checks if the end of season recap is available to view.

## Signature

```lua
HasTamrielTomesEndOfSeasonRecap()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| endOfSeasonRecapAvailable | bool | True if an end of season recap is available to view. |

## Example

```lua
if HasTamrielTomesEndOfSeasonRecap() then
    -- Show the recap dialog
else
    -- Do not show the recap dialog
end
