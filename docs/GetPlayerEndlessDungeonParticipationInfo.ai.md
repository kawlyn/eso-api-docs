+++
title = "GetPlayerEndlessDungeonParticipationInfo"
api_version = "101051"
category = "General"
+++

# GetPlayerEndlessDungeonParticipationInfo

Retrieves participation and credit status for a specific endless dungeon.

## Signature

```lua
GetPlayerEndlessDungeonParticipationInfo(*[EndlessDungeonGroupType|#EndlessDungeonGroupType]* _endlessDungeonGroupType_, *integer* _endlessDungeonId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| endlessDungeonGroupType | [EndlessDungeonGroupType|#EndlessDungeonGroupType] | The group type of the endless dungeon. |
| endlessDungeonId | integer | The ID of the endless dungeon. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isParticipating | bool | True if the player has participated in the dungeon. |
| isCredited | bool | True if the player has been credited for the dungeon. |

## Example

```lua
local participating, credited = GetPlayerEndlessDungeonParticipationInfo(EndlessDungeonGroupType.Duo, 1)
