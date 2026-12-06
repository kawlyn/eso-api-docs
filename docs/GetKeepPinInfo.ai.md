+++
title = "GetKeepPinInfo"
api_version = "101051"
category = "General"
+++

# GetKeepPinInfo

Returns the pin type and normalized coordinates for a specific keep and battleground context.

## Signature

```lua
GetKeepPinInfo(keepId, battlegroundContext)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | The ID of the keep. |
| battlegroundContext | [BattlegroundQueryContextType|#BattlegroundQueryContextType] | The context type for the battleground query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| pinType | integer | The pin type for the keep. |
| normalizedX | number | The normalized X coordinate. |
| normalizedY | number | The normalized Y coordinate. |

## Example

```lua
local pinType, locX, locY = GetKeepPinInfo(keepId, battlegroundContext)
