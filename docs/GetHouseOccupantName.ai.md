+++
title = "GetHouseOccupantName"
api_version = "101051"
category = "General"
+++

# GetHouseOccupantName

Returns the display names of a house occupant based on the provided index.

## Signature

```lua
GetHouseOccupantName(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the occupant to retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| crossplayDisplayName | string | The crossplay display name of the occupant. |
| characterName | string | The character name of the occupant. |
| platformDisplayName | string | The platform display name of the occupant. |

## Example

```lua
local numOccupants = GetCurrentHousePopulation()
for occupantIndex = 1, numOccupants do
    local crossplayDisplayName, characterName, platformDisplayName = GetHouseOccupantName(occupantIndex)
    print(crossplayDisplayName)
end
