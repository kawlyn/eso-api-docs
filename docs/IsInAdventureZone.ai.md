+++
title = "IsInAdventureZone"
api_version = "101051"
category = "General"
+++

# IsInAdventureZone

Checks if the player is currently in an adventure zone.

## Signature

```lua
IsInAdventureZone()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isInAdventureZone | bool | Returns true if the player is currently in an adventure zone. |

## Example

```lua
local isInAdventureZone = IsInAdventureZone()
if isInAdventureZone then
    -- Handle logic for being in an adventure zone
end
