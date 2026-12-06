+++
title = "GetObjectiveAuraPinInfo"
api_version = "101051"
category = "General"
+++

# GetObjectiveAuraPinInfo

Returns the pin type and color values for an objective aura pin on the map.

## Signature

```lua
GetObjectiveAuraPinInfo(integer keepId, integer objectiveId, BattlegroundQueryContextType battlegroundContext)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | The ID of the keep. |
| objectiveId | integer | The ID of the objective. |
| battlegroundContext | BattlegroundQueryContextType | The context type for the battleground query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| pinType | MapDisplayPinType | The type of the aura pin. |
| red | number | The red component of the color. |
| green | number | The green component of the color. |
| blue | number | The blue component of the color. |

## Example

```lua
local pinType, r, g, b = GetObjectiveAuraPinInfo(12345, 67890, BATTLEGROUND_QUERY_CONTEXT_ALL)
