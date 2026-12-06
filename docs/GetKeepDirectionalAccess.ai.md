+++
title = "GetKeepDirectionalAccess"
api_version = "101051"
category = "General"
+++

# GetKeepDirectionalAccess

Retrieves the directional access status of a keep piece.

## Signature

```lua
GetKeepDirectionalAccess(integer keepId, BattlegroundQueryContextType battlegroundContext)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | The ID of the keep. |
| battlegroundContext | BattlegroundQueryContextType | The context type for the battleground query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| directionalAccess | KeepPieceDirectionalAccess | The directional access status of the keep piece. |

## Example

```lua
local directionalAccess = GetKeepDirectionalAccess(keepId, battlegroundContext)
if directionalAccess == KEEP_PIECE_DIRECTIONAL_ACCESS_BIDIRECTIONAL then
