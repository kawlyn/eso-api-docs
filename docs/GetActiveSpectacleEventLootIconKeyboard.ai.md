+++
title = "GetActiveSpectacleEventLootIconKeyboard"
api_version = "101051"
category = "General"
+++

# GetActiveSpectacleEventLootIconKeyboard

Returns the texture name for the loot icon of the specified active spectacle event for the keyboard interface.

## Signature

```lua
GetActiveSpectacleEventLootIconKeyboard(*integer* _activeSpectacleEventId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| activeSpectacleEventId | integer | The ID of the active spectacle event. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| lootIcon | textureName | The texture name for the loot icon. |

## Example

```lua
local icon = GetActiveSpectacleEventLootIconKeyboard(spectacleId)
