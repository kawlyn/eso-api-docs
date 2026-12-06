+++
title = "GetUnitAlliance"
api_version = "101051"
category = "General"
+++

# GetUnitAlliance

Returns the alliance ID of the specified unit.

## Signature

```lua
GetUnitAlliance(string unitTag)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag of the unit to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| alliance | integer | The alliance ID of the unit. |

## Example

```lua
local playerAlliance = GetUnitAlliance("player")
if playerAlliance == ALLIANCE_ALDMERI_DOMINION then
    print("Player is Aldmeri Dominion")
end
