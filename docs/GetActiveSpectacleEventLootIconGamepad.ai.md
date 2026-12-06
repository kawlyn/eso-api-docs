+++
title = "GetActiveSpectacleEventLootIconGamepad"
api_version = "101051"
category = "General"
+++

# GetActiveSpectacleEventLootIconGamepad

Returns the texture name for the loot icon of the specified active spectacle event for the gamepad interface.

## Signature

```lua
GetActiveSpectacleEventLootIconGamepad(*integer* _activeSpectacleEventId_)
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
local spectacleId = GetJournalQuestRewardActiveSpectacleEventId(journalQuestIndex, i)
if isGamepad then
    rewardData.icon = GetActiveSpectacleEventLootIconGamepad(spectacleId)
end
