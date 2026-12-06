+++
title = "GetObjectiveSpawnPinInfo"
api_version = "101051"
category = "General"
+++

# GetObjectiveSpawnPinInfo

Returns the pin type and normalized coordinates for the spawn point of a specific objective on a keep.

## Signature

```lua
GetObjectiveSpawnPinInfo(integer keepId, integer objectiveId, BattlegroundQueryContextType battlegroundContext)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | The ID of the keep. |
| objectiveId | integer | The ID of the objective. |
| battlegroundContext | BattlegroundQueryContextType | The context type for the battleground. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| pinType | MapDisplayPinType | The type of pin representing the spawn point. |
| spawnNormalizedX | number | The normalized X coordinate of the spawn point. |
| spawnNormalizedY | number | The normalized Y coordinate of the spawn point. |

## Example

```lua
local spawnPinType, spawnX, spawnY = GetObjectiveSpawnPinInfo(keepId, objectiveId, bgContext)
if spawnPinType ~= MAP_PIN_TYPE_INVALID then
    if ZO_WorldMap_IsNormalizedPointInsideMapBounds(spawnX, spawnY) then
        -- Logic to handle spawn point
    end
end
